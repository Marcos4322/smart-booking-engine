# Design

## Context

Este documento describe cómo se debe documentar una funcionalidad que ya existe. El comportamiento se deriva de las clases vistas en `core/views.py`, el modelo en `core/models.py`, las rutas en `core/urls.py`, el formulario en `core/forms.py` y las plantillas asociadas.

## Goals / Non-Goals

**Goals:**

- Registrar el contrato observable del CRUD de profesionales.
- Separar comportamientos comprobables de aspectos no demostrados.
- Alinear propuesta, especificaciones y tareas con la estructura instalada de OpenSpec.

**Non-Goals:**

- Diseñar nuevas vistas, servicios, modelos o permisos.
- Cambiar validaciones, mensajes, redirecciones o relaciones del código.
- Añadir búsqueda, filtros adicionales, roles o exportaciones no existentes.

## Decisions

**Documentar una sola capacidad cohesiva:** `gestion-profesionales` incluye el ciclo CRUD completo porque comparte el modelo, las rutas y el formulario existentes.

**Usar el comportamiento de Django como criterio:** Las vistas genéricas son la fuente de los resultados 404 y de los errores de formulario o unicidad; no se añadieron reglas de negocio externas.

**Mantener visibles las restricciones reales:** El correo es único, el teléfono puede estar vacío y, si se informa, admite de 9 a 20 caracteres; el estado activo tiene valor predeterminado verdadero.

**Distinguir protección y eliminación por dependencias:** Las reservas usan `PROTECT`, mientras horarios laborales y bloqueos usan `CASCADE`. La vista de profesionales no usa el `DeleteDependencyMixin`, por lo que no se especifica un manejo amigable que el código no demuestra.

**No declarar permisos por rol:** Las cinco vistas sólo aplican `login_required`; no se encontró una comprobación de grupo, propiedad del recurso o permiso granular para profesionales.

## Risks / Trade-offs

- [El manejo de eliminaciones protegidas no está implementado en la vista profesional] → La especificación deja como no verificada la respuesta exacta ante `ProtectedError` y no presupone un mensaje o redirección.
- [Las pruebas ejecutables no fueron solicitadas ni implementadas] → Las tareas se limitan a revisar el código y validar los documentos Markdown.
- [El detalle puede existir pero no aparecer como enlace desde el listado] → El diseño documenta la ruta sin afirmar que el listado la utilice.

## Migration Plan

No aplica: el cambio sólo añade documentación OpenSpec. No existe despliegue, migración de datos ni reversión de aplicación.

## Open Questions

Ninguna. Los aspectos no demostrados quedan expresamente fuera de los requisitos verificables.
