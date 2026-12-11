# Proposal

## Why

BookFlow ya ofrece operaciones web para consultar y mantener servicios relacionados con profesionales y reservas. Esta propuesta registra el comportamiento actual como contrato verificable, sin proponer cambios en la aplicación.

## What Changes

- Documenta el listado paginado y ordenable y la consulta del detalle de servicios.
- Documenta creación, actualización y eliminación con los campos, validaciones, mensajes y redirecciones existentes.
- Explicita las restricciones de precio y las dependencias con reservas.

## Capabilities

### New Capabilities

- `gestion-servicios`: Comportamiento observable de consulta y CRUD de servicios.

### Modified Capabilities

- Ninguna. `openspec/specs/` no contiene capacidades existentes.

## Impact

- Código revisado: `backend/core/models.py`, `backend/core/forms.py`, `backend/core/views.py`, `backend/core/urls.py`, `backend/bookflow/urls.py` y plantillas `backend/templates/core/servicio_*.html` y `backend/templates/common/base_*.html`.
- El alcance se limita a documentación del comportamiento existente. No requiere cambios de código, datos, dependencias o despliegue.
