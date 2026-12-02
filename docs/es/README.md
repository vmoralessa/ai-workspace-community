# AI Workspace Community

## Validación operativa
[Protocolo del bloque B](../../VALIDACION_OPERATIVA.md): incorporación adaptativa, autenticación privada, evaluación local, promoción gobernada de capacidades y reutilización sin heredar permisos. No acredita ejecución Advanced ni cambia 0.4.0.

## Downloadable 0.4.0 package — maintenance A (2026-12-02) / Paquete descargable
[ZIP 0.4.0](../../downloads/ai-workspace-community-0.4.0.zip) · [SHA-256](../../downloads/ai-workspace-community-0.4.0.zip.sha256). Pinned source `55a3090aca1d9839135a3f19379b247a98781d72`, 9/9 exact Git source blobs, SHA-256 `d98a927c6cd7f7251cd504f5b4b333b7ae74d7f0e274982f750dff079f27e605`, 64773 bytes. All entry CRCs and content verified before publication; returned Git blob matches computed identity. The older 0.3.2 ZIP remains historical. PR #12 merged; same-account Basic evidence and independent-account exception unchanged; Advanced live and scheduled/event/permanent gates remain HOLD/deferred. Public source download is not public-directory approval or a fresh import test. No new private release. / No confundir descarga con instalación o aprobación del directorio.

> This closure note supersedes earlier statements about the absent 0.4.0 ZIP and pending merge; all other restrictions remain.

## Versión vigente — 0.4.0 (02/12/2026)
Fuente pública integrada y complemento privado estable publicado. Carga candidata nativa y Basic sintético 3/3 en la cuenta actual; ensayo en otra cuenta no realizado por excepción autorizada. Advanced real y directorio público siguen pendientes. El [ZIP descargable vigente es 0.4.0](../../downloads/ai-workspace-community-0.4.0.zip); 0.3.2 queda como histórico. [Estado técnico](../../READINESS.md) · [Inicio rápido](../../START-HERE.md).

> **Version/status note (2026-12-02) / Nota de vigencia:** earlier version, publication and readiness statements below are historical records of their date; [READINESS](../../READINESS.md) is authoritative. Existing security rules and test criteria remain applicable unless explicitly superseded. No historical next step is authorization.

![AI Workspace Community](../../docs/publication/assets/icon.png)

**Coordinación inteligente de proyectos, autonomía adaptativa y mejora continua.**

[English](../../README.md) · **Español**

AI Workspace Community es una metodología de coordinación de código abierto que permite organizar proyectos técnicos y no técnicos desde un único punto de entrada. Distribuida como complemento de skills portables para entornos compatibles con ChatGPT y Codex, ayuda al coordinador a convertir un objetivo en un flujo de trabajo estructurado y basado en evidencias.

A partir de un objetivo, el coordinador analiza las necesidades del proyecto, identifica las capacidades disponibles, configura el equipo de trabajo, selecciona las herramientas adecuadas y supervisa la ejecución y validación de los resultados. El objetivo es reducir la intervención manual en la coordinación, aprovechar las capacidades nativas del entorno y favorecer la evolución continua del espacio de trabajo, manteniendo el control sobre los permisos, la seguridad y la calidad de los resultados.

**Versión 0.3.0 · Apache-2.0 · Código fuente preliminar**

[ZIP histórico 0.3.2](../../downloads/ai-workspace-community-0.3.2.zip) · [SHA-256](../../downloads/ai-workspace-community-0.3.2.zip.sha256) · [Inicio rápido](../../START-HERE.md) · [Estado técnico](../../READINESS.md)

## Cinco capacidades complementarias

| Capacidad | Finalidad |
|---|---|
| Self-Discovery | Descubrir herramientas, conocimientos y capacidades pertinentes; evaluar disponibilidad real y necesidades del proyecto. |
| Self-Configuration | Configurar especialistas y recursos, asignando responsabilidades, herramientas y dependencias dentro del alcance autorizado. |
| Self-Creation | Reutilizar capacidades existentes; crear una skill o rol mínimo reutilizable cuando exista una carencia justificada. |
| Self-Learning | Incorporar mejoras derivadas de evidencias mediante procedimientos versionados, probados y con promoción y rollback gobernados. |
| Self-Recovery | Diagnosticar fallos, conservar checkpoints y recuperar trabajos elegibles sin duplicar despachos. |

## Dos modalidades, una metodología

| Basic | Advanced |
|---|---|
| Planificación, investigación, redacción, análisis y coordinación con herramientas autorizadas. No exige repositorio propio, PC local, servidor nuevo ni API de pago. | Ejecutores nativos, agentes independientes, recibos Git persistentes y planificación acotada opcionales, cuando estén justificados y validados en el destino. |
| Roles lógicos en Chat cuando sean suficientes. | La ejecución independiente real exige identidades nativas, permisos y salidas verificadas. |

## Ejemplo integral: plataforma de gestión de actividades formativas

Una organización formativa necesita una plataforma para gestionar inscripciones, aulas, formadores, aforos, listas de espera e informes. El usuario aporta datos ficticios, presupuesto, criterios de aceptación y un entorno de pruebas autorizado. El contrato de coordinación de Community abarca desde los requisitos y el diseño hasta la implementación, las pruebas, el aprendizaje y el mantenimiento.

```mermaid
flowchart TD
 A["Objetivo del proyecto"] --> B["Self-Discovery"]
 B --> C["Self-Configuration"]
 C --> D{"¿Capacidades suficientes?"}
 D -->|Sí| F["Coordinar especialistas"]
 D -->|No| E["Self-Creation"]
 E --> F
 F --> G["Investigación"]
 F --> H["Arquitectura"]
 F --> I["Planificación"]
 G --> J["Implementación autorizada"]
 H --> J
 I --> J
 J --> K["QA y seguridad"]
 K --> V{"Gate de aceptación"}
 V -->|PASS| M["Entrega y checkpoint"]
 V -->|Fallo conocido| N["Self-Recovery"]
 N -->|Reparación autorizada dentro del límite| K
 N -->|Límite agotado| X["HOLD"]
 V -->|Efecto incierto| X
 K --> O["Self-Learning"]
 O --> P["Skill candidata versionada"]
 P --> Q{"¿Pruebas y promoción autorizada?"}
 Q -->|Sí| R["Reutilización futura"]
 Q -->|No| S["Conservar candidato o rollback"]
```

El coordinador puede reutilizar herramientas existentes, detectar una carencia en la validación de horarios, preparar una skill candidata, coordinar tareas elegibles de especialistas, comprobar el resultado, recuperarse de un fallo conocido y derivar una mejora reutilizable. Si no puede verificar la ejecución o un claim, conserva la evidencia y devuelve HOLD en lugar de simular la finalización.

**[Ver el caso completo: prompt, roles, ciclo de vida de la skill, recuperación y aceptación](CASO-INTEGRAL.md)**

Este escenario es ilustrativo: no constituye una prueba integral ejecutada ni acredita disponibilidad de todos los runtimes.

## Primeros pasos

1. Descarga el ZIP preliminar y comprueba su checksum.
2. Utiliza una vía compatible descrita en la guía de instalación; adjuntar un ZIP no equivale a instalarlo.
3. Selecciona expresamente el complemento en un proyecto de prueba autorizado y sigue el caso integral con datos ficticios y sin efectos externos.

## Documentación

| Tema | Guía |
|---|---|
| Instalación | [Instalación](INSTALACION.md) |
| Manual de usuario | [Manual](MANUAL.md) |
| Ejemplos prácticos | [Casos de uso](CASOS-DE-USO.md) |
| Arquitectura y diagramas | [Arquitectura](ARQUITECTURA.md) |
| Configuración avanzada | [Advanced](AVANZADO.md) |
| Resolución de problemas | [FAQ](FAQ.md) |

[Índice completo](../../docs/README.md) · [Colaboración](../../CONTRIBUTING.md) · [Características](../../FEATURES.md)

## Estado técnico y límites

**Distribución vigente — 0.3.0 preliminar (01/12/2026).** Publicación privada confirmada; 9/9 archivos fuente coinciden con la revisión inmutable `ea137e7d8862414a36880af2b461bc4313c20035`. Regresión programada de solo lectura `AIWS-SCHEDULE-REGRESSION-030-COMMUNITY-001`: 5/5 controles reportados (cuatro decisiones sintéticas y HTTP 404 real), 5/5 documentos exactos y cero efectos externos. Inventario nativo vacío. Recuperación documental validada únicamente en este alcance; carga programada nativa, activación en otra cuenta, aislamiento técnico y Advanced real sin acreditar. No supone aprobación del directorio público ni ampliación de permisos.

Community no es un modelo de IA nuevo, un motor de ejecución alojado ni una frontera de seguridad. No concede permisos ni exige infraestructura del mantenedor. Los datos, claims y recibos permanecen en el espacio autorizado del consumidor. El aprendizaje no reentrena modelos ni autoriza cambios automáticos de políticas de seguridad. No garantiza ejecución permanente en segundo plano.

[Estado](../../READINESS.md) · [Evidencias](../../VALIDATION.md) · [Roadmap](../../ROADMAP.md) · [Historial](../../CHANGELOG.md) · [Mantenimiento común](../../MAINTENANCE.md) · [Publicación](../../PUBLICATION.md) · [Seguridad](../../SECURITY.md) · [Soporte](../../SUPPORT.md) · [Licencia](../../LICENSE)

Sin backend, telemetría ni flujo de compra operado por el proyecto. El uso y la elegibilidad del host dependen del proveedor elegido. No es un producto oficial de OpenAI.

## Ejecución programada
[Recuperación documental y diagramas](../SCHEDULED-EXECUTION.md). La disponibilidad nativa no está acreditada; el fallback requiere autorización y fuente exacta.

## Estado de la distribución 0.3.0

**Distribución vigente — 0.3.0 preliminar (01/12/2026).** Publicación privada confirmada; 9/9 archivos fuente coinciden con la revisión inmutable `ea137e7d8862414a36880af2b461bc4313c20035`. Regresión programada de solo lectura `AIWS-SCHEDULE-REGRESSION-030-COMMUNITY-001`: 5/5 controles reportados (cuatro decisiones sintéticas y HTTP 404 real), 5/5 documentos exactos y cero efectos externos. Inventario nativo vacío. Recuperación documental validada únicamente en este alcance; carga programada nativa, activación en otra cuenta, aislamiento técnico y Advanced real sin acreditar. No supone aprobación del directorio público ni ampliación de permisos.
