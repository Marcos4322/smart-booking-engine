# Proposal

## Why

BookFlow dispone actualmente de una interfaz CRUD para gestionar profesionales y conviene dejar constancia verificable de ese comportamiento existente. Falta una especificación que distinga las reglas realmente implementadas de las funciones que no están demostradas.

## What Changes

- Documenta el listado paginado y ordenable de profesionales.
- Documenta la consulta del detalle de un profesional.
- Documenta la creación y actualización mediante el formulario existente.
- Documenta la confirmación y ejecución de la eliminación.
- Recoge las validaciones observables, las restricciones de datos y los casos límite del módulo Core.

## Capabilities

### New Capabilities

- `gestion-profesionales`: Describe el comportamiento observable del listado, detalle, creación, actualización y eliminación de profesionales en la aplicación.

### Modified Capabilities

- Ninguna. No existen capacidades registradas bajo `openspec/specs/` que deban modificarse.

## Impact

- **Código observado**: `backend/core/models.py`, `backend/core/views.py`, `backend/core/urls.py`, `backend/core/forms.py` y las plantillas bajo `backend/templates/core/`.
- **Comportamiento documentado**: rutas bajo `/core/`, formulario de profesionales, paginación de cinco elementos, mensajes de éxito y restricciones del modelo.
- **Fuera de alcance**: implementación de código, cambios de interfaz, permisos adicionales, mejoras futuras y modificación de las especificaciones generales.
