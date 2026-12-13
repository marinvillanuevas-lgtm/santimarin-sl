"""Centro de mando de Santimarín SL: una sola interfaz para ver todos los agentes.

Uso (en el PC de Santi):   python centro.py        -> abre http://localhost:8790
Solo biblioteca estándar. Solo escucha en tu ordenador (127.0.0.1).
Lee los archivos del repositorio; los datos «en vivo» (Eurostat, INE, Google Trends) se
bajan desde TU ordenador y se guardan 6 h en caché. Si una fuente falla, lo dice: no inventa.
Lo único que escribe es una orden en ordenes/<área>.md (igual que `jefe.py orden`).
"""
import datetime as dt
import json
import re
import sys
import time
import urllib.request
import webbrowser
import xml.etree.ElementTree as ET
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent
PUERTO = 8790
CACHE = BASE / ".cache_centro.json"
TTL = 6 * 3600


def leer(p):
    try:
        return Path(p).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def jleer(p, defecto):
    try:
        return json.loads(leer(p))
    except ValueError:
        return defecto


def ultimo(carpeta, patron="*.md"):
    fs = sorted((BASE / carpeta).glob(patron))
    return fs[-1] if fs else None


# Qué carpeta contiene el último informe de cada área (dentro de este repositorio)
INFORMES = {"oportunidades": "oportunidades/informes", "negocios": "negocios/informes",
            "memoria": "partes", "direccion": "partes"}


def bajar(url, tipo="json"):
    req = urllib.request.Request(url, headers={"User-Agent": "Centro-de-mando/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = r.read().decode("utf-8", "replace")
    return json.loads(data) if tipo == "json" else data


def eurostat_confianza():
    u = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ei_bsco_m"
         "?geo=ES&geo=EU27_2020&indic=BS-CSMCI&s_adj=SA&sinceTimePeriod=2025-01&format=JSON&lang=EN")
    d = bajar(u)
    tiempos = d["dimension"]["time"]["category"]["index"]
    geos = d["dimension"]["geo"]["category"]["index"]
    n_t = len(tiempos)
    serie = {}
    for g, gi in geos.items():
        pts = []
        for t, ti in sorted(tiempos.items(), key=lambda x: x[1]):
            v = d["value"].get(str(gi * n_t + ti))
            if v is not None:
                pts.append([t, v])
        serie[g] = pts
    return {"titulo": "Confianza del consumidor (balance, ajustada)", "series": serie,
            "fuente": "https://ec.europa.eu/eurostat/databrowser/view/ei_bsco_m/default/table"}


def ine_ipc():
    d = bajar("https://servicios.ine.es/wstempus/js/ES/DATOS_SERIE/IPC206449?nult=13")
    pts = [[x.get("Anyo", "") and f'{x["Anyo"]}-{int(x["FK_Periodo"]):02d}', x["Valor"]] for x in d.get("Data", [])]
    return {"titulo": "IPC España, variación anual (%)", "series": {"ES": pts},
            "fuente": "https://www.ine.es/jaxiT3/Tabla.htm?t=50902"}


def trends_rss():
    x = bajar("https://trends.google.com/trending/rss?geo=ES", "texto")
    items = []
    for it in ET.fromstring(x).iter("item"):
        t = it.find("title")
        tr = it.find("{https://trends.google.com/trending/rss}approx_traffic")
        if t is not None:
            items.append({"busqueda": t.text, "trafico": tr.text if tr is not None else ""})
    return {"titulo": "Búsquedas en tendencia hoy en España (Google Trends)", "items": items[:20],
            "fuente": "https://trends.google.com/trending?geo=ES",
            "aviso": "⚠️ Canal RSS no oficial de Google: puede cambiar o dejar de funcionar."}


FUENTES = {"confianza_consumidor": eurostat_confianza, "ipc": ine_ipc, "trends": trends_rss}


def vivo(forzar=False):
    cache = jleer(CACHE, {})
    out, cambiado = {}, False
    for k, f in FUENTES.items():
        c = cache.get(k)
        if c and not forzar and time.time() - c.get("t", 0) < TTL and c.get("ok"):
            out[k] = c
            continue
        try:
            c = {"ok": True, "t": time.time(), "dato": f()}
        except Exception as e:  # noqa: BLE001 — se informa tal cual, sin inventar
            c = {"ok": False, "t": time.time(), "error": f"{type(e).__name__}: {e}"}
        cache[k] = c
        out[k] = c
        cambiado = True
    if cambiado:
        CACHE.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    return out


def resumen():
    org = jleer(BASE / "organigrama.json", {})
    est = jleer(BASE / "estado.json", {})
    deps = []
    for d in org.get("departamentos", []):
        s = est.get("departamentos", {}).get(d["id"], {})
        deps.append({"id": d["id"], "nombre": d["nombre"], "agente": d["agente"], "tipo": d.get("tipo", ""),
                     "como_trabaja": d.get("como_trabaja", ""), "panel": d.get("panel"),
                     "semaforo": s.get("semaforo", "gris"), "avisos": s.get("avisos", []),
                     "ordenes_pendientes": s.get("ordenes_pendientes", []), "estado": s})
    radar = jleer(BASE / "oportunidades/radar.json", {"oportunidades": []}).get("oportunidades", [])
    return {"fecha": est.get("fecha"), "departamentos": deps, "para_santi": est.get("para_santi", []),
            "oportunidades": radar, "mercado": jleer(BASE / "oportunidades/mercado.json", {}),
            "cartera": jleer(BASE / "negocios/cartera.json", {}).get("ideas", [])}


def detalle(aid):
    carpeta = INFORMES.get(aid)
    inf = ultimo(carpeta) if carpeta else None
    return {"ordenes": leer(BASE / "ordenes" / f"{aid}.md"),
            "informe_nombre": inf.name if inf else None, "informe": leer(inf) if inf else ""}


def guardar_orden(aid, texto):
    org = jleer(BASE / "organigrama.json", {})
    ids = {d["id"] for d in org.get("departamentos", [])}
    if aid not in ids or not texto.strip():
        raise ValueError("Área o texto no válidos")
    f = BASE / "ordenes" / f"{aid}.md"
    f.parent.mkdir(exist_ok=True)
    if not f.exists():
        f.write_text(f"# Órdenes para «{aid}»\n\n", encoding="utf-8")
    with f.open("a", encoding="utf-8") as fh:
        fh.write(f"- [ ] {dt.date.today().isoformat()} · {re.sub(chr(10), ' ', texto.strip())}\n")


class H(BaseHTTPRequestHandler):
    def _j(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        p = self.path.split("?")[0]
        if p == "/":
            b = (BASE / "centro.html").read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(b)
        elif p == "/api/resumen":
            self._j(resumen())
        elif p == "/api/vivo":
            self._j(vivo("forzar" in self.path))
        elif p.startswith("/api/agente/"):
            self._j(detalle(p.rsplit("/", 1)[1]))
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == "/api/orden" and self.headers.get("Host", "").split(":")[0] in ("localhost", "127.0.0.1"):
            try:
                d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
                guardar_orden(d["area"], d["texto"])
                self._j({"ok": True})
            except Exception as e:  # noqa: BLE001
                self._j({"ok": False, "error": str(e)}, 400)
        else:
            self.send_error(403)

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    srv = ThreadingHTTPServer(("127.0.0.1", PUERTO), H)
    print(f"Centro de mando en http://localhost:{PUERTO}  (Ctrl+C para cerrar)")
    if "--no-abrir" not in sys.argv:
        url = f"http://localhost:{PUERTO}"
        try:  # ventana propia tipo aplicación (Edge viene con Windows); si falla, pestaña normal
            import subprocess
            subprocess.Popen(["cmd", "/c", "start", "", "msedge", f"--app={url}"]) if sys.platform == "win32" else webbrowser.open(url)
        except Exception:  # noqa: BLE001
            webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
