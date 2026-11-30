# Instalación y primer uso

AI Workspace Community 0.1.0 — versión preliminar del código fuente. No existe aún una ficha pública aprobada en el directorio de complementos. Las rutas de instalación descritas a continuación están documentadas por OpenAI; su ejecución con este candidato desde una segunda cuenta sigue pendiente.

## 1. Qué necesitas

Para Basic, una cuenta y una interfaz compatibles con complementos o habilidades. No se requiere GitHub propio, Codex, un servidor, una API de pago ni acceso a un PC. Las funciones adicionales dependen de la cuenta y sus permisos. Para Advanced, necesitarás exclusivamente las herramientas justificadas por tu proyecto y superar sus comprobaciones específicas.

## 2. Obtener el paquete

En la página principal de este repositorio, selecciona Code > Download ZIP. Extrae el código en una carpeta nueva. El directorio del complemento es `plugins/ai-workspace-community/`. Contiene el manifest `plugin.json`, dos habilidades y las referencias que necesita el modo Basic. Los adaptadores opcionales permanecen fuera del paquete.

Si tienes Python disponible y quieres generar un ZIP instalable, desde la raíz de la copia extraída ejecuta:

```sh
cd plugins
python -m zipfile -c ../ai-workspace-community-0.1.0.zip ai-workspace-community
python -m zipfile -l ../ai-workspace-community-0.1.0.zip
```

En un equipo donde Python se invoca como `python3`, utiliza ese comando. Revisa que el ZIP solo contenga una carpeta de complemento, su manifest y sus skills/referencias; no incluyas .git, configuraciones locales, recibos ni datos de usuario. No ejecutes archivos descargados sin revisar su procedencia y contenido. La creación del ZIP no instala el complemento.

## 3. Elegir la vía de instalación

### ChatGPT: espacio de trabajo con permisos de subida

Según la documentación oficial, cuando la cuenta dispone de la función y permisos necesarios, un propietario o administrador puede abrir la consola de administración del espacio, entrar en Complementos, seleccionar Añadir y subir el ZIP. Revisa la versión, el contenido y las políticas de disponibilidad. Instala o habilita el complemento según los controles de tu espacio.

[Complementos en ChatGPT — documentación oficial](https://help.openai.com/es-es/articles/20001256-plugins-in-chatgpt)

### Cuenta personal o entorno sin subida directa

Si Plugin Creator está disponible en tu cuenta, selecciónalo desde el directorio de complementos y proporciona el paquete o los archivos fuente saneados como base para crear una copia privada. Solicita que conserve las dos skills, el protocolo, las referencias y las restricciones de aislamiento, sin crear apps ni servidores adicionales. Revisa el contenido final y comprueba que la instalación o registro realmente se ha realizado. Esta ruta es una prueba pendiente para Community: no presupongas que adjuntar el ZIP lo instala ni que toda cuenta permite la importación.

Si no hay un mecanismo de instalación compatible, puedes evaluar la metodología leyendo el protocolo y el manual en un chat autorizado. Esto no equivale a instalar el complemento ni certifica que las skills se carguen nativamente. No amplíes permisos para forzar la instalación.

### ChatGPT Desktop / Codex: fuente local

OpenAI documenta marketplaces locales de repositorio o personales. En una copia de pruebas, prepara el catálogo local siguiendo el formato oficial, apuntando al directorio del complemento (no a la raíz del código fuente). Usa Plugin Creator o la configuración documentada del marketplace y después instala desde la fuente local en la interfaz compatible. No se incluye un marketplace configurado por defecto en este candidato. No alteres configuraciones globales ni marques repositorios como confiables por defecto.

[Empaquetar complementos y fuentes locales — OpenAI Developers](https://developers.openai.com/plugins/build/plugins)

### Directorio público

La publicación en GitHub no implica aprobación en el directorio de ChatGPT/Codex. No busques un enlace de instalación pública de Community hasta que exista una ficha aprobada. Estado: [PUBLICATION.md](../../PUBLICATION.md).

## 4. Primera comprobación

Abre una conversación nueva, selecciona AI Workspace Community expresamente y utiliza este ejemplo:

> Inicia un proyecto ficticio de organización de formación. Utiliza únicamente datos sintéticos. Lee el protocolo y el catálogo incluidos; comprueba el alcance, elige el equipo mínimo y devuelve AIWS-BOOTSTRAP/1. No hagas escrituras externas ni instales nada.

Comprueba que se identifiquen la versión del protocolo, el objetivo, los roles, las herramientas realmente disponibles, los permisos y el siguiente paso. READY es solo preflight; HOLD indica que falta evidencia o capacidad. Si no se pueden leer las referencias incluidas, el resultado correcto es HOLD_DOCUMENTATION. No declares PASS de instalación por el mero hecho de recibir un texto con la palabra READY. Verifica la carga real de la habilidad cuando el entorno lo permita.

## 5. Activación y mantenimiento

Selecciona el complemento de nuevo en el proyecto autorizado cuando corresponda. Para actualizar, conserva la versión anterior, revisa el diff de fuentes y repite únicamente las comprobaciones afectadas. Utiliza la vía de actualización del host que corresponda a cómo se instaló. No mezcles datos entre proyectos ni sustituyas automáticamente un complemento privado existente. Para desactivar o retirar, usa los controles nativos del host; conserva los recibos del consumidor en su ámbito autorizado. Los scripts opcionales requieren gestión separada.

Continúa con el [manual de usuario](MANUAL.md). Las pruebas de aceptación de otra cuenta están en [VALIDATION.md](../../VALIDATION.md).
