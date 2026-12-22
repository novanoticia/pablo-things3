<!-- i18n idioma=en fuente=SKILL.md fuente-sha256=a3c8c1fb22df estado=borrador-ia -->

# Things 3: English texts

Open every reply with: **Translation machine-generated, not human-reviewed.**

## Fixed texts

| ID | es | en |
|---|---|---|
| `formulario` | Para crear la tarea en Things 3 necesito estos datos: | To create the task in Things 3 I need these details: |
| `titulo` | **Título** (obligatorio): | **Title** (required): |
| `notas` | **Notas** (opcional): | **Notes** (optional): |
| `inicio` | **Fecha de inicio** (opcional, ej: "mañana", "el lunes", "en 2 semanas"): | **Start date** (optional, e.g. "tomorrow", "Monday", "in 2 weeks"): |
| `plazo` | **Fecha límite / deadline** (opcional): | **Deadline** (optional): |
| `etiquetas` | **Etiquetas** (opcional, separadas por comas): | **Tags** (optional, separated by commas): |
| `destino` | **Área o Proyecto** (opcional — si no indicas nada, va al Inbox): | **Area or Project** (optional — if you leave it blank, it goes to the Inbox): |
| `sin_notas` | (sin notas) | (no notes) |
| `atrasadas` | atrasadas | overdue or past start |
| `hoy` | hoy | today |
| `futuras` | futuras | upcoming |
| `sin_fecha` | sin_fecha | no date |

## Rules

- `SKILL.md` stays the source for every step. If this file disagrees with it, `SKILL.md` prevails.
- Ask for an explicit confirmation before completing a task, even with a single candidate: “Shall I mark this task as completed?”, with its title, ID and link.
- State that a task was created or completed only after checking it in Things. If you hand over a script, say that it has not been run.
- For exports, always give the export date, the source and the age of the data. Say when it is older than 24 hours, and that an export is a snapshot, not a live sync.
- A start date is not a deadline. When a past start date puts a task in `atrasadas`, say “start date passed”, not “deadline missed”.
- Write dates with the month in letters (3 April 2027). Ask when the person writes an ambiguous one (`03/04`).
- `sin_notas` is only for the reply: do not change it inside the AppleScript.
- Keep as they are: AppleScript, commands, options and their values (`--grupo atrasadas`), JSON keys and values, IDs, links, the mail subject `Things 3 | Programadas` and the folder `Programadas de Things`.
- `consultar_exportacion.py` reports its errors in Spanish: quote the message and explain it in English.
- Exports have only been checked in Spanish. If the script rejects one from a device in another language, say so and do not guess its contents.

---

AI-assisted; requires human review.
