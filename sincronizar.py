"""Sincroniza Santimarín SL entre tu PC y la nube (GitHub).

Lo ejecuta una tarea de Windows cada 30 minutos mientras el PC está encendido:
  1. Guarda lo que hayan cambiado los agentes del PC (p. ej. órdenes marcadas como hechas).
  2. Baja de la nube lo que haya escrito Santi·2 (partes, órdenes, bandeja).
  3. Copia en espejo/ lo que Santi·2 necesita leer de las otras carpetas y tu memoria.
  4. Mide el estado de las áreas que solo se pueden medir aquí (Radar de Talentos y de Suelo).
  5. Lo sube todo a la nube.

Uso: python sincronizar.py        (python sincronizar.py --sin-subir para probar sin internet)
"""
import datetime as dt
import json
import shutil
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
RAIZ = BASE.parent
ESPEJO = BASE / "espejo"
MEMORIA_CLAUDE = Path.home() / ".claude" / "projects" / "C--Users-santy-CLAUDE" / "memory"
GIT = r"C:\Program Files\Git\cmd\git.exe"
LOG = BASE / "sincronizacion.log"

# Qué se copia a espejo/ (rutas relativas a C:\Users\santy\CLAUDE). Nunca claves ni bases de datos.
COPIAR = {
    "radar-conocimiento": [
        "perfil.md", "plan.md", "historial.md", "pendientes.md",
        "conocete.json", "valoraciones.json", "ideas.json", "ideas_marcas.json",
        "estanteria.json", "estanteria_marcas.json", "puente/radar_talentos.json",
        "entregas/*.md", "biblioteca/**/*.md",
    ],
    "radar-talentos": ["LEEME.md"],
    "suelo-edificable": ["LEEME.md", "ANALISIS.md"],
}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def log(msg: str) -> None:
    linea = f"[{dt.datetime.now():%Y-%m-%d %H:%M}] {msg}"
    print(linea)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(linea + "\n")


CONOCIMIENTO = RAIZ / "radar-conocimiento"  # segundo repositorio (radar-conocimiento en GitHub)


def git(*args: str, ok_si_falla: bool = False, cwd: Path = BASE) -> subprocess.CompletedProcess:
    r = subprocess.run([GIT, *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0 and not ok_si_falla:
        raise RuntimeError(f"git {' '.join(args)} ({cwd.name}): {r.stderr.strip() or r.stdout.strip()}")
    return r


def guardar_cambios(mensaje: str, cwd: Path = BASE) -> None:
    git("add", "-A", cwd=cwd)
    if git("diff", "--cached", "--quiet", ok_si_falla=True, cwd=cwd).returncode != 0:
        git("commit", "-m", mensaje, cwd=cwd)


def bajar(cwd: Path = BASE) -> None:
    # -X theirs: si choca algo, gana la versión del PC que se está reaplicando
    # (en la práctica solo chocan estado.json y README.md, que se regeneran igualmente).
    git("pull", "--rebase", "-X", "theirs", "origin", "main", cwd=cwd)


def sincronizar_conocimiento() -> None:
    """El Radar de Conocimiento vive en su propio repositorio: el agente diario escribe en la nube
    y el panel del PC (votos, marcas) escribe aquí. Se suben y bajan los cambios de los dos lados."""
    if not (CONOCIMIENTO / ".git").exists() or not git("remote", ok_si_falla=True, cwd=CONOCIMIENTO).stdout.strip():
        return
    guardar_cambios("PC: cambios del panel de Conocimiento", CONOCIMIENTO)
    bajar(CONOCIMIENTO)
    subprocess.run([sys.executable, "indice.py"], cwd=CONOCIMIENTO, capture_output=True)
    guardar_cambios("PC: índice", CONOCIMIENTO)
    git("push", "origin", "HEAD:main", cwd=CONOCIMIENTO)


def copiar_espejo() -> None:
    if ESPEJO.exists():
        shutil.rmtree(ESPEJO)
    fechas = {}
    for carpeta, patrones in COPIAR.items():
        for patron in patrones:
            for origen in (RAIZ / carpeta).glob(patron):
                if not origen.is_file():
                    continue
                rel = origen.relative_to(RAIZ)
                destino = ESPEJO / rel
                destino.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(origen, destino)
                fechas[rel.as_posix()] = dt.datetime.fromtimestamp(origen.stat().st_mtime).isoformat(timespec="seconds")
    if MEMORIA_CLAUDE.exists():
        for origen in MEMORIA_CLAUDE.glob("*.md"):
            destino = ESPEJO / "memoria-claude" / origen.name
            destino.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(origen, destino)
    (ESPEJO / "fechas.json").write_text(json.dumps(fechas, ensure_ascii=False, indent=1), encoding="utf-8")


def medir_estado() -> None:
    sys.path.insert(0, str(BASE))
    import jefe  # en el PC, jefe.py lee las carpetas de verdad

    est = jefe.calcular_estado()
    (BASE / "estado.json").write_text(json.dumps(est, ensure_ascii=False, indent=2), encoding="utf-8")
    jefe.hacer_sede(est)
    jefe.hacer_portada(est)
    jefe.exportar(est)
    pc = {"fecha": est["fecha"], "departamentos": {k: est["departamentos"][k] for k in ("fichajes", "suelo")}}
    (ESPEJO / "estado_pc.json").write_text(json.dumps(pc, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> None:
    subir = "--sin-subir" not in sys.argv
    try:
        if subir:
            try:
                sincronizar_conocimiento()
            except Exception as e:  # que un fallo aquí no pare la empresa
                log(f"AVISO Conocimiento: {e}")
            guardar_cambios("PC: cambios de los agentes locales")
            bajar()
        copiar_espejo()
        medir_estado()
        if subir:
            guardar_cambios(f"PC: sincronización {dt.datetime.now():%Y-%m-%d %H:%M}")
            bajar()
            git("push", "origin", "HEAD:main")
        log("Sincronización correcta" + ("" if subir else " (sin subir)"))
    except Exception as e:
        log(f"ERROR: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
