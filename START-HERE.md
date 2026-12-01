# Start here / Empieza aquí

**AI Workspace Community 0.1.3 - source preview.** No approved public plugin-directory listing yet. [Current technical readiness / Estado técnico actual](READINESS.md). Basic is accepted only in the bounded preview scope; Advanced live dispatch remains disabled.

## Español

1. **Descarga el complemento:** [ZIP 0.3.0](downloads/ai-workspace-community-0.3.0.zip). En GitHub, utiliza Download raw file si aparece la vista del archivo. [SHA-256](downloads/ai-workspace-community-0.3.0.zip.sha256). No necesitas Python ni extraer el ZIP si el host admite su subida.
2. **Instálalo mediante una vía compatible con tu cuenta.** Si tienes permisos de subida en ChatGPT, usa Admin > Plugins > Add > Upload plugin. Si no, solicita a Plugin Creator una copia privada fiel del paquete, solo si esa función está disponible. ChatGPT Desktop/Codex puede usar el catálogo nativo incluido. Consulta [instalación](docs/es/INSTALACION.md). Adjuntar un ZIP no equivale a instalarlo.
3. **Ejecuta la configuración inicial nativa**, cuando el host la ofrezca, o selecciona expresamente AI Workspace Community y escribe:

> Quiero organizar mi primer proyecto con AI Workspace Community. Ayúdame a definir el objetivo, descubre las capacidades disponibles y selecciona la modalidad mínima necesaria. Utiliza solo datos de este proyecto autorizado. No instales servicios ni amplíes permisos por defecto.

Basic no requiere un repositorio propio, PC local ni Codex. Advanced es opcional, con preflight específico y ejecución real del adaptador de revisión aún deshabilitada. La configuración nativa y la prueba en otra cuenta están pendientes de validación efectiva.

## English

1. Download the [0.3.0 plugin ZIP](downloads/ai-workspace-community-0.3.0.zip) and [SHA-256](downloads/ai-workspace-community-0.3.0.zip.sha256). No Python or extraction is needed for a host that supports ZIP upload.
2. Install through an eligible route: workspace ZIP upload, private creation with Plugin Creator if available, or the bundled Desktop/Codex repo marketplace. See [installation](docs/en/INSTALLATION.md).
3. Run native setup if offered, or explicitly select AI Workspace Community and ask:

> Start my first authorized project with AI Workspace Community. Help me define the goal, discover available capabilities and choose the smallest sufficient mode. Use only this project's data. Do not install services or expand permissions by default.

Setup uses the existing bootstrap skill. Basic needs no personal repository or local executor. Advanced requires its own gates; live review dispatch is still disabled. Native onboarding and another-account testing remain pending.

Sources: [OpenAI plugin packaging and onboarding](https://developers.openai.com/plugins/build/plugins), [ChatGPT plugin installation](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt). These are documented host routes, not evidence that all accounts support them.

**0.1.3:** bounded functional blocks and recovery; verify actual loading of the updated skill in a new conversation. Earlier runtime tests apply to 0.1.2, not automatically to this patch. / Verifica la carga real de la nueva skill; las pruebas anteriores no se extrapolan.

## First acceptance / Primera comprobación

Use one fictional project and one selected plugin. Confirm that the bundled protocol is actually readable; check the stated version, effective tools and authorization. Ask for the deliverable, not just an onboarding receipt. READY is preflight only. Check the actual result, limits and next action. If a required tool is absent, use Basic only when sufficient; otherwise HOLD.

Usa un proyecto ficticio y un solo complemento seleccionado. Comprueba lectura real del protocolo, versión, herramientas y autorización. Pide el entregable, no solo el recibo inicial. READY es preflight, no finalización. Revisa resultado, límites y siguiente acción. Si falta una herramienta crítica, Basic solo si basta; si no, HOLD.

Next / Continúa: [documentation index](docs/README.md) · [English examples](docs/en/USE-CASES.md) · [Casos en español](docs/es/CASOS-DE-USO.md).

## 0.3.0 distribution status

**Current distribution — 0.3.0 source preview (2026-12-01).** Private plugin publication confirmed; 9/9 source files match the immutable release revision `ea137e7d8862414a36880af2b461bc4313c20035`. Scheduled read-only regression `AIWS-SCHEDULE-REGRESSION-030-COMMUNITY-001` completed with 5/5 reported controls (four synthetic decisions and an actual HTTP 404), 5/5 exact source documents and zero external effects. Native skill inventory was empty. Pinned documentary recovery is validated only for this bounded use; native scheduled plugin availability, independent-account activation, technical isolation and live Advanced remain unverified. No public-directory approval or permission expansion.
