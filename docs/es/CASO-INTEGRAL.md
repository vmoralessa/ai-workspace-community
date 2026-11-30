# Caso integral: plataforma de gestión de actividades formativas

Recorrido ilustrativo de Community 0.1.3, no un recibo de pruebas ejecutadas. Todas las cifras, incidencias y registros siguientes son ficticios. Usa Basic para diseño y planificación; Advanced solo si se verifican ejecutor, permisos y gates del destino. Este ejemplo no autoriza despliegue, mensajes externos, servicios de pago ni instalaciones globales.

## 1. Objetivo y prompt inicial

> Coordina el diseño y prototipo de una plataforma formativa para 120 alumnos ficticios, seis formadores y cuatro aulas. Gestiona inscripciones, aforos, listas de espera, horarios e informes. Entrega requisitos, arquitectura, plan de prototipo, pruebas de aceptación, revisión de seguridad y guía de mantenimiento. Reutiliza capacidades existentes; crea y prueba una skill local solo si demuestras una carencia. Usa exclusivamente datos sintéticos. Permite ediciones reversibles únicamente en una rama de pruebas expresamente aprobada si supera el preflight Advanced. No despliegues, hagas merge, envíes mensajes, contrates servicios ni accedas a otros proyectos. Continúa pasos elegibles, conserva checkpoints y distingue ejecución real de propuestas.

Gate de aceptación de ejemplo: los 120 alumnos constan inscritos o en espera; ninguna aula supera su aforo; no hay solapamientos de aula ni formador; permisos y entradas inválidas tienen pruebas negativas; todos los entregables cuentan con evidencias trazables. Para implementación, exige revisión exacta, diff revisado, resultados reales de pruebas y rollback. Si solo se entrega diseño, indícalo expresamente.

## 2. Self-Discovery

Inspecciona el inventario real pertinente: planificación, herramientas documentales, skills, búsqueda/conectores autorizados y soporte de ejecución nativa. Comprueba métodos existentes de horarios y validación antes de proponer recursos nuevos. Registra fuentes, permisos, dependencias y costes. No presupongas disponibilidad de Codex, navegador o Git. Devuelve AIWS-BOOTSTRAP/1 con modalidad y preflight real; READY no es aprobación de ejecución.

## 3. Self-Configuration

| Rol | Entregable |
|---|---|
| Investigación y requisitos | Matriz de requisitos y fuentes |
| Arquitectura | Modelo de datos, interfaces y decisiones |
| Operaciones formativas | Reglas de aforo, horarios y espera |
| Implementación | Prototipo acotado o diseño identificado |
| QA / Seguridad | Aceptación y controles negativos |
| Documentación y recuperación | Evidencias, checkpoints y guía de mantenimiento |

Son responsabilidades, no seis agentes instalados. Asigna roles lógicos en Basic; delega independientemente solo con registro nativo y permisos verificados. Investigación y análisis operativo pueden avanzar en paralelo si el entorno lo permite; implementación espera requisitos y arquitectura aprobados. Mantén un escritor lógico y separa revisión de mutación cuando aporte valor.

## 4. Self-Creation: una skill candidata justificada

Supongamos que discovery no encuentra un validador adecuado que combine aforo, solapamiento de formadores y contabilización de lista de espera. En vez de crear un servicio, propone una skill local training-schedule-audit. Si una existente cubre la necesidad, devuelve NO_CHANGE y continúa.

```text
name: training-schedule-audit
version: 0.1.0-candidate
inputs: synthetic rooms, sessions, instructors, registrations
scope: authorized project only; read-only validation
output: violations, coverage, evidence, PASS/FAIL/HOLD
rollback: retain previous version or remove candidate
```

| Entrada de prueba | Resultado esperado |
|---|---|
| Aforo 30, 28 inscritos, sin solapamiento | PASS |
| Aforo 30, 31 inscritos | FAIL |
| Mismo formador en dos sesiones simultáneas | FAIL |
| Aforo ausente o estado de inscripción desconocido | HOLD |

Es un contrato candidato, no una skill instalada. Si existen herramientas nativas de creación y almacenamiento autorizado, crea el SKILL.md mínimo, registra mediante mecanismos compatibles, ejecuta las pruebas y conserva resultados observados en AIWS-CAPABILITY/1. Si no, conserva borrador o HOLD. No promociones sin evidencia y autorización apropiada.

## 5. Ejecución y aceptación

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

Bloque A: requisitos y diseño. Bloque B: prototipo y pruebas, si se autoriza. Bloque C: QA, seguridad y documentación. Cada bloque registra gate, propietario, dependencias, límites, efectos permitidos y siguiente acción. Usa herramientas reales solo cuando estén disponibles. Un recibo terminal de ejecutor requiere revisión de aceptación. En Basic entrega diseño y especificación de pruebas; no afirmes disponer de prototipo funcionando.

## 6. Self-Recovery: fallo e interrupción

Incidencia ilustrativa: el aforo de un aula baja de 30 a 20 tras el horario inicial. El gate detecta exceso de inscripciones. Diagnostica con el dato cambiado, conserva el horario original, propone reasignación reversible o ajuste de lista de espera y repite las comprobaciones afectadas. Máximo dos reparaciones por gate; la segunda exige causa nueva demostrada. Si no hay asignación viable, devuelve FAIL/HOLD con la restricción concreta en lugar de debilitar el aforo.

Si se interrumpe el chat, reconcilia el checkpoint autorizado vigente. Una terminal verificada del bloque A es NO_WORK. Un claim incierto del bloque B permanece HOLD con redispatch=false. El bloque C solo puede avanzar en trabajo independiente elegible; nunca crees un segundo escritor ni supongas que el silencio significa fallo.

## 7. Self-Learning: de la incidencia a una mejora reutilizable

Regla candidata: cuando cambie el aforo de un aula, invalida la aceptación del horario afectado y recalcula inscripciones, lista de espera y solapamientos antes de aceptar el nuevo horario. Conserva la versión 0.1.0 y propone 0.1.1-candidate con historial y rollback. Valida entradas sin cambios, aforo reducido y aforo ausente como casos positivo, negativo y de entrada incompleta. Solo pruebas reales satisfactorias justifican VALIDATED para el runtime probado. La promoción autorizada permite reutilizar la regla en proyectos futuros elegibles; si no, conserva el candidato local. No implica reentrenar modelos, memoria global ni modificar automáticamente políticas de seguridad.

## 8. Cierre y relevo

```text
block: TRAINING-EXAMPLE-001
goal: validated training platform deliverables
mode: Basic or independently verified Advanced
state: illustrative — no execution receipt
terminal jobs: none claimed
claims: none claimed
repairs consumed: not executed
next action: verify actual scope, capabilities and acceptance gate
```

En una ejecución real, sustituye esta plantilla didáctica por evidencias verificadas e IDs reales. Registra entregables completados y pendientes, resultados, permisos efectivos, limitaciones, versiones candidatas y siguiente acción exacta en el espacio autorizado del consumidor. No publiques recibos privados en el repositorio de distribución.

[Manual](MANUAL.md) · [Otros casos](CASOS-DE-USO.md) · [Guía Advanced](AVANZADO.md) · [Estado técnico real](../../READINESS.md)
