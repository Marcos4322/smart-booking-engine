# Spec Delta: Gestión CRUD de servicios

## Purpose

Describe el comportamiento actualmente implementado para consultar, crear, actualizar y eliminar servicios en BookFlow.

## Requisitos funcionales y criterios de aceptación

### Listado y consulta

- El listado requiere usuario autenticado, muestra hasta cinco servicios por página y muestra `No existen servicios.` cuando está vacío.
- Cada elemento enlaza con la actualización; la ruta de detalle presenta nombre, descripción, duración, precio, estado y profesionales.
- Si no hay profesionales relacionados, el detalle muestra `No hay profesionales asignados.`
- `ordering=asc` y `ordering=desc` ordenan por id; sin esos valores se aplica el orden predeterminado del modelo por nombre.
- Los identificadores inexistentes en detalle o actualización siguen el comportamiento 404 estándar de las vistas genéricas de Django.

### Creación y actualización

- El formulario contiene profesionales, nombre, descripción, duración, precio y activo.
- El nombre tiene máximo 150 caracteres; la descripción puede quedar vacía; la duración usa `PositiveIntegerField`; el precio usa `DecimalField(max_digits=8, decimal_places=2)`; activo tiene valor predeterminado verdadero.
- El formulario rechaza precio cero o negativo con `El precio debe ser mayor que 0.` tanto al crear como al actualizar.
- En alta muestra `Servicio '<representación del servicio>' creado correctamente` y redirige a su actualización.
- En actualización muestra `Servicio '<representación del servicio>' actualizado correctamente` y redirige a la actualización del mismo servicio.

### Eliminación

- La confirmación muestra el título `Eliminar servicio` y el texto `¿Está seguro de que desea eliminar este servicio?`, con envío POST protegido por CSRF.
- Si se elimina, se redirige a `servicio_list`; la vista no declara un mensaje de éxito de borrado.
- Las reservas referencian servicios con `on_delete=PROTECT`. La vista no captura explícitamente `ProtectedError`; el mensaje y respuesta HTTP resultantes no están verificados.
- Un id inexistente sigue el 404 estándar de la vista genérica de borrado.

## Casos límite y errores no verificados

- La validación del precio cubre explícitamente los valores `<= 0`; otros errores de campo se delegan al `ModelForm`.
- La relación con profesionales es ManyToMany; no hay validación personalizada de estado activo en `ServicioForm`.
- No se encontró una regla para prevenir solapamiento o comprobar disponibilidad de profesionales.
- La respuesta ante el borrado protegido por reservas no se ha ejecutado y queda no verificada.

## Fuentes de verificación

`backend/core/models.py` (campos, relaciones y orden); `backend/core/forms.py` (`ServicioForm.clean_precio`); `backend/core/views.py` (vistas CRUD); `backend/core/urls.py` y `backend/bookflow/urls.py`; `backend/templates/core/servicio_list.html`, `backend/templates/core/servicio_detail.html`, `backend/templates/common/base_confirm_delete.html`.
