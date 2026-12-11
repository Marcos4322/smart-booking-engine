# Design

## Context

La aplicación ya implementa un CRUD con vistas genéricas y `ServicioForm`. El modelo relaciona servicios con profesionales mediante una relación muchos-a-muchos y las reservas referencian servicios con `PROTECT`. Véase `proposal.md` para el motivo y `specs/openspec/gestion-servicios/spec.md` para el contrato observable.

## Goals / Non-Goals

**Goals:**

- Reflejar en los artefactos OpenSpec el comportamiento presente y sus límites comprobables.
- Mantener trazabilidad entre requisitos y fuentes del proyecto.

**Non-Goals:**

- Diseñar validaciones o mensajes nuevos.
- Cambiar la forma de borrar servicios protegidos ni la relación con profesionales.
- Proponer búsquedas, permisos por rol o nuevas reglas de precio/duración.

## Decisions

- **Una capacidad para el CRUD:** El modelo, formulario, rutas y plantillas corresponden a una misma conducta persistente; la propuesta crea `gestion-servicios`.
- **Restricciones desde fuentes concretas:** El precio estrictamente positivo procede de `ServicioForm.clean_precio`; `PositiveIntegerField`, precisión decimal y estado por defecto proceden del modelo.
- **Documentar la protección sin adivinar su respuesta HTTP:** Las reservas usan `PROTECT`, pero `ServicioDeleteView` no usa `DeleteDependencyMixin`; por eso se deja la respuesta exacta como no verificada.
- **Separar el detalle del enlace de listado:** La ruta y plantilla de detalle existen, aunque el listado enlaza a actualización. La especificación no afirma que exista un enlace al detalle desde esa plantilla.

## Risks / Trade-offs

- [La eliminación de un servicio relacionado con reservas puede producir una excepción no tratada por la vista] → Se documentan la relación y la falta de respuesta HTTP verificada, sin describir una recuperación inexistente.
- [Las validaciones estándar de ModelForm dependen del modelo y de Django] → La especificación identifica los campos fuente y no inventa textos de error para ellos.

## Migration Plan

No aplica: esta propuesta añade documentación. No se modifican datos, código, dependencias ni despliegue.

## Open Questions

Ninguna que cambie el alcance o el contrato. La respuesta exacta a `ProtectedError` permanece expresamente sin verificar.
