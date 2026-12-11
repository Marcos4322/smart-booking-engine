# Design

## Contexto

El comportamiento se implementa en vistas genéricas autenticadas y en `ServicioForm`; véase `spec.md` para los criterios documentados.

## Decisiones técnicas observadas

- El modelo usa una relación muchos-a-muchos con profesionales y una relación `PROTECT` desde reservas.
- El formulario añade la única validación de negocio explícita identificada: precio mayor que cero.
- Listado paginado de cinco; orden por id bajo `ordering=asc|desc` y por nombre si no se activa ese selector.
- Alta y actualización muestran mensajes de éxito y redirigen a la pantalla de actualización.
- El borrado redirige al listado si termina correctamente y no define mensaje de éxito. La respuesta a `ProtectedError` no está comprobada.

## Límites

Documento descriptivo; no se proponen cambios de comportamiento, validaciones, permisos ni interfaz.

## Referencias

`backend/core/models.py`, `backend/core/forms.py`, `backend/core/views.py`, `backend/core/urls.py`, `backend/templates/core/servicio_list.html`, `backend/templates/core/servicio_detail.html`.
