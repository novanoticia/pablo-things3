# Registro de cambios

## 0.4.0 — 2026-12-22

### Añadido

- Respuestas en inglés y francés con `idioma=en` o `idioma=fr` en la primera línea del mensaje. Sin la marca, se responde como hasta ahora. Las traducciones son `borrador-ia`: ninguna persona las ha revisado.
- Pruebas de coherencia del repositorio, CI en Linux y macOS, `SECURITY.md` y este registro.

### Corregido

- Las listas Hoy, Bandeja de entrada y Programadas se piden por su ID interno. `list "Today"` da error cuando Things está en español.
- Las fechas se crean por componentes. Con la región de Estados Unidos, `date "03/04/2027"` se leía como 4 de marzo.
- La fecha de inicio se asigna con `schedule`. Antes se usaba `activation date`, que es de solo lectura: Things daba error y dejaba la tarea creada sin fecha.

### Limitaciones

- Estas correcciones se aplican también sin marca de idioma.
- La `description` del skill no cambia, así que sus frases de activación siguen solo en español.
- Los errores del lector de exportaciones siguen en español, y solo se han comprobado exportaciones en español.
- No se han ejecutado escenarios de comportamiento con un modelo en inglés ni en francés.

## 0.3.1 — 2026-12-16

- Atajo público «Enviar programadas de Things» en iCloud y archivo `.shortcut` en el repositorio.
- README ampliado con la instalación del atajo, el correo y la automatización diaria.

## 0.3.0 — 2026-12-12

- Consulta desde ChatGPT de las exportaciones diarias, sin acceso al Mac y en modo de solo lectura.
- Clasificación en atrasadas, hoy, futuras y sin fecha, con ID, enlace y antigüedad de los datos.
- Validación del JSON y detección de duplicados.

## 0.2.0 — 2026-10-15

- Primera versión publicada como release: skill y comando para gestionar tareas en Things 3 mediante AppleScript.

---

Elaborado con asistencia de IA; requiere revisión humana.
