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
         "?geo=ES&geo=EU27_2020&indic=BS-CSMCI&s_adj=SA&unit=BAL&sinceTimePeriod=2025-01&format=JSON&lang=EN")
    d = bajar(u)
    ids, tam = d["id"], d["size"]
    cat = {k: d["dimension"][k]["category"]["index"] for k in ids}
    extra = [k for k, n in zip(ids, tam) if n > 1 and k not in ("geo", "time")]
    if extra:
        raise ValueError(f"Eurostat devolvió dimensiones inesperadas: {extra}")
    paso, acc = {}, 1
    for k, n in reversed(list(zip(ids, tam))):
        paso[k] = acc
        acc *= n
    serie = {}
    for g, gi in cat["geo"].items():
        pts = []
        for t, ti in sorted(cat["time"].items(), key=lambda x: x[1]):
            v = d["value"].get(str(gi * paso["geo"] + ti * paso["time"]))
            if v is not None:
                pts.append([t, v])
        serie[g] = pts
    return {"titulo": "Confianza del consumidor (balance, ajustada). ES = España, EU27 = UE", "series": serie,
            "fuente": "https://ec.europa.eu/eurostat/databrowser/view/ei_bsco_m/default/table"}


def ine_ipc():
    d = bajar("https://servicios.ine.es/wstempus/js/ES/DATOS_SERIE/IPC206449?nult=13")
    pts = []
    for x in d.get("Data", []):
        if x.get("Valor") is None:
            continue
        f = dt.datetime.fromtimestamp(x["Fecha"] / 1000, dt.timezone.utc).strftime("%Y-%m") if x.get("Fecha") else str(x.get("Anyo", ""))
        pts.append([f, x["Valor"]])
    nombre = d.get("Nombre", "serie del INE")
    return {"titulo": f"INE: {nombre}", "series": {"INE": pts},
            "fuente": "https://www.ine.es/jaxiT3/Tabla.htm?t=50902",
            "aviso": "El código de serie (IPC206449) no se ha podido comprobar desde la nube: confirma que el nombre de arriba es el IPC que buscas."}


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
    from concurrent.futures import ThreadPoolExecutor
    cache = jleer(CACHE, {})
    ahora = time.time()

    def uno(k):
        c = cache.get(k)
        vigente = c and ahora - c.get("t", 0) < (TTL if c.get("ok") else 600)
        if vigente and not forzar:
            return k, c, False
        try:
            return k, {"ok": True, "t": time.time(), "dato": FUENTES[k]()}, True
        except Exception as e:  # noqa: BLE001 — se informa tal cual, sin inventar
            return k, {"ok": False, "t": time.time(), "error": f"{type(e).__name__}: {e}"}, True

    with ThreadPoolExecutor(len(FUENTES)) as ex:
        res = list(ex.map(uno, FUENTES))
    out = {k: c for k, c, _ in res}
    if any(ch for _, _, ch in res):
        CACHE.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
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


def areas():
    return {d["id"] for d in jleer(BASE / "organigrama.json", {}).get("departamentos", [])}


def ultimo_informe(aid):
    """Último informe del área: en este repositorio o en la copia (espejo/) de las que viven en el PC."""
    rc = BASE / "espejo" / "radar-conocimiento"
    if aid in INFORMES:
        f = ultimo(INFORMES[aid])
    elif aid == "conocimiento":
        f = ultimo("espejo/radar-conocimiento/entregas")
    elif aid == "estrategia":
        f = rc / "plan.md" if (rc / "plan.md").exists() else None
    else:
        f = None
    return f


def detalle(aid):
    if aid not in areas():
        return {"ordenes": "", "informe_nombre": None, "informe": "", "error": "Área desconocida"}
    inf = ultimo_informe(aid)
    return {"ordenes": leer(BASE / "ordenes" / f"{aid}.md"),
            "informe_nombre": inf.name if inf else None, "informe": leer(inf) if inf else ""}


def guardar_orden(aid, texto):
    if aid not in areas() or not texto.strip():
        raise ValueError("Área o texto no válidos")
    f = BASE / "ordenes" / f"{aid}.md"
    f.parent.mkdir(exist_ok=True)
    if not f.exists():
        f.write_text(f"# Órdenes para «{aid}»\n\n", encoding="utf-8")
    with f.open("a", encoding="utf-8") as fh:
        fh.write(f"- [ ] {dt.date.today().isoformat()} · {' '.join(texto.split())[:1000]}\n")


class H(BaseHTTPRequestHandler):
    def _j(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        if not self._local():
            return self.send_error(403)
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

    def _local(self):
        host = self.headers.get("Host", "").split(":")[0]
        origen = self.headers.get("Origin", "")
        return host in ("localhost", "127.0.0.1") and (not origen or origen in (f"http://localhost:{PUERTO}", f"http://127.0.0.1:{PUERTO}"))

    def do_POST(self):
        if not self._local():
            return self.send_error(403)
        if self.path == "/api/orden":
            try:
                n = int(self.headers.get("Content-Length", 0))
                if n > 5000:
                    raise ValueError("Orden demasiado larga")
                d = json.loads(self.rfile.read(n))
                guardar_orden(d["area"], d["texto"])
                self._j({"ok": True})
            except Exception as e:  # noqa: BLE001
                self._j({"ok": False, "error": str(e)}, 400)
        elif self.path == "/api/refrescar":
            import subprocess
            r = subprocess.run([sys.executable, str(BASE / "jefe.py"), "estado"], cwd=BASE, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
            self._j({"ok": r.returncode == 0, "error": (r.stderr or "")[-300:]})
        else:
            self.send_error(404)

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", PUERTO), H)
    except OSError:
        print(f"El puerto {PUERTO} ya está en uso: probablemente el Centro de mando ya está abierto. Abre http://localhost:{PUERTO}")
        sys.exit(1)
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
