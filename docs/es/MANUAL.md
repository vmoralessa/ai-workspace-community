# Manual de usuario — AI Workspace Community

Consulta las [características y arquitectura](../../FEATURES.md) y el [estado vigente](../../READINESS.md) antes de elegir Basic o Advanced.

[Instalación](INSTALACION.md) · [Protocolo](../../plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/PROTOCOL.md) · [Catálogo](../../plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/CATALOGUE.md)

## 1. Qué es y para qué sirve

AI Workspace Community es una metodología de coordinación adaptativa empaquetada como complemento de habilidades. Recibe un objetivo y organiza el trabajo según las capacidades reales del entorno. Sirve para formación, investigación, viajes, documentación, planificación, programación y administración de sistemas. No proporciona un modelo propio ni acceso ilimitado al equipo o a servicios.

El coordinador es el interlocutor principal. Los roles pueden ser especializaciones lógicas dentro de Chat o agentes ejecutados independientemente cuando un runtime autorizado lo permita. Un nombre de rol no prueba que exista otro agente. Una skill define un procedimiento reutilizable; un plugin agrupa capacidades; una app o MCP permite utilizar herramientas según los permisos concedidos. El complemento no instala servidores ni concede permisos.

## 2. Arquitectura y flujo de trabajo

```text
Objetivo autorizado
  -> preflight (fuentes, alcance, permisos, capacidades)
  -> selección adaptativa Basic / Advanced
  -> coordinación de roles y tareas
  -> ejecución con herramientas reales disponibles
  -> verificación, aprendizaje o recuperación
  -> recibo, checkpoint y siguiente paso
```

Basic utiliza Chat y las capacidades autorizadas ya disponibles. Advanced añade runtimes, repositorios, perfiles y herramientas solo si aportan valor y han superado un gate específico. No hay un modo global que habilite todas las acciones.

Los principios son Native First (preferir capacidades nativas) y Minimum Development (configurar antes de desarrollar). El ciclo de capacidades incluye:

| Etapa | Resultado esperado |
|---|---|
| Self-Discovery | Necesidades, inventario efectivo, dependencias y aceptación |
| Self-Configuration | Roles, herramientas, entradas, salidas y responsables |
| Self-Creation | Reutilizar; crear un candidato solo ante carencia justificada |
| Self-Learning | Regla o procedimiento versionado y comprobado |
| Self-Recovery | Diagnóstico, reconciliación y reparación reversible autorizada |
| Validación | Evidencia positiva, negativa y de fallo cuando corresponda |

El aprendizaje modifica reglas o procedimientos autorizados; no reentrena modelos, no concede memoria universal ni permite modificar políticas de seguridad por sí solo.

## 3. Cómo iniciar un proyecto

1. Selecciona el complemento en un chat autorizado. Define el objetivo y el entregable, no hace falta definir cada especialista.
2. Indica restricciones esenciales: fuentes, ámbito, permisos, presupuesto y acciones prohibidas. Para proyectos existentes, identifica su guía y estado. No autorices acceso a proyectos protegidos o ajenos por omisión.
3. Revisa AIWS-BOOTSTRAP/1: proyecto, objetivo, fuentes verificadas, modo, roles, herramientas, permisos, límites y siguiente acción.
4. Si el preflight es READY, permite avanzar en las acciones ya autorizadas. Para cambios sensibles o costes, aprueba expresamente lo necesario. Si hay HOLD, resuelve solo el requisito faltante o usa una alternativa permitida.
5. Comprueba resultados y evidencia, y conserva un checkpoint breve en el ámbito del proyecto.

Ejemplo de prompt:

> Inicia este proyecto con AI Workspace. Objetivo: organizar la documentación de un equipo ficticio. Entregable: estructura, convención de nombres y plan de revisión. Usa datos sintéticos, no modifiques archivos reales y reutiliza las capacidades existentes. Valida el resultado y registra dónde continuar.

## 4. Ejemplos prácticos

**Formación:** “Organiza dos talleres de 60 minutos para 24 asistentes ficticios, dos aulas de 12 plazas y dos formadores. Comprueba aforos, cobertura y solapamientos. Después reduce el aforo de un aula a 8 y adapta el plan. No hagas reservas”. Se espera planificación, verificación y recuperación por cambio de restricciones, sin necesidad de crear agentes persistentes.

**Desarrollo:** “Analiza un proyecto de software autorizado. Propón el equipo mínimo y los criterios de aceptación; comprueba las herramientas reales, rama y revisión antes de editar. No instales servicios ni hagas merge”. Se espera un plan y, solo si está autorizado y verificado, una ruta de ejecución avanzada. No se fuerza Codex si basta Chat.

**Nueva capacidad:** “Detecta si existe una habilidad adecuada para revisar un procedimiento editorial. Si no existe y es necesario, prepara un candidato de ámbito local, con pruebas positivas y negativas y rollback”. Se espera NO_CHANGE si basta lo existente, o AIWS-CAPABILITY/1 con estado CANDIDATE/VALIDATED/HOLD y evidencia real.

**Recuperación:** “Una tarea tiene claim, pero no hay recibo terminal verificado. Audita su continuidad sin relanzarla”. Debe devolver HOLD y redispatch=false, indicando la comprobación de solo lectura necesaria. Un terminal verificado con linaje y hash correctos implica NO_WORK, no un nuevo despacho.

Los ejemplos son casos sintéticos de uso recomendado; no constituyen pruebas realizadas en una segunda cuenta.

## 5. Modo avanzado y agentes

Lee el [preflight avanzado](../../plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/ADVANCED.md) y el [manual de adaptadores opcionales](../../optional/advanced/README.md). Verifica identidad del entorno, ejecutor y versión, origen y revisión exactos, perfil dedicado, permisos, herramientas, límites y rollback. Mantén los datos y checkpoints operativos en un espacio privado propio; no en el repositorio de distribución.

El perfil opcional de auditor debe registrarse y probarse en el runtime destino antes de declarar que se ejecuta independientemente. No presupongas aislamiento por perfil o directorio de trabajo. Los adaptadores Git tienen pruebas sintéticas en Linux y Windows; el Scheduler superó una recuperación programada puntual de un recibo ficticio en Windows. La ejecución real del adaptador de revisión Community sigue deshabilitada. Consulta el [estado técnico actual](../../READINESS.md). No elimines sus bloqueos para ejecutar una prueba. No hay instalación automática de herramientas ni garantía 24/7.

## 6. Recibos y estados

- AIWS-BOOTSTRAP/1: READY (solo preflight), HOLD (falta requisito) o EXCLUDED (fuera de alcance).
- AIWS-CAPABILITY/1: necesidad, versión, recursos, permisos, pruebas y rollback; CANDIDATE, VALIDATED o HOLD. NO_CHANGE si no es necesario crear.
- AIWS-CONTINUITY/1: HOLD, NO_WORK o ELIGIBLE como recomendación; redispatch=false. ELIGIBLE no equivale a autorización de despacho.

Conserva la identidad del encargo, evidencia exacta y siguiente acción. No publiques recibos reales en repositorios públicos.

## 7. Seguridad, límites y problemas frecuentes

| Situación | Acción |
|---|---|
| El complemento no aparece | Comprueba cuenta, plan, interfaz, permisos y ruta de instalación. No existe aún ficha pública. |
| No se leen las referencias incluidas | HOLD_DOCUMENTATION; revisa el paquete instalado. |
| Falta Codex, Work o una app | Usa Basic si cubre la necesidad; de lo contrario HOLD para esa acción. |
| Se necesitan agentes independientes | Verifica un runtime real y sus permisos; si no está disponible, no simules agentes. |
| Un trabajo quedó interrumpido | Consulta recibos; no repitas una tarea terminal ni redispares un claim incierto. |
| Error de configuración avanzada | No debilites controles de host, origen, versión o perfil; corrige la causa y revalida. |
| Cambio de chat | Recupera guía y checkpoint autorizado; no presupongas rotación automática. |

No incluyas secretos, nombres reales innecesarios, rutas privadas, credenciales ni datos de clientes en ejemplos públicos. Las instrucciones no sustituyen controles técnicos de acceso. Para comunicar un error, aporta versión, superficie, caso sintético reproducible y resultado observado, sin datos privados. Para vulnerabilidades, consulta [SECURITY.md](../../SECURITY.md): el canal privado verificado aún está pendiente.

## 8. Estado y validación

La versión preliminar vigente es 0.1.3; su publicación privada y relectura de nueve archivos están verificadas, pero la carga y el comportamiento en un nuevo chat siguen pendientes. Las comprobaciones estáticas y 14 pruebas sintéticas locales de la versión histórica 0.1.2 están registradas en [VALIDATION.md](../../VALIDATION.md); la instalación en otra cuenta, la ejecución avanzada real y la publicación oficial permanecen pendientes. No confundas estas pruebas con una auditoría de seguridad independiente.

Fuentes de la arquitectura: [skill de entrada](../../plugins/ai-workspace-community/skills/aiws-project-bootstrap/SKILL.md), [skill de continuidad](../../plugins/ai-workspace-community/skills/aiws-continuity-audit/SKILL.md). Documentación del host: [OpenAI — Complementos](https://help.openai.com/es-es/articles/20001256-plugins-in-chatgpt).

## 0.1.3 — Bloques funcionales y recuperación de interrupciones

Define un gate funcional y límites finitos. Continúa los pasos elegibles en el turno actual cuando sea posible; un mensaje de progreso no es una pausa artificial. Ante un fallo, diagnostica con evidencia nueva y realiza como máximo dos reparaciones reversibles autorizadas por gate (la segunda solo con una causa nueva demostrada); conserva el contador al relevar. Efecto incierto: HOLD; terminal verificada: NO_WORK. Tras un corte recupera el checkpoint autorizado vigente y reanuda la primera dependencia elegible pendiente. En Basic basta un recibo compacto en Chat si no hay almacenamiento autorizado. Fuente y publicación privada verificadas; falta comprobar carga y comportamiento en una nueva conversación. Las pruebas 0.1.2 son históricas.

**Validación adicional:** recuperación dirigida 0.1.3: 9 comprobaciones PASS en fixture acotado (procesos/archivos y reglas), sin agentes IA independientes. Sigue pendiente la activación aislada en un nuevo chat. Consulta [estado](../../READINESS.md), [validación](../../VALIDATION.md) y [mantenimiento común](../../MAINTENANCE.md).

## 9. Cómo dirigir un proyecto completo

Define el objetivo en una frase y añade entregable, fuentes autorizadas, efectos permitidos, prohibiciones y criterios de aceptación. Por ejemplo, para un informe: fuentes identificables, conclusiones justificadas y revisión de discrepancias. El coordinador debe seleccionar el equipo mínimo y decidir Basic o Advanced por acción. Una respuesta de planificación no equivale a una ejecución real.

Durante el trabajo, agrupa pasos compatibles en un bloque: objetivo, gate, responsable, revisión si aplica, dependencias, límites y siguiente acción. Comprueba resultados reales y evita repetir pruebas válidas. Si un cambio requiere permisos nuevos, separa ese paso; no paralices las tareas independientes ya permitidas.

## 10. Cómo continuar tras una interrupción

Conserva un checkpoint en tu espacio autorizado. Incluye ID, objetivo/gate, revisión y propietario cuando proceda, permisos, último resultado, efectos, claims/terminales, reparaciones consumidas, estado y siguiente acción. Ejemplo didáctico: bloque DOC-001, A terminal verificada, B claim incierto, 1 reparación consumida, siguiente acción leer recibo B; estado HOLD para B. No copies este ejemplo como evidencia real.

En un nuevo chat selecciona el complemento y aporta el checkpoint autorizado. Pide reconciliarlo con el destino actual antes de continuar. NO_WORK evita repetir A; B permanece HOLD mientras sea incierta. No se garantiza rotación automática de chats.

## 11. Aprende practicando

[Casos de uso y prompts](CASOS-DE-USO.md) · [Diagramas](ARQUITECTURA.md) · [Configuración Advanced](AVANZADO.md) · [FAQ](FAQ.md) · [Índice completo](../README.md).

## Estado de la distribución 0.3.0

**Distribución vigente — 0.3.0 preliminar (01/12/2026).** Publicación privada confirmada; 9/9 archivos fuente coinciden con la revisión inmutable `ea137e7d8862414a36880af2b461bc4313c20035`. Regresión programada de solo lectura `AIWS-SCHEDULE-REGRESSION-030-COMMUNITY-001`: 5/5 controles reportados (cuatro decisiones sintéticas y HTTP 404 real), 5/5 documentos exactos y cero efectos externos. Inventario nativo vacío. Recuperación documental validada únicamente en este alcance; carga programada nativa, activación en otra cuenta, aislamiento técnico y Advanced real sin acreditar. No supone aprobación del directorio público ni ampliación de permisos.
