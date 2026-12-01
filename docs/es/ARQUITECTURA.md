# Arquitectura y ejecución

Los diagramas describen el contrato, no una red de agentes desplegada. El host aporta ejecución real, autenticación, permisos y persistencia.

## 1. Componentes y límites

```mermaid
flowchart TD
 U["Usuario: objetivo y alcance"] --> C["Coordinador / skill bootstrap"]
 C --> P["Protocolo y catálogo incluidos"]
 C --> M{"Modalidad mínima suficiente"}
 M --> B["Basic: Chat y herramientas permitidas"]
 M --> A["Advanced: runtime nativo verificado"]
 A --> G["Admisión y permisos efectivos"]
 B --> R["Resultado y evidencias"]
 G --> R
 R --> V["Aceptación y checkpoint"]
 V --> Q["Auditoría de continuidad: solo lectura"]
```

El complemento incluye las skills bootstrap y de auditoría de continuidad, además de referencias. Los adaptadores opcionales son código separado, no servicios instalados. Los roles lógicos comparten el modelo actual; un agente independiente exige identidad nativa de hijo y salida observadas. Un perfil, directorio o instrucción no es una frontera de acceso.

## 2. Coordinación por dependencias

```mermaid
flowchart LR
 G["Objetivo y gate"] --> A["Investigación"]
 G --> B["Requisitos"]
 A --> C["Escritor único: producir"]
 B --> C
 C --> D["Revisar y probar"]
 D --> E["Entregar y checkpoint"]
```

Las lecturas independientes pueden ser paralelas si el runtime lo permite; las escrituras dependientes conservan el orden. Un nombre de rol no prueba otro ejecutor. Un resultado terminal no equivale a aceptación hasta contrastarlo con el gate.

## 3. Fallo y recuperación

```mermaid
flowchart TD
 S["Leer checkpoint vigente"] --> T{"¿Terminal verificada?"}
 T -->|Yes| N["NO_WORK"]
 T -->|No| Q{"¿Claim o efecto incierto?"}
 Q -->|Yes| H["HOLD: reconciliar, sin redispatch"]
 Q -->|No| F{"¿Fallo conocido reversible?"}
 F -->|Yes| B{"¿Presupuesto y evidencia nueva?"}
 B -->|Yes| R["Reparación autorizada y prueba"]
 B -->|No| H
 F -->|No| E{"¿Admisión completa?"}
 E -->|Yes| W["Siguiente acción elegible"]
 E -->|No| H
 R --> K["Persistir resultado y contador"]
```

Máximo dos reparaciones por gate; segunda solo con nueva causa demostrada. Conserva contador al cambiar rol, chat o runtime. Nunca caduques claims inciertos automáticamente. Un chat silencioso no demuestra fallo de proceso.

## 4. Autoridad y almacenamiento

| Capa | Responsabilidad |
|---|---|
| Guía del proyecto | Objetivo, efectos permitidos, propietario y límites |
| Skills incluidas | Contrato común de coordinación y auditoría |
| Host | Autenticación efectiva, herramientas y restricciones aplicables |
| Almacenamiento del consumidor | ID de encargo, claim, revisión exacta, evidencia, checkpoint y rollback |

El repositorio público de distribución nunca es el registro operativo del consumidor. Consulta [estado técnico](../../READINESS.md), [protocolo](../../plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/PROTOCOL.md) y [mantenimiento](../../MAINTENANCE.md).

## Ejecución programada
[Recuperación documental y diagramas](../SCHEDULED-EXECUTION.md). La disponibilidad nativa no está acreditada; el fallback requiere autorización y fuente exacta.
