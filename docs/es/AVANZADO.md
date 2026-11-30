# Guía de configuración Advanced

**Versión preliminar; adaptador de revisión real deshabilitado (RUN_NOT_VALIDATED). Guía de preflight y evaluación, no instalador.**

## 1. Cuándo utilizarlo

Usa Basic para planificación y herramientas autorizadas existentes. Elige Advanced solo si necesitas ejecutor nativo, revisión independiente real, cambios de código o continuidad operativa persistente. No instales un runtime solo para completar una lista.

## 2. Lista de preflight

| Comprobación | Evidencia necesaria |
|---|---|
| Alcance | Proyecto aprobado, origen y revisión exactos; raíces excluidas |
| Runtime | Identidad real de host, ejecutable/versión y proveedor autenticado |
| Perfil | Perfil dedicado aprobado y procedencia efectiva de política |
| Permisos | Restricciones de lectura/escritura/herramientas/red probadas con datos ficticios |
| Almacenamiento | Recibos propios fuera del checkout; IDs estables y solicitud exacta |
| Límites | Tiempo, presupuesto, efectos permitidos, reparaciones y rollback finitos |

Evidencia crítica ausente implica HOLD. No copies credenciales, reutilices rutas privadas del mantenedor ni relajes políticas. Los permisos nombrados no deben quedar anulados silenciosamente por flags sandbox antiguos.

## 3. Evaluar el kit opcional

El kit opcional es independiente del ZIP. Lee su contrato exacto de campos antes de preparar una política local. Los helpers Git requieren Git y Python; la revisión candidata es solo Windows y usa Python 3.11+ y Codex elegible. El planificador puntual es específico de Windows. No se acredita paridad de revisión real en macOS/Linux.

En un checkout sintético aislado, con configuración Git local aprobada y sin red externa, el comando documentado desde optional/advanced es:

```sh
python -B -m unittest discover -s tests -v
```

Esto prueba helpers y fixtures de política; no despacha un modelo ni habilita producción. Usa solo check con la política local y solicitud exactas descritas en el manual del kit. No eludas RUN_NOT_VALIDATED.

## 4. Validar ejecución independiente

1. Verifica soporte nativo real y registro explícito del rol seleccionado; no instales globalmente.
2. Usa una tarea sintética de solo lectura con ID estable y ámbito del padre aprobado.
3. Observa IDs de padre e hijo, salida terminal y política efectiva; prueba un caso negativo de alcance.
4. Reconcilia evidencias sin redispatch ante incertidumbre; registra PASS solo para la ruta exacta probada.

## 5. Recuperación y promoción

Reserva antes de cualquier despacho real. Conserva claims inciertos, reconcilia recibos terminales y verifica aparte el estado actual del destino. Mantén contador de reparaciones tras relevo. No infieras rotación automática de chat, recuperación de generación activa ni funcionamiento permanente. La promoción exige gate específico; el adaptador de revisión sigue deshabilitado.

[Contrato exacto y comandos del kit](../../optional/advanced/README.md) · [Preflight incluido](../../plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/ADVANCED.md) · [Evidencias actuales](../../VALIDATION.md) · [Estado](../../READINESS.md).
