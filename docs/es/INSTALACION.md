# Instalación y primer uso

AI Workspace Community 0.1.3 — versión preliminar del código fuente. No existe aún una ficha pública aprobada en el directorio de complementos. Las rutas de instalación descritas a continuación están documentadas por OpenAI; su ejecución con este candidato desde una segunda cuenta sigue pendiente.

## 1. Qué necesitas

Para Basic, una cuenta y una interfaz compatibles con complementos o habilidades. No se requiere GitHub propio, Codex, un servidor, una API de pago ni acceso a un PC. Las funciones adicionales dependen de la cuenta y sus permisos. Para Advanced, necesitarás exclusivamente las herramientas justificadas por tu proyecto y superar sus comprobaciones específicas.

## 2. Obtener el paquete

[Descarga el ZIP 0.3.0](../../downloads/ai-workspace-community-0.3.0.zip) | [SHA-256](../../downloads/ai-workspace-community-0.3.0.zip.sha256). Si tu host admite subir ZIP, no necesitas Python ni extraerlo. Los siguientes pasos para obtener y empaquetar el código son opcionales.

En la página principal de este repositorio, selecciona Code > Download ZIP. Extrae el código en una carpeta nueva. El directorio del complemento es `plugins/ai-workspace-community/`. Contiene el manifest `plugin.json`, dos habilidades y las referencias que necesita el modo Basic. Los adaptadores opcionales permanecen fuera del paquete.

Si tienes Python disponible y quieres generar un ZIP instalable, desde la raíz de la copia extraída ejecuta:

```sh
cd plugins
python -m zipfile -c ../ai-workspace-community-0.3.0.zip ai-workspace-community
python -m zipfile -l ../ai-workspace-community-0.3.0.zip
```

En un equipo donde Python se invoca como `python3`, utiliza ese comando. Revisa que el ZIP solo contenga una carpeta de complemento, su manifest y sus skills/referencias; no incluyas .git, configuraciones locales, recibos ni datos de usuario. No ejecutes archivos descargados sin revisar su procedencia y contenido. La creación del ZIP no instala el complemento.

## 3. Elegir la vía de instalación

### ChatGPT: espacio de trabajo con permisos de subida

Según la documentación oficial, cuando la cuenta dispone de la función y permisos necesarios, un propietario o administrador puede abrir la consola de administración del espacio, entrar en Complementos, seleccionar Añadir y subir el ZIP. Revisa la versión, el contenido y las políticas de disponibilidad. Instala o habilita el complemento según los controles de tu espacio.

[Complementos en ChatGPT — documentación oficial](https://help.openai.com/es-es/articles/20001256-plugins-in-chatgpt)

### Cuenta personal o entorno sin subida directa

Si Plugin Creator está disponible en tu cuenta, selecciónalo desde el directorio de complementos y proporciona el paquete o los archivos fuente saneados como base para crear una copia privada. Solicita que conserve las dos skills, el protocolo, las referencias y las restricciones de aislamiento, sin crear apps ni servidores adicionales. Revisa el contenido final y comprueba que la instalación o registro realmente se ha realizado. La importación privada de 0.1.2 y la actualización privada a 0.1.3 con relectura exacta de nueve archivos se han comprobado en una cuenta; la carga funcional de 0.1.3 en un chat nuevo y la compatibilidad con otras cuentas siguen pendientes. No presupongas que adjuntar el ZIP lo instala ni que toda cuenta permite la importación. Consulta el [estado técnico actual](../../READINESS.md).

Si no hay un mecanismo de instalación compatible, puedes evaluar la metodología leyendo el protocolo y el manual en un chat autorizado. Esto no equivale a instalar el complemento ni certifica que las skills se carguen nativamente. No amplíes permisos para forzar la instalación.

### ChatGPT Desktop / Codex: fuente local

Este repositorio incluye el marketplace nativo .agents/plugins/marketplace.json. Si tu CLI admite el comando documentado, registra la fuente con codex plugin marketplace add vmoralessa/ai-workspace-community --ref main. Revisa la revisión y el catálogo, reinicia la aplicación de escritorio si corresponde y selecciona AI Workspace Community en esa fuente. El comando registra una fuente, no demuestra instalación ni ejecución. Para retirar la fuente, usa el control nativo o codex plugin marketplace remove aiws-community tras confirmar que es la correcta. No alteres configuraciones globales ni concedas confianza por defecto. Esta ruta no está validada aún desde otra cuenta.

[Empaquetar complementos y fuentes locales — OpenAI Developers](https://developers.openai.com/plugins/build/plugins)

### Directorio público

La publicación en GitHub no implica aprobación en el directorio de ChatGPT/Codex. No busques un enlace de instalación pública de Community hasta que exista una ficha aprobada. Estado: [PUBLICATION.md](../../PUBLICATION.md).

## 4. Primera comprobación

Si el host ofrece la configuración inicial nativa, ejecútala después de instalar. Alternativamente:

Abre una conversación nueva, selecciona AI Workspace Community expresamente y utiliza este ejemplo:

> Inicia un proyecto ficticio de organización de formación. Utiliza únicamente datos sintéticos. Lee el protocolo y el catálogo incluidos; comprueba el alcance, elige el equipo mínimo y devuelve AIWS-BOOTSTRAP/1. No hagas escrituras externas ni instales nada.

Comprueba que se identifiquen la versión del protocolo, el objetivo, los roles, las herramientas realmente disponibles, los permisos y el siguiente paso. READY es solo preflight; HOLD indica que falta evidencia o capacidad. Si no se pueden leer las referencias incluidas, el resultado correcto es HOLD_DOCUMENTATION. No declares PASS de instalación por el mero hecho de recibir un texto con la palabra READY. Verifica la carga real de la habilidad cuando el entorno lo permita.

## 5. Activación y mantenimiento

Selecciona el complemento de nuevo en el proyecto autorizado cuando corresponda. Para actualizar, conserva la versión anterior, revisa el diff de fuentes y repite únicamente las comprobaciones afectadas. Utiliza la vía de actualización del host que corresponda a cómo se instaló. No mezcles datos entre proyectos ni sustituyas automáticamente un complemento privado existente. Para desactivar o retirar, usa los controles nativos del host; conserva los recibos del consumidor en su ámbito autorizado. Los scripts opcionales requieren gestión separada.

Continúa con el [manual de usuario](MANUAL.md). Las pruebas de aceptación de otra cuenta están en [VALIDATION.md](../../VALIDATION.md).

Para 0.1.3 se ha actualizado el complemento privado y los nueve archivos de origen coinciden con la relectura. Comprueba en una conversación nueva la sección 3b y su comportamiento: una release almacenada no demuestra su carga efectiva. Se mantienen los gates de directorio y Advanced.

Después del primer uso, consulta [casos prácticos](CASOS-DE-USO.md) y [FAQ](FAQ.md). Si necesitas ejecución independiente, sigue [preflight Advanced](AVANZADO.md); no es un requisito de Basic.

## Estado de la distribución 0.3.0

**Distribución vigente — 0.3.0 preliminar (01/12/2026).** Publicación privada confirmada; 9/9 archivos fuente coinciden con la revisión inmutable `ea137e7d8862414a36880af2b461bc4313c20035`. Regresión programada de solo lectura `AIWS-SCHEDULE-REGRESSION-030-COMMUNITY-001`: 5/5 controles reportados (cuatro decisiones sintéticas y HTTP 404 real), 5/5 documentos exactos y cero efectos externos. Inventario nativo vacío. Recuperación documental validada únicamente en este alcance; carga programada nativa, activación en otra cuenta, aislamiento técnico y Advanced real sin acreditar. No supone aprobación del directorio público ni ampliación de permisos.
