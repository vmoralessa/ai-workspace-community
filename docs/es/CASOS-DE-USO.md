# Casos de uso y biblioteca de prompts

Escenarios ficticios para practicar, no pruebas realizadas. Selecciona expresamente el complemento en un proyecto autorizado. Sustituye datos ficticios solo cuando hayas delimitado permisos y fuentes.

**Caso recomendado:** [plataforma formativa de principio a fin](CASO-INTEGRAL.md), con las cinco capacidades, creación y evolución de skills, coordinación, fallos y continuidad.

## 1. Formación y eventos

**Prompt**

> Organiza un taller ficticio para 24 personas con dos aulas de 12 plazas. Entrega horario, personal y comprobación de aforos. Reduce después un aula a 8. No reserves.

**Flujo y herramientas:** Basic; planificación y calidad. Comprueba aforo y solapamientos; reorganiza grupos o declara inviabilidad.

**Criterio de aceptación:** Todos cubiertos; sin exceso de aforo ni formadores simultáneos.

## 2. Planificación de viajes

**Prompt**

> Compara tres destinos para una familia ficticia, presupuesto de 900 EUR y tres noches. Separa precios verificados de estimaciones. No reserves ni pagues.

**Flujo y herramientas:** Basic con búsqueda autorizada si existe; investigación, itinerario y presupuesto. Comprueba fechas, disponibilidad y coste total.

**Criterio de aceptación:** Totales comparables, fechas de fuentes, exclusiones e incertidumbre; ninguna transacción.

## 3. Investigación y aprendizaje

**Prompt**

> Prepara un informe sobre un tema con fuentes aprobadas. Contrasta discrepancias y marca afirmaciones sin respaldo. Entrega un esquema de estudio.

**Flujo y herramientas:** Basic; investigador, editor y revisor lógico. Recupera fuentes antes de sintetizar y revisa citas.

**Criterio de aceptación:** Afirmaciones trazables; discrepancias conservadas; sin citas inventadas.

## 4. Gestión documental

**Prompt**

> Diseña carpetas y nombres para 20 documentos ficticios. Detecta duplicados y prepara una vista previa de migración. No muevas archivos reales.

**Flujo y herramientas:** Basic; taxonomía y calidad editorial. Usa conector autorizado solo si hace falta; prepara cambios antes de ejecutarlos.

**Criterio de aceptación:** Todos clasificados, duplicados identificados, mapeo reversible; cero mutaciones reales.

## 5. Desarrollo y vibe coding

**Prompt**

> Analiza un repositorio de pruebas autorizado. Planifica una pequeña función, pruebas y rollback. Lee primero la revisión exacta. No hagas merge ni despliegue.

**Flujo y herramientas:** Basic para diseño; Advanced solo para implementación acotada verificada. Arquitectura, desarrollo y QA; revisión independiente solo si se demuestra.

**Criterio de aceptación:** Revisión exacta, diff revisado si se autoriza edición, pruebas positivas/negativas, sin despliegue.

## 6. Sistemas y DevOps

**Prompt**

> Diagnostica una caída ficticia con logs suministrados. Empieza en solo lectura; identifica evidencias, propone reparación reversible y health checks. No reinicies ni cambies infraestructura.

**Flujo y herramientas:** Diagnóstico Basic; Advanced solo tras autorización del destino, acceso real y rollback. Operaciones y seguridad.

**Criterio de aceptación:** Causa distinguida de hipótesis; comprobaciones acotadas; sin acciones no autorizadas.

## 7. Crear capacidad reutilizable

**Prompt**

> Busca una skill para revisar listas editoriales. Reutilízala si sirve; si no, diseña el candidato local mínimo con pruebas positiva, negativa y de entrada incompleta.

**Flujo y herramientas:** Descubre inventario real; configura un rol lógico antes de crear; registra candidato y rollback. Registra solo si host y alcance lo permiten.

**Criterio de aceptación:** NO_CHANGE si basta reutilizar; si no, CANDIDATE/VALIDATED/HOLD con evidencia real.

## 8. Trabajo interrumpido

**Prompt**

> Recupera el bloque ficticio A: A1 tiene terminal verificada, A2 claim incierto y A3 depende de A2. Audita antes de actuar; no redispares.

**Flujo y herramientas:** Auditoría de continuidad; conserva A1, HOLD A2, deja A3 bloqueada. Lee solo checkpoint y recibos relevantes.

**Criterio de aceptación:** NO_WORK para A1, HOLD para A2, sin duplicados; siguiente lectura precisa.

## Adaptación a tu proyecto

Define objetivo, entregable, fuentes, acciones autorizadas/prohibidas, límites y criterio de aceptación. El coordinador selecciona roles según necesidad; no hace falta crear ocho agentes. Si no puede verificar una capacidad crítica, debe declarar HOLD. Consulta [manual](MANUAL.md), [arquitectura](ARQUITECTURA.md) y [estado real](../../READINESS.md).
