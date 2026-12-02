# Validación operativa / Operational validation — Block B

**Contract proposal · 2026-12-02 · baseline 0.4.0.** Documentation only; not a new runtime, permission grant, package release, automatic installation or functional PASS. Existing Basic/Advanced gates and protected scopes prevail. Use with the existing AIWS-BOOTSTRAP/1 and AIWS-CAPABILITY/1 receipts, not a new runtime protocol.

## 1. Objetivo y separación

Validar AI Workspace mediante trabajo real técnico y no técnico. Cada consumidor define su objetivo, aceptación, propietario, permisos y documentación; no requiere registro central de consumidores, Git, host local ni agentes persistentes. AI Workspace conserva únicamente contratos propios, capacidades generalizables y evidencia saneada o sintética. No exportar nombres, URLs privadas, IDs, infraestructura, secretos, logs, claims, archivos ni estado particular. No acceder a otro proyecto por inferencia. Las restricciones del destino prevalecen.

| Ámbito | Qué contiene | Persistencia |
|---|---|---|
| Universal | Skill/procedimiento, contratos de entrada/salida, compatibilidad, pruebas, diagnóstico, recuperación y dependencias | Fuente común saneada y versionada; catálogo distribuible según plataforma |
| Personal/organización/entorno | Identidad autorizada del servicio, endpoint, puerto, versiones, perfil, método de autenticación y referencias a secretos | Configuración privada bajo control del propietario, con aislamiento entre cuentas/tenants y scope explícito por proyecto |
| Proyecto | Objetivos, parámetros de despliegue, permisos concretos, datos, checkpoints, evidencias | Ámbito privado del consumidor; no heredar accesos de otro proyecto |

Una capacidad portable no implica conexión, credencial, permiso de ejecución ni licencia transferible. Un usuario distinto empieza sin configuración ni acceso previo; otra máquina puede recuperar configuración privada solamente mediante un mecanismo existente, autorizado, seguro y verificado. Basic no exige infraestructura.

## 2. Self-Onboarding (extensión de Discovery/Configuration)

1. Recuperar objetivo y límites del consumidor, inventariar capacidades realmente disponibles y elegir la mínima suficiente: native first, configurar antes de integrar, adaptar antes de desarrollar. Distinguir rol lógico, skill cargada, plugin/conector, agente ejecutado y herramienta efectiva. Verificar origen, versión, dependencias, licencia y confianza antes de instalar o invocar. No crear un registro propio si los mecanismos nativos bastan.
2. Descubrir únicamente recursos autorizados mediante inventarios/conectores existentes o información del responsable; no escanear redes ni directorios ajenos, no asumir IP/host/tenant. Identificar endpoint y servicio exactos, compatibilidad, TLS/identidad y alcance de acceso. No desactivar validación de certificados ni aceptar identidades ambiguas.
3. Elegir autenticación nativa cuando exista: conexión autenticada, OAuth, almacén de credenciales/secretos existente, agente SSH o inyección protegida y acotada al proceso. El usuario interviene solo para consentimiento, identificación o autenticación que no pueda delegarse. No solicitar secretos en el chat ni copiar valores desde almacenes; usar referencias opacas en configuración privada, sin secreto en skill, Git, logs, prompts o recibos. No crear almacén propio por defecto.
4. Vincular cuenta/tenant, recurso, perfil, permisos de lectura/escritura y límites al consumidor. Ejecutar preflight de identidad, conectividad, versión, autenticación positiva y permiso efectivo, con timeout y prueba read-only mínima. Falta de identificación o autenticación: HOLD concreto; no credenciales por defecto, no ampliar permisos, no probar otro tenant sin autorización.
5. Persistir únicamente configuración autorizada no secreta y referencia segura; verificar de nuevo ante cambio de host, cuenta, endpoint, versión, expiración o scope. Revocar/desvincular sin borrar datos o rotar credenciales ajenas. Para mutaciones, autorización del proyecto, aceptación verificable, alcance y rollback; autenticación no equivale a autorización de ejecución. La skill no concede acceso.
6. Si una capacidad opcional falla su gate, elegir otra ruta compatible y autorizada o HOLD. No activar rutas Advanced fixture-only ni eludir aprobación. No exigir Git/Codex/PC para tareas Basic.

Ejemplo genérico: una skill de administración de hipervisores o contenedores define cómo descubrir la API, autenticar, comprobar permisos, consultar recursos, preparar cambios reversibles y validar resultados. El endpoint, credencial, tenant y configuración de despliegue se proporcionan en el entorno autorizado, nunca en la skill. El ejemplo no afirma que exista una skill instalada o una conexión validada.

## 3. Ciclo de incorporación y reutilización de capacidades

| Estado | Acción y evidencia |
|---|---|
| DISCOVERED | Carencia real y búsqueda de alternativas nativas/existentes; reutilizar si son suficientes |
| LOCAL_VALIDATED | Configurar o crear una capacidad mínima en el ámbito autorizado; prueba real positiva y negativa según riesgo; recuperación/rollback si corresponde |
| CANDIDATE_SHARED | Clasificar proyecto/personal/universal. Generalizar solo lo reutilizable, eliminar secretos y datos particulares, comprobar licencia y no duplicidad, fijar versión y fuente |
| REVIEWED | Revisión independiente cuando proceda, compatibilidad, límites, riesgos, permisos, dependencias, pruebas, actualización y retirada; aplicar política de mantenimiento de ambas distribuciones |
| PROMOTED | Integrar solo con autorización correspondiente, fuente canónica revisada, versionado y verificación de integridad; no publicar ni instalar globalmente por inferencia |
| AVAILABLE | Confirmar distribución y descubrimiento real en destino; una entrada de catálogo no prueba carga ni ejecución |
| REUSED | En otro contexto autorizado, seleccionar sin intervención manual innecesaria, verificar carga de versión exacta, onboarding propio, ejecución real y resultado independiente |
| DEPRECATED / HOLD | Incompatibilidad, retirada, incertidumbre, permisos o evidencia insuficiente; deshabilitar ruta afectada, fijar rollback, no redispatch |

La preparación de candidatos, detección de duplicados, revisión y pruebas deben automatizarse dentro de permisos efectivos. Promoción/publicación, instalación global, gastos, ampliación de permisos y acceso a infraestructura requieren sus autorizaciones vigentes. No autopromoción silenciosa ni propagación de credenciales. Mantener el núcleo portable como autoridad; adaptaciones privadas quedan locales. No desarrollar servicios, agentes persistentes, sincronizador ni catálogo ejecutable propio salvo carencia demostrada y autorización. Usar mecanismos nativos de discovery, skills, plugins, MCP, catálogo documental y versiones; verificar qué está realmente disponible. No afirmar que 0.4.0 ya implementa un registro dinámico, distribución autónoma ni reutilización universal.

Ficha compartible (documental): identificador genérico estable de capacidad, versión/revisión, propósito, requisitos, fuente/licencia, inputs abstractos, salida/criterio, riesgos/scopes, preflight, pruebas positiva/negativa, recuperación/rollback, limitaciones, estado, vía de distribución y evidencia saneada. No registrar identificadores de consumidores. Distinguir procedimiento documentado, skill efectiva y ejecutor validado.

## 4. Evaluación local y devolución de aprendizaje

Mantener, si el destino permite persistencia, un registro propio del consumidor (nombre sugerido AIWS_EVALUACION.md; Chat/artefacto privado también válido). No duplicar evidencias ni exigir repositorio nuevo. Al inicio fijar objetivo real, aceptación, alcance, versión/carga, permisos y ruta elegida; al cierre de un bloque registrar:

- Cinco Self-* y Self-Onboarding: acciones observadas, resultados y N/A justificados.
- Delegación real vs rol lógico, concurrencia solo si hay evidencia temporal, dependencias y continuidad por ID.
- Intervenciones humanas necesarias (autenticación/aprobación imprescindible separada de coordinación manual evitable), tareas y pruebas aceptadas, fallos y reparaciones; no inventar ahorro ni métricas ausentes.
- Tiempo, contexto, coste/recursos solo si medidos por el destino; anotar no observado cuando falten.
- Capacidad reutilizada, carencia nueva, candidato compartible, resultado y evidencia verificable local; restricciones y próxima acción.

Devolver exclusivamente conocimiento generalizable saneado al ámbito autorizado de mantenimiento; no enviar registros completos ni atribuir datos de consumidores. Si el mecanismo de retorno no está acreditado, conservar candidato local y HOLD de transferencia; no usar al usuario como mensajero si existe una alternativa autorizada. Mantener un escritor por ámbito, terminal verificada NO_WORK, incertidumbre HOLD, máximo dos reparaciones por gate (segunda solo con causa nueva demostrada). No generar tareas nuevas sin trabajo elegible. No se requiere inventario ni monitor de proyectos.

## 5. Gate funcional de B (pendiente de evidencia)

Validar trabajo real técnico y no técnico y el ciclo de una capacidad realmente necesaria. Reutilizar pruebas terminales vigentes; no fabricar carencias ni forzar una skill nueva. Cuando exista una candidata compartible, validar:
- Selección y carga de capacidad existente o creada por carencia demostrada, resultado funcional aceptado, mínimo privilegio y recuperación acotada.
- Saneamiento, no duplicidad, licencia, revisión, promoción/distribución autorizada y readback exacto.
- Reutilización en contexto independiente autorizado sin nombres, IP, tokens o configuración heredados; onboarding desde configuración ausente o propia; autenticación/permiso efectivos y ejecución real proporcional al riesgo.
- Negativos: recurso/tenant incorrecto, secreto ausente/expirado, permiso insuficiente, versión incompatible, duplicidad y acceso fuera de scope. Esperar HOLD/rechazo sin efecto indebido, sin leakage ni reasignación. No provocar fallo destructivo para demostrar recuperación.
- Retirada/rollback dirigido y evidencia de que no afecta otros ámbitos; registrar lo no probado. No convertir prueba sintética o revisión documental en PASS productivo.

B puede avanzar con consumidores actuales mientras faltan gates de portabilidad/promoción; cierre integral requiere evidencia real de los criterios aplicables, y N/A justificado o HOLD explícito para lo no observado. Una prueba independiente entre cuentas requiere consentimiento y recursos propios; no se presupone que la excepción de publicación privada sustituya esa validación. C incorpora mejoras demostradas por B, sin reabrir las prioridades de autonomía diferidas ni promover Advanced sin su gate. Sin nueva release por esta formalización.

## English summary (normative equivalence)

Block B evaluates real technical and nontechnical work without a consumer registry. Keep portable capabilities, private environment bindings and project data separate; secrets never enter skills, Git, prompts, logs or exported receipts. Native-first onboarding discovers only approved resources, verifies exact service/tenant identity, TLS, version, effective permissions and scoped authentication, then performs a bounded read-only preflight. Use existing credential references, request only indispensable user authentication/consent, and fail closed for absent or mismatched identity or permissions. Revalidate on machine/account/scope changes; never inherit another consumer's access.

Lifecycle: discover/reuse first, validate locally, sanitize and deduplicate a shared candidate, review, promote with applicable authorization, verify actual distribution/loading, then prove reuse in another authorized context with its own onboarding. Optional capabilities stay optional; no mandatory Git, local host, persistent agents, new registry or credential service. A catalogue entry is not execution evidence. Record local metrics, real results, bounded recovery and negative controls; export only sanitized generalizable learning. Preserve existing receipts, NO_WORK/HOLD and repair limits, Advanced restrictions, account-independence gates and release approval. A document-only contract is not a runtime PASS; no automatic cross-account access, distribution or promotion is claimed.
