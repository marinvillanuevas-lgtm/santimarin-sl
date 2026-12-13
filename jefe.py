"""Santi·2 — herramientas del Director General de Santimarín SL.

Uso (con el Python de Santi):
  python jefe.py estado                 -> revisa todos los departamentos, guarda estado.json y regenera sede.html
  python jefe.py orden <depto> "texto"  -> deja una orden pendiente en ordenes/<depto>.md
  python jefe.py ordenes                -> lista las órdenes pendientes de todos los departamentos
  python jefe.py sede                   -> solo regenera sede.html

Solo usa la biblioteca estándar. No envía nada fuera del ordenador.
"""
import datetime as dt
import html
import json
import re
import sqlite3
import sys
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent
RAIZ = BASE.parent
ESPEJO = BASE / "espejo"
# En la nube no existen las carpetas del PC: se lee la copia que sube el PC
# (sincronizar.py) a espejo/, con la misma estructura de carpetas. El Radar de
# Conocimiento tiene su propio repositorio: si está clonado al lado, se usa ese (más fresco).
NUBE = not (RAIZ / "radar-talentos").exists()
RC = RAIZ / "radar-conocimiento"
if NUBE:
    RAIZ = ESPEJO
    if not (RC / "ideas.json").exists():
        candidatos = [p.parent for p in BASE.parent.parent.glob("*/radar-conocimiento/ideas.json")] + \
                     [p.parent for p in BASE.parent.glob("*/ideas.json") if p.parent.name == "radar-conocimiento"]
        RC = candidatos[0] if candidatos else ESPEJO / "radar-conocimiento"
HOY = dt.date.today()

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def leer(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def dias_desde(fecha) -> int | None:
    if fecha is None:
        return None
    if isinstance(fecha, dt.datetime):
        fecha = fecha.date()
    return (HOY - fecha).days


def mtime(p: Path):
    if NUBE:
        # git no conserva las fechas de los archivos: las de espejo/ las apunta el PC en
        # espejo/fechas.json; las de un repositorio clonado salen de su último commit.
        try:
            fechas = json.loads(leer(ESPEJO / "fechas.json") or "{}")
            v = fechas.get(p.relative_to(ESPEJO).as_posix())
            return dt.datetime.fromisoformat(v) if v else None
        except ValueError:
            pass
        try:
            import subprocess
            r = subprocess.run(["git", "log", "-1", "--format=%cI", "--", p.name], cwd=p.parent,
                               capture_output=True, text=True, timeout=20)
            return dt.datetime.fromisoformat(r.stdout.strip()).replace(tzinfo=None) if r.stdout.strip() else None
        except Exception:
            return None
    try:
        return dt.datetime.fromtimestamp(p.stat().st_mtime)
    except OSError:
        return None


def panel_vivo(url: str) -> bool | None:
    if NUBE:
        return None  # desde la nube no se puede ver el PC
    try:
        with urllib.request.urlopen(url, timeout=1.5):
            return True
    except Exception:
        return False


def semaforo(dias, verde: int, ambar: int) -> str:
    if dias is None:
        return "rojo"
    if dias <= verde:
        return "verde"
    if dias <= ambar:
        return "ambar"
    return "rojo"


def seccion(texto: str, titulo: str) -> str:
    """Devuelve el cuerpo de una sección '## titulo' de un markdown."""
    m = re.search(r"^##\s+" + re.escape(titulo) + r".*?$(.*?)(?=^##\s|\Z)", texto, re.M | re.S)
    return m.group(1) if m else ""


# ---------------------------------------------------------------- órdenes

ORDENES = BASE / "ordenes"


def ordenes_de(depto: str) -> tuple[list[str], list[str]]:
    txt = leer(ORDENES / f"{depto}.md")
    pend = [l[6:].strip() for l in txt.splitlines() if l.startswith("- [ ] ")]
    hechas = [l[6:].strip() for l in txt.splitlines() if l.lower().startswith("- [x] ")]
    return pend, hechas


def dar_orden(depto: str, texto: str) -> None:
    org = json.loads(leer(BASE / "organigrama.json"))
    ids = {d["id"] for d in org["departamentos"]} | {v["id"] for v in org["vacantes"]} | {"santi", "construccion"}
    if depto not in ids:
        sys.exit(f"Departamento desconocido: {depto}. Válidos: {', '.join(sorted(ids))}")
    ORDENES.mkdir(exist_ok=True)
    f = ORDENES / f"{depto}.md"
    if not f.exists():
        f.write_text(
            f"# Órdenes para «{depto}»\n\n"
            "> Las escribe Santi·2. El departamento marca `- [x]` y añade `→ hecho: …` al terminar.\n\n",
            encoding="utf-8",
        )
    with f.open("a", encoding="utf-8") as fh:
        fh.write(f"- [ ] {HOY.isoformat()} · {texto.strip()}\n")
    print(f"Orden guardada en ordenes/{depto}.md")


# ---------------------------------------------------------------- estado por departamento

def estado_conocimiento() -> dict:
    d = RC
    fechas = sorted(
        dt.date.fromisoformat(p.stem) for p in (d / "entregas").glob("*.md") if re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.stem)
    )
    ultima = fechas[-1] if fechas else None
    lunes = HOY - dt.timedelta(days=HOY.weekday())
    semana = [f for f in fechas if f >= lunes - dt.timedelta(days=7)]
    try:
        val = json.loads(leer(d / "valoraciones.json") or "{}")
    except json.JSONDecodeError:
        val = {}
    leidas = sorted(k for k, v in val.items() if v.get("leida") or v.get("voto"))
    sin_leer = [f.isoformat() for f in fechas if f.isoformat() not in val]
    pend = [l for l in seccion(leer(d / "pendientes.md"), "Por procesar").splitlines() if l.strip().startswith("- ")]
    try:
        n_ideas = len(json.loads(leer(d / "ideas.json") or "[]"))
    except json.JSONDecodeError:
        n_ideas = None
    dias = dias_desde(ultima)
    avisos = []
    if dias is None or dias > 1:
        avisos.append(f"Última entrega hace {dias} días: la tarea de las 08:00 no se está ejecutando (¿ordenador apagado?).")
    if len(sin_leer) >= 3:
        avisos.append(f"Hay {len(sin_leer)} entregas que Santi no ha abierto ni votado.")
    return {
        "semaforo": semaforo(dias, 1, 2),
        "ultima_entrega": ultima.isoformat() if ultima else None,
        "dias_sin_entrega": dias,
        "entregas_ultimos_14_dias": len(semana),
        "ultima_leida_por_santi": leidas[-1] if leidas else None,
        "entregas_sin_leer": sin_leer,
        "enlaces_por_traducir": len(pend),
        "ideas_en_cerebro": n_ideas,
        "panel_encendido": panel_vivo("http://localhost:8780"),
        "avisos": avisos,
    }


def estado_estrategia() -> dict:
    d = RC
    plan = leer(d / "plan.md")
    m = re.search(r"^Actualizado:\s*(.+?)(?:·|$)", plan, re.M)
    mod = mtime(d / "plan.md")
    dias = dias_desde(mod)
    decision = ""
    cuerpo = seccion(plan, "Una decisión que te toca tomar")
    md = re.search(r"\*\*(.+?)\*\*", cuerpo)
    if md:
        decision = md.group(1)
    temas = re.findall(r"^\d+\.\s+(?:🪞\s*)?\*\*(.+?)\*\*", seccion(plan, "Temas para esta semana"), re.M)
    palancas = re.findall(r"^###\s+\d+\.\s+(.+)$", plan, re.M)
    estados = re.findall(r"^- \*\*Estado:\*\*\s*(.+)$", plan, re.M)
    return {
        "semaforo": semaforo(dias, 7, 9),
        "plan_actualizado": (m.group(1).strip() if m else None),
        "dias_desde_plan": dias,
        "palancas": [{"nombre": p, "estado": (estados[i] if i < len(estados) else "")} for i, p in enumerate(palancas)],
        "temas_semana": temas,
        "decision_pendiente": decision,
        "avisos": ([] if dias is not None and dias <= 7 else ["El plan semanal tiene más de una semana."]),
    }


def estado_fichajes() -> dict:
    d = RAIZ / "radar-talentos"
    out = {"avisos": []}
    db = d / "datos" / "radar.db"
    ultima = None
    try:
        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True, timeout=5)
        r = con.execute("select max(date) from channel_snapshots").fetchone()
        ultima = dt.date.fromisoformat(r[0][:10]) if r and r[0] else None
        out["cartera"] = dict(con.execute("select status, count(*) from pipeline group by status").fetchall())
        out["canales_youtube"] = con.execute("select count(*) from channels").fetchone()[0]
        out["canales_twitch"] = con.execute("select count(*) from tw_channels").fetchone()[0]
        con.close()
    except Exception as e:  # base bloqueada o inexistente
        out["avisos"].append(f"No pude leer la base del Radar: {e}")
    log = leer(d / "datos" / "tareas.log").splitlines()
    marcas = [l for l in log if re.match(r"^\[\d{4}-\d{2}-\d{2} \d{2}:\d{2}\]", l)]
    diarios = [l for l in marcas if l.rstrip().endswith("diario")]
    out["ultima_recogida_diaria"] = diarios[-1][1:17] if diarios else None
    errores = [l for l in log[-60:] if "Error" in l or "Traceback" in l]
    if errores:
        out["avisos"].append("Las últimas tareas registraron errores (p. ej. sin conexión a internet).")
    dias = dias_desde(ultima)
    out.update(
        semaforo=semaforo(dias, 1, 3),
        ultima_foto_de_datos=ultima.isoformat() if ultima else None,
        dias_sin_datos=dias,
        panel_encendido=panel_vivo("http://localhost:8765"),
    )
    if dias is not None and dias > 1:
        out["avisos"].append(f"Los datos de YouTube tienen {dias} días.")
    return out


def estado_suelo() -> dict:
    d = RAIZ / "suelo-edificable"
    mod = mtime(d / "compartir" / "datos.json")
    try:
        obs = json.loads(leer(d / "config.json")).get("observado", {})
    except json.JSONDecodeError:
        obs = {}
    dias = dias_desde(mod)
    return {
        # Es bajo demanda: no se pone en rojo por no usarse.
        "semaforo": "verde" if dias is not None and dias <= 30 else "ambar",
        "ultima_exportacion": mod.date().isoformat() if mod else None,
        "dias_desde_exportacion": dias,
        "precios_observados": len(obs),
        "panel_encendido": panel_vivo("http://localhost:8770"),
        "avisos": ([] if dias is not None and dias <= 30 else ["La página de los hermanos lleva más de un mes sin refrescarse."]),
    }


def estado_memoria() -> dict:
    partes = sorted((BASE / "partes").glob("*.md"))
    decisiones = [l for l in leer(BASE / "decisiones.md").splitlines() if l.startswith("- ")]
    try:
        n_ideas = len(json.loads(leer(RC / "ideas.json") or "[]"))
    except json.JSONDecodeError:
        n_ideas = None
    ultimo = dt.date.fromisoformat(partes[-1].stem) if partes else None
    dias = dias_desde(ultimo)
    return {
        "semaforo": semaforo(dias, 1, 3),
        "partes_guardados": len(partes),
        "ultimo_parte": ultimo.isoformat() if ultimo else None,
        "decisiones_apuntadas": len(decisiones),
        "ideas_en_cerebro": n_ideas,
        "avisos": ([] if dias is not None and dias <= 3 else ["El director lleva días sin escribir parte."]),
    }


def estado_negocios() -> dict:
    d = BASE / "negocios"
    try:
        ideas = json.loads(leer(d / "cartera.json") or "{}").get("ideas", [])
    except json.JSONDecodeError:
        return {"semaforo": "rojo", "avisos": ["negocios/cartera.json está roto."]}
    por_estado: dict[str, int] = {}
    for i in ideas:
        por_estado[i.get("estado", "?")] = por_estado.get(i.get("estado", "?"), 0) + 1
    puntuadas = sorted((i for i in ideas if isinstance(i.get("puntuacion"), (int, float))), key=lambda i: -i["puntuacion"])
    informes = sorted((d / "informes").glob("*.md"))
    ultimo = dt.date.fromisoformat(informes[-1].stem) if informes else None
    dias = dias_desde(ultimo)
    avisos = []
    if ultimo is None:
        avisos.append("Aún no hay ningún informe semanal (el primero, el miércoles).")
    elif dias > 8:
        avisos.append(f"El último informe es de hace {dias} días.")
    return {
        "semaforo": "verde" if ultimo is None or dias <= 8 else ("ambar" if dias <= 15 else "rojo"),
        "ideas_por_estado": por_estado,
        "mejor_idea": f"{puntuadas[0]['id']} {puntuadas[0]['nombre']} ({puntuadas[0]['puntuacion']})" if puntuadas else None,
        "fichas_hechas": len(list((d / "fichas").glob("*.md"))),
        "ultimo_informe": ultimo.isoformat() if ultimo else None,
        "avisos": avisos,
    }


def estado_oportunidades() -> dict:
    d = BASE / "oportunidades"
    try:
        ops = json.loads(leer(d / "radar.json") or "{}").get("oportunidades", [])
    except json.JSONDecodeError:
        return {"semaforo": "rojo", "avisos": ["oportunidades/radar.json está roto."]}
    informes = sorted((d / "informes").glob("*.md"))
    ultimo = dt.date.fromisoformat(informes[-1].stem[:10]) if informes else None
    dias = dias_desde(ultimo)
    vivas = [o for o in ops if o.get("estado") not in ("descartada", "pasada a negocios")]
    top = sorted((o for o in vivas if isinstance(o.get("puntuacion"), (int, float))), key=lambda o: -o["puntuacion"])
    avisos = []
    if ultimo is None:
        avisos.append("Aún no hay ninguna ronda del Ojeador (lunes, miércoles y viernes).")
    elif dias > 4:
        avisos.append(f"La última ronda del Ojeador es de hace {dias} días (debería ir 3 veces por semana).")
    return {
        "semaforo": "verde" if ultimo is None or dias <= 4 else ("ambar" if dias <= 8 else "rojo"),
        "oportunidades_vivas": len(vivas),
        "mejor": f"{top[0]['id']} {top[0]['nombre']} ({top[0]['puntuacion']})" if top else None,
        "ultima_ronda": ultimo.isoformat() if ultimo else None,
        "avisos": avisos,
    }


def estado_bandeja() -> list[str]:
    return [l[2:].strip() for l in seccion(leer(BASE / "bandeja.md"), "Nuevo").splitlines() if l.startswith("- ")]


def desde_pc(depto: str):
    """En la nube, Carrera y Familia salen de lo que midió el PC en su última sincronización."""
    def f() -> dict:
        pc = json.loads(leer(ESPEJO / "estado_pc.json") or "{}")
        datos = dict(pc.get("departamentos", {}).get(depto) or {"semaforo": "gris", "avisos": []})
        datos["avisos"] = list(datos.get("avisos", []))
        cuando = pc.get("fecha")
        datos["medido_en_el_pc"] = cuando
        if cuando:
            d = dias_desde(dt.datetime.fromisoformat(cuando))
            if d and d > 1:
                datos["avisos"].append(f"El PC no sincroniza desde hace {d} días: estos datos pueden estar viejos.")
        return datos
    return f


def calcular_estado() -> dict:
    org = json.loads(leer(BASE / "organigrama.json"))
    deps = {
        "memoria": estado_memoria,
        "conocimiento": estado_conocimiento,
        "estrategia": estado_estrategia,
        "negocios": estado_negocios,
        "oportunidades": estado_oportunidades,
        "fichajes": desde_pc("fichajes") if NUBE else estado_fichajes,
        "suelo": desde_pc("suelo") if NUBE else estado_suelo,
    }
    est = {"fecha": dt.datetime.now().isoformat(timespec="minutes"), "donde": "nube" if NUBE else "pc", "departamentos": {}}
    for dep in org["departamentos"]:
        f = deps.get(dep["id"])
        datos = f() if f else {"semaforo": "gris", "avisos": []}
        pend, hechas = ordenes_de(dep["id"])
        datos["ordenes_pendientes"] = pend
        datos["ordenes_hechas"] = len(hechas)
        est["departamentos"][dep["id"]] = datos
    est["para_santi"] = ordenes_de("santi")[0]
    est["construccion"] = ordenes_de("construccion")[0]
    est["bandeja"] = estado_bandeja()
    partes = sorted((BASE / "partes").glob("*.md"))
    est["ultimo_parte"] = partes[-1].stem if partes else None
    return est


# ---------------------------------------------------------------- sede.html

def md_a_html(md: str) -> str:
    out, en_lista = [], False
    for linea in md.splitlines():
        t = html.escape(linea.rstrip())
        t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
        t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
        es_item = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*)", t)
        if es_item and not en_lista:
            out.append("<ul>")
            en_lista = True
        if not es_item and en_lista:
            out.append("</ul>")
            en_lista = False
        if es_item:
            out.append(f"<li>{es_item.group(1)}</li>")
        elif t.startswith("### "):
            out.append(f"<h4>{t[4:]}</h4>")
        elif t.startswith("## "):
            out.append(f"<h3>{t[3:]}</h3>")
        elif t.startswith("# "):
            out.append(f"<h2>{t[2:]}</h2>")
        elif t.startswith("&gt;"):
            out.append(f"<p class='nota'>{t[4:].strip()}</p>")
        elif t.strip():
            out.append(f"<p>{t}</p>")
    if en_lista:
        out.append("</ul>")
    return "\n".join(out)


def hacer_sede(est: dict) -> Path:
    org = json.loads(leer(BASE / "organigrama.json"))
    e = html.escape
    tarjetas = []
    for dep in org["departamentos"]:
        s = est["departamentos"].get(dep["id"], {})
        filas = []
        for k, v in s.items():
            if k in ("semaforo", "avisos", "ordenes_pendientes", "palancas", "temas_semana") or v in (None, [], {}):
                continue
            if isinstance(v, bool):
                v = "sí" if v else "no"
            elif isinstance(v, dict):
                v = ", ".join(f"{a}: {b}" for a, b in v.items())
            elif isinstance(v, list):
                v = f"{len(v)} ({', '.join(map(str, v[:4]))}{'…' if len(v) > 4 else ''})"
            filas.append(f"<tr><td>{e(k.replace('_', ' '))}</td><td>{e(str(v))}</td></tr>")
        avisos = "".join(f"<li>{e(a)}</li>" for a in s.get("avisos", []))
        ords = "".join(f"<li>{e(o)}</li>" for o in s.get("ordenes_pendientes", []))
        panel = f"<a href='{dep['panel']}' target='_blank'>Abrir panel</a>" if dep.get("panel") else ""
        tarjetas.append(
            f"""<div class='card {s.get('semaforo','gris')}'>
  <div class='cab'><span class='luz'></span><div><b>{e(dep['nombre'])}</b><br><small>{e(dep['agente'])} · {e(dep['tipo'])}</small></div></div>
  <p class='como'>{e(dep['como_trabaja'])}</p>
  {'<ul class=avisos>' + avisos + '</ul>' if avisos else ''}
  {'<p class=sub>Órdenes pendientes</p><ul>' + ords + '</ul>' if ords else ''}
  <table>{''.join(filas)}</table>{panel}
</div>"""
        )
    vacantes = "".join(
        f"<div class='card vacante'><b>{v['prioridad']}. {e(v['nombre'])}</b><p>{e(v['para_que'])}</p><small>Falta: {e(v['depende_de'])}</small></div>"
        for v in sorted(org["vacantes"], key=lambda x: x["prioridad"])
    )
    est_e = est["departamentos"].get("estrategia", {})
    palancas = "".join(f"<li>{e(p['nombre'])} <small>— {e(p['estado'])}</small></li>" for p in est_e.get("palancas", []))
    santi = "".join(f"<li>{e(o)}</li>" for o in est.get("para_santi", [])) or "<li>Nada pendiente.</li>"
    bandeja = "".join(f"<li>{e(o)}</li>" for o in est.get("bandeja", [])) or "<li>Vacía.</li>"
    parte_html = "<p>Aún no hay ningún parte. Pídele a Santi·2 una ronda.</p>"
    if est.get("ultimo_parte"):
        parte_html = md_a_html(leer(BASE / "partes" / f"{est['ultimo_parte']}.md"))
    pagina = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Santimarín SL — Sede</title>
<style>
:root{{--bg:#f6f5f1;--card:#fff;--txt:#1d1d1b;--sub:#6b6a66;--linea:#e4e2dc;--acento:#1f4e5f}}
@media (prefers-color-scheme:dark){{:root{{--bg:#151513;--card:#1f1f1c;--txt:#ecebe6;--sub:#a3a29c;--linea:#33332f;--acento:#7fb7c9}}}}
*{{box-sizing:border-box}}body{{margin:0;font:15px/1.5 system-ui,Segoe UI,sans-serif;background:var(--bg);color:var(--txt)}}
header{{padding:28px 32px 8px}}h1{{margin:0;font-size:26px}}header p{{margin:4px 0 0;color:var(--sub)}}
main{{padding:16px 32px 48px;display:grid;gap:24px;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr)}}
@media (max-width:900px){{main{{grid-template-columns:1fr}}}}
section h2{{font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:var(--sub);margin:0 0 10px}}
.card{{background:var(--card);border:1px solid var(--linea);border-radius:12px;padding:14px 16px;margin-bottom:12px}}
.cab{{display:flex;gap:10px;align-items:center}}.luz{{width:12px;height:12px;border-radius:50%;background:#999;flex:none}}
.verde .luz{{background:#2e9e5b}}.ambar .luz{{background:#e0a100}}.rojo .luz{{background:#d0453a}}
.como{{color:var(--sub);font-size:13px;margin:8px 0}}table{{width:100%;font-size:13px;border-collapse:collapse}}
td{{padding:3px 0;border-top:1px solid var(--linea)}}td:first-child{{color:var(--sub);width:48%}}
.avisos li{{color:#c0392b}}.sub{{font-size:12px;text-transform:uppercase;color:var(--sub);margin:8px 0 0}}
.vacante{{border-style:dashed}}.vacante p{{margin:6px 0;font-size:13px}}.vacante small{{color:var(--sub)}}
.parte h2{{font-size:20px;text-transform:none;letter-spacing:0;color:var(--txt)}}.parte h3{{margin:18px 0 6px;font-size:16px}}
.nota{{color:var(--sub);font-style:italic}}a{{color:var(--acento)}}code{{font-size:13px}}
.top{{border-left:4px solid var(--acento)}}
</style></head><body>
<header><h1>Santimarín SL</h1><p>Sede · Director General: <b>Santi·2</b> · estado del {e(est['fecha'].replace('T', ' a las '))}</p></header>
<main>
<div>
  <section><h2>Te toca a ti</h2><div class='card top'><ul>{santi}</ul></div></section>
  <section class='parte'><h2>Último parte del director</h2><div class='card'>{parte_html}</div></section>
  <section><h2>Palancas hacia los 100k (del Estratega)</h2><div class='card'><ul>{palancas or '<li>Sin plan.</li>'}</ul></div></section>
</div>
<div>
  <section><h2>Departamentos</h2>{''.join(tarjetas)}</section>
  <section><h2>Tu bandeja (pendiente de repartir)</h2><div class='card'><ul>{bandeja}</ul></div></section>
  <section><h2>Vacantes por cubrir</h2>{vacantes}</section>
</div>
</main></body></html>"""
    destino = BASE / "sede.html"
    destino.write_text(pagina, encoding="utf-8")
    return destino


# ---------------------------------------------------------------- main

def hacer_portada(est: dict) -> Path:
    """README.md: la sede en texto, para leerla desde el móvil (GitHub la muestra al abrir el repositorio)."""
    org = json.loads(leer(BASE / "organigrama.json"))
    icono = {"verde": "🟢", "ambar": "🟡", "rojo": "🔴"}
    l = [
        "# Santimarín SL — Sede",
        "",
        f"Estado del {est['fecha'].replace('T', ' a las ')} (medido en {'la nube' if est.get('donde') == 'nube' else 'el PC'}). "
        "Para pedir algo, edita [bandeja.md](bandeja.md) y escribe una línea debajo de «Nuevo».",
        "",
        "## Te toca a ti",
    ]
    l += [f"- {o}" for o in est.get("para_santi", [])] or ["- Nada pendiente."]
    l += ["", "## Áreas"]
    for dep in org["departamentos"]:
        s = est["departamentos"].get(dep["id"], {})
        l.append(f"- {icono.get(s.get('semaforo'), '⚪')} **{dep['nombre']}** — {dep['agente']}")
        l += [f"  - ⚠️ {a}" for a in s.get("avisos", [])]
        l += [f"  - Orden pendiente: {o}" for o in s.get("ordenes_pendientes", [])]
    l += ["", "## Tu bandeja (sin repartir)"]
    l += [f"- {o}" for o in est.get("bandeja", [])] or ["- Vacía."]
    l += ["", "## Vacantes por cubrir"]
    l += [f"{v['prioridad']}. **{v['nombre']}**: {v['para_que']}" for v in sorted(org["vacantes"], key=lambda x: x["prioridad"])]
    if est.get("ultimo_parte"):
        l += ["", "---", "", leer(BASE / "partes" / f"{est['ultimo_parte']}.md").replace("# Parte", "## Último parte:", 1)]
    l += ["", "---", "Más: [ADN](ADN.md) · [Partes](partes/) · [Decisiones](decisiones.md) · [Órdenes](ordenes/) · [Memoria](espejo/memoria-claude/)"]
    destino = BASE / "README.md"
    destino.write_text("\n".join(l) + "\n", encoding="utf-8")
    return destino


def exportar(est: dict) -> Path:
    """movil/datos.json: todo lo que enseña la página del móvil (sede, áreas, negocios, cerebro y memoria)."""
    rc = RC
    def cargar(p: Path, defecto):
        try:
            return json.loads(leer(p) or "null") or defecto
        except json.JSONDecodeError:
            return defecto
    marcas = cargar(rc / "ideas_marcas.json", {})
    ideas = []
    for i in cargar(rc / "ideas.json", []):
        m = marcas.get(i.get("id"), {}) if isinstance(marcas, dict) else {}
        ideas.append({k: i.get(k) for k in ("id", "fecha", "idea", "detalle", "tema", "fuente", "enlace", "etiquetas", "accionable")}
                     | {"marca": m if isinstance(m, (dict, str)) else None})
    def mds(carpeta: Path, n: int) -> list[dict]:
        fs = sorted(carpeta.glob("*.md"))[-n:]
        return [{"nombre": f.stem, "texto": leer(f)} for f in reversed(fs)]
    org = cargar(BASE / "organigrama.json", {})
    datos = {
        "generado": dt.datetime.now().isoformat(timespec="minutes"),
        "estado": est,
        "organigrama": org,
        "partes": mds(BASE / "partes", 14),
        "decisiones": leer(BASE / "decisiones.md"),
        "adn": leer(BASE / "ADN.md"),
        "plan": leer(rc / "plan.md"),
        "negocios": {
            "cartera": cargar(BASE / "negocios" / "cartera.json", {}).get("ideas", []),
            "informes": mds(BASE / "negocios" / "informes", 6),
            "fichas": mds(BASE / "negocios" / "fichas", 20),
            "oportunidades": cargar(BASE / "oportunidades" / "radar.json", {}).get("oportunidades", []),
            "rondas_ojeador": mds(BASE / "oportunidades" / "informes", 9),
        },
        "borradores": mds(BASE / "borradores", 10),
        "entregas": mds(rc / "entregas", 10),
        "biblioteca": [x | {"tipo": sub} for sub in ("podcasts", "articulos", "papers")
                       for x in mds(rc / "biblioteca" / sub, 30)],
        "ideas": ideas,
        "memoria": mds(ESPEJO / "memoria-claude" if NUBE or not (Path.home() / ".claude").exists() else
                       Path.home() / ".claude" / "projects" / "C--Users-santy-CLAUDE" / "memory", 40),
    }
    destino = BASE / "movil" / "datos.json"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(json.dumps(datos, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return destino


def main(argv: list[str]) -> None:
    cmd = argv[1] if len(argv) > 1 else "estado"
    if cmd == "estado":
        est = calcular_estado()
        (BASE / "estado.json").write_text(json.dumps(est, ensure_ascii=False, indent=2), encoding="utf-8")
        hacer_sede(est)
        hacer_portada(est)
        exportar(est)
        print(json.dumps(est, ensure_ascii=False, indent=2))
    elif cmd == "sede":
        est = json.loads(leer(BASE / "estado.json") or "null") or calcular_estado()
        print(hacer_sede(est))
    elif cmd == "orden" and len(argv) >= 4:
        dar_orden(argv[2], " ".join(argv[3:]))
    elif cmd == "ordenes":
        for f in sorted(ORDENES.glob("*.md")):
            pend, _ = ordenes_de(f.stem)
            for o in pend:
                print(f"[{f.stem}] {o}")
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv)
