# pablo-things3

[![Versión en main](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnovanoticia%2Fpablo-things3%2Fmain%2Fplugin.json&query=%24.version&prefix=v&label=Versi%C3%B3n%20en%20main&color=blue)](https://github.com/novanoticia/pablo-things3/blob/main/plugin.json)
[![Última versión publicada](https://img.shields.io/github/v/release/novanoticia/pablo-things3?display_name=tag&label=%C3%9Altima%20versi%C3%B3n%20publicada&color=green)](https://github.com/novanoticia/pablo-things3/releases/latest)

Plugin para **crear, listar y completar** tareas en **Things 3** desde Claude Code y Cowork mediante AppleScript, y para consultar exportaciones diarias desde ChatGPT sin acceso al Mac.

**En esta página:** [En 3 pasos](#en-3-pasos) · [Instalación](#instalación) · [ChatGPT y atajo de Apple](#consultar-desde-chatgpt-sin-mac) · [Qué hace](#qué-hace) · [Cómo usarlo](#cómo-usarlo) · [Campos disponibles](#campos-disponibles) · [Requisitos](#requisitos) · [Limitaciones](#limitaciones-conocidas)

## En 3 pasos

1. **Instálalo** en Claude Code con los tres comandos de [Instalación](#instalación) (en Cowork, sube el repo comprimido).
2. **Pídeselo con tus palabras**: «crea una tarea en Things 3 para revisar el contrato», «qué tengo pendiente hoy en Things», «marca como hecha la de llamar al médico».
3. **Confirma** lo que te propone. Antes de completar una tarea siempre te enseña las candidatas y espera tu «sí».


## Instalación

### Desde el marketplace (recomendado)

```
/plugin marketplace add https://github.com/novanoticia/pablo-things3
/plugin install pablo-things3@pablo-things3
/reload-plugins
```

Lo que va después de la arroba es el nombre del **marketplace** (el campo `name` de
`.claude-plugin/marketplace.json`), no un usuario de GitHub. Aquí los dos coinciden
porque el repositorio publica un único plugin.

### Sin instalar nada, para probarlo

```bash
git clone https://github.com/novanoticia/pablo-things3
claude --plugin-dir ./pablo-things3
```

### En Cowork

Comprime la **raíz del repositorio** —donde están `plugin.json`, `.claude-plugin/` y
`skills/`— y súbela en *Customize → Plugins → Upload*.

### Actualizar

```
/plugin marketplace update pablo-things3
/plugin update pablo-things3
/reload-plugins
```

## Consultar desde ChatGPT (sin Mac)

Importa la carpeta `skills/things3` como habilidad en un cliente que admita ese formato (para ChatGPT, usar el ZIP de la habilidad cuando la cuenta permita instalarla). Conecta iCloud Mail si está disponible o adjunta el JSON de «Enviar programadas de Things». La habilidad descubre la carpeta `Programadas de Things`, busca el asunto `Things 3 | Programadas`, descarga y valida la exportación más reciente; no depende de AppleScript para leer.

Ejemplos: «¿Qué tareas atrasadas tengo?», «¿Qué tengo programado para mañana?», «¿Qué plazos vencen esta semana?». Distingue inicio y plazo, conserva ID y enlace, e indica fecha y antigüedad de los datos. No confunde una instantánea con sincronización en vivo. El formato observado y las reglas están en [exportaciones.md](skills/things3/references/exportaciones.md). El lector Python es opcional; requiere Python 3.9+ y datos de zona horaria Europe/Madrid.

### Instalar y configurar el atajo de Apple

**[Descargar el atajo «Enviar programadas de Things» desde iCloud](https://www.icloud.com/shortcuts/2532201f851b48b9b9ef0051602b12ce)**

Descarga alternativa: **[archivo .shortcut alojado en GitHub](./Enviar%20programadas%20de%20Things%20plantilla%20.shortcut?raw=true)**. Abre el archivo en Atajos y revisa la configuración del correo antes de ejecutarlo.

1. Añade el atajo a tu iPhone o iPad con Things 3 instalado.
2. En la pregunta de importación, introduce tu propia dirección de correo electrónico como destinatario. Antes de ejecutar, revisa también la cuenta remitente y las demás acciones. Conserva el asunto `Things 3 | Programadas`.
3. Ejecuta una prueba y comprueba que recibes el JSON adjunto. Si usas iCloud Mail, crea una carpeta llamada `Programadas de Things` y organiza allí los mensajes del atajo.
4. Si quieres una exportación diaria, configura una automatización personal en Atajos (por ejemplo, a las 21:00) que ejecute el atajo sin intervención cuando el sistema lo permita.
5. Conecta iCloud Mail a ChatGPT o adjunta el JSON manualmente y consulta tus tareas con la habilidad.

El enlace instala el atajo, no la automatización diaria. **Privacidad:** comprueba que el destinatario sea tu propia dirección; las exportaciones pueden contener notas y otros datos personales. La consulta remota es de solo lectura y no requiere acceso al Mac.

## Qué hace

**Crear tareas**

- Recoge los datos de la tarea mediante un formulario conversacional
- Interpreta fechas en lenguaje natural ("mañana", "el lunes", "en 2 semanas")
- Genera y ejecuta el AppleScript correspondiente vía `osascript`
- Confirma lo que se ha creado

**Listar tareas**

- De un área, de un proyecto o de Hoy (*Today*)
- En modo local, si no dices de dónde, primero te enseña tus áreas para que elijas
- En modo remoto, consulta las tareas de la exportación y distingue atrasadas, hoy, futuras y sin fecha; no presupone cobertura de todas las listas

**Completar tareas**

- Por nombre (completo o parcial) o por su posición en una lista recién mostrada («la primera»)
- Busca las candidatas por ID y **pide confirmación antes de marcar** ninguna como hecha; verifica el ID y estado en el Mac antes de cambiarlo

## Cómo usarlo

**Lenguaje natural** — simplemente menciona Things 3:
- "Crea una tarea en Things 3 para revisar el contrato"
- "Añade a Things que tengo que llamar al médico el viernes"
- "Ponlo en Things con deadline el 1 de abril"
- "Qué tengo pendiente en Things" / "Muéstrame mis tareas del área Informática"
- "Completa la tarea de revisar el contrato" / "Tacha la primera"

**Comando directo** — instalado como plugin, el comando va namespaced:

| Qué escribes | Qué hace |
|---|---|
| `/pablo-things3:things3` | Detecta si quieres crear, listar o completar. Forma canónica. |
| `/things3` | Atajo. Funciona igual, salvo que otro plugin instalado use ya ese nombre. |

Escribe `/` y teclea `thin` para que el autocompletado lo ofrezca. Si no aparece,
ejecuta `/reload-plugins`.

## Idiomas · Languages · Langues

Por defecto, todo sigue en español. Para cambiar el idioma de las respuestas, escribe la marca en la primera línea:

| Idioma | Marca | Ejemplo | Estado (2026-12-22) |
|---|---|---|---|
| Español | ninguna o `idioma=es` | `/pablo-things3:things3 qué tengo hoy` | original |
| English | `idioma=en` | `/pablo-things3:things3 idioma=en what is due today` | `borrador-ia` |
| Français | `idioma=fr` | `/pablo-things3:things3 idioma=fr mes tâches du jour` | `borrador-ia` |

- **English:** add `idioma=en` to the first line of your message. Machine translation, not human-reviewed.
- **Français :** ajoute `idioma=fr` à la première ligne de ton message. Traduction automatique, non révisée par une personne.

No se traducen el AppleScript, los comandos, los ID, los enlaces, el JSON ni el contenido de tus tareas. Los errores del lector Python salen en español y el asistente los explica. Las exportaciones solo se han comprobado en español. Para añadir un idioma, copia `skills/things3/references/i18n/en.md`, tradúcelo, añade su código al apartado «Idioma» de `SKILL.md` y a esta tabla, inclúyelo en `IDIOMAS` de `tests/test_repo.py` y pasa las pruebas. Si cambias `SKILL.md`, revisa las traducciones y actualiza su `fuente-sha256`; la prueba indica el valor esperado.

## Campos disponibles

| Campo | Requerido | Notas |
|-------|-----------|-------|
| Título | Sí | Nombre de la tarea |
| Notas | No | Descripción o contexto adicional |
| Fecha de inicio | No | Cuándo aparece en "Hoy" |
| Deadline | No | Fecha límite visible en Things |
| Etiquetas | No | Se crean automáticamente si no existen |
| Área / Proyecto | No | Si no se indica, va al Inbox |

## Compatibilidad con otros clientes

> **Compatible con [Agent Plugins 1.0.0](https://agent-plugins.org/specification)** —
> el formato portátil de empaquetado de la Agentic AI Foundation (OpenAI, Amazon,
> Microsoft, Cursor y Vercel, con Google como *core maintainer*). El paquete lleva el
> manifiesto portable `plugin.json` en la raíz y el skill en `skills/things3/SKILL.md`,
> así que cualquier cliente conformante lo descubre.
>
> **Qué necesita el cliente para ejecutarlo.** El skill viaja a cualquier cliente
> conformante, pero para *crear tareas de verdad* el cliente tiene que poder ejecutar
> `osascript` en el mismo Mac donde está Things 3. Con esa capacidad funciona; sin ella
> el skill sigue siendo útil —entrega el AppleScript listo para pegar en Terminal— pero
> no actúa por sí mismo en operaciones de escritura. Para consultas remotas, puede
> usar un conector de correo con acceso a adjuntos o un archivo aportado por el usuario.
>
> Deliberadamente no lleva una lista de qué productos pueden y no pueden: las
> capacidades de cada cliente cambian y una lista así envejece mal. Si no sabes si el
> tuyo puede, pídele que ejecute `osascript -e 'tell application "Things3" to activate'`
> y observa si Things 3 se abre.

## Requisitos

- Para consulta remota: exportación JSON legible, conector de correo o archivo adjunto.
- Para operaciones en vivo: **Things 3** instalado en el Mac
- **Control your Mac** (conector de Cowork) para ejecutar `osascript` automáticamente
  - Si no está disponible, el plugin entrega el script para ejecutarlo manualmente en Terminal

## Limitaciones conocidas

- Things 3 no soporta recordatorios (`remind me at`) vía AppleScript en versiones recientes — no se usa
- Los nombres de área/proyecto deben existir previamente en Things 3

- La consulta remota es de solo lectura y puede contener datos antiguos; no permite crear ni completar tareas. Los enlaces requieren un dispositivo con Things y soporte del esquema `things:///`.

## Desarrollo

Los cambios de cada versión están en [CHANGELOG.md](CHANGELOG.md) y la forma de comunicar una vulnerabilidad, en [SECURITY.md](SECURITY.md). Para pasar las pruebas (Python 3.9 o posterior, sin dependencias):

```bash
python3 -B -m unittest discover -s skills/things3/scripts
python3 -B -m unittest discover -s tests
```

---

Las secciones «Idiomas» y «Desarrollo» se han elaborado con asistencia de IA; requieren revisión humana.
