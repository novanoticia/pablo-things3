---
name: things3
description: Gestiona tareas en Things 3. Crea, lista y completa tareas mediante AppleScript; consulta también las exportaciones diarias desde ChatGPT sin Mac. Recoge datos del usuario, interpreta fechas en lenguaje natural y ejecuta el script vía osascript.
---

# Comando /things3

Cuando el usuario invoque este comando, detecta la intención (crear, listar o completar) y sigue el flujo correspondiente del skill `things3`:

**Para crear una tarea:**
1. Presenta el formulario de recogida de datos (título, notas, fecha de inicio, deadline, etiquetas, área/proyecto)
2. Espera la respuesta completa del usuario
3. Interpreta las fechas en lenguaje natural y conviértelas en fechas AppleScript creadas por componentes (paso A2 del skill)
4. Construye el AppleScript con solo los campos proporcionados
5. Ejecuta con el conector Control your Mac → osascript; si no está disponible, genera el script completo con valores reales (nunca con `...`) para ejecución manual en Terminal
6. Confirma únicamente tras ejecución verificada (título, destino, fechas, etiquetas, ID y enlace); si entregas un script, indica que no se ha ejecutado.

**Para listar tareas:**
1. Desde ChatGPT, consulta la exportación diaria más reciente según la sección D de la habilidad; valida el adjunto completo, fecha, ID y recuento. No ejecutes AppleScript en la nube.
2. Con acceso al Mac y consulta en vivo, conserva el flujo B: si no se especifica ámbito, lista primero las áreas.
3. Presenta tareas con ID, enlace, fuente y antigüedad; separa atrasadas, hoy y futuras. No confundir fecha de inicio y plazo.

**Para completar una tarea:**
1. Identifica candidatas con ID único, usando datos en vivo o exportación según acceso.
2. Presenta resultados y pide confirmación explícita del ID seleccionado.
3. Solo en el Mac autorizado, verifica la tarea por ID y su estado abierto; ejecuta el flujo C. Sin Mac, ofrece abrir Things o un script manual; no afirmar que se ha completado.
4. Confirma únicamente tras verificar el estado actualizado en Things.

<!-- i18n:inicio -->
Si la primera línea lleva `idioma=xx`, aplica antes de nada el apartado «Idioma» del skill `things3`. Sin esa marca, el idioma no cambia.
<!-- i18n:fin -->

Consulta el skill `things3` para las plantillas AppleScript completas y los errores a evitar.
