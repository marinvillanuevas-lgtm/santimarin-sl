# Santimarín SL

Tu empresa de agentes. Existe para una sola cosa: **potenciarte a ti** (más dinero, más reconocimiento y más tiempo para tu familia).

## Quién manda
- **Tú (Presidente):** decides, apruebas y pides cosas.
- **Santi·2 (Director General):** tu segundo yo. Cada día revisa todos los departamentos, reparte lo que pides, decide qué es lo más importante y te deja **como mucho 3 tareas cortas**.
- **Departamentos:** Formación e Inteligencia (Radar de Conocimiento), Estrategia (Estratega del domingo), Fichajes (Radar de Talentos) e Inmobiliaria familiar (Radar de Suelo).
- **Vacantes** que iremos creando: marca personal, secretaría de correo y WhatsApp, comercial de marcas y finanzas personales.

## Cómo se usa (3 cosas)
1. **Mira la sede:** abre `sede.html` con doble clic. Arriba tienes «Te toca a ti» y el último parte del director; a la derecha, el semáforo de cada departamento.
2. **Pide cosas:** escribe una línea en `bandeja.md`, debajo de «Nuevo». Santi·2 la reparte en su siguiente ronda.
3. **Llama al director cuando quieras:** en Claude, escribe «Santi·2, haz una ronda». Si no, la hace solo cada día a las 10:30 (con el ordenador encendido y la app de Claude abierta).

## En la nube
Santimarín SL vive en un repositorio privado de GitHub (`santimarin-sl`). Santi·2 hace su ronda allí aunque tu PC esté apagado, y desde el móvil (app de GitHub) ves la portada y escribes en `bandeja.md`.
Tu PC se sincroniza solo cada 30 minutos (`sincronizar.py`, tarea de Windows «Santimarín SL - Sincronizar con la nube»): sube una copia de lecturas, plan, ideas y memoria a `espejo/` y baja las órdenes del director. Nunca sube claves ni bases de datos. Para quitar la tarea: `programar_sincronizacion.ps1 -Quitar`.

## Archivos
| Archivo | Qué es |
|---|---|
| `ADN.md` | La constitución: misión, quién eres y las reglas. Solo la cambias tú. |
| `organigrama.json` | Departamentos, agentes y vacantes. |
| `INSTRUCCIONES-DIRECTOR.md` | Cómo trabaja Santi·2. |
| `bandeja.md` | Tus peticiones. |
| `partes/` | Un parte por día del director. |
| `ordenes/` | Órdenes para cada departamento; `santi.md` son las tuyas y `construccion.md` los encargos para construir con Claude. |
| `borradores/` | Lo que Santi·2 te prepara (guiones, listas, textos). |
| `decisiones.md` | Por qué el director decidió cada cosa. |
| `jefe.py` / `estado.json` / `sede.html` | La herramienta que revisa el estado y la página de la sede (se regeneran solas). |
