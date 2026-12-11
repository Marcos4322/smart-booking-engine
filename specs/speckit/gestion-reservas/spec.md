# Feature Specification: Gestión CRUD de reservas

## Objetivo y contexto

BookFlow implementa operaciones autenticadas para consultar y mantener reservas que vinculan cliente, profesional y servicio. Esta especificación captura el CRUD web actual; no presupone reglas de disponibilidad o de negocio que no estén en el código.

## Requisitos funcionales

### RF-01 — Listar y ordenar reservas

El usuario autenticado puede acceder a `/core/reserva_list/`. El listado pagina de cinco en cinco y cada elemento enlaza con la actualización de la reserva. `ordering=asc` ordena por id ascendente; `ordering=desc`, por id descendente. Si ninguno de esos valores aplica, se conserva el orden del modelo por fecha de inicio descendente.

**Aceptación:** una colección de más de cinco registros presenta como máximo cinco por página; una colección vacía muestra `No existen reservas.`; el orden predeterminado presenta primero la fecha de inicio más reciente.

### RF-02 — Consultar detalle

La ruta `/core/reserva_detail/<pk>/` muestra cliente, profesional, servicio, inicio, fin, estado, indicador de validación y fecha de creación. La plantilla presenta el valor de estado del modelo, no su etiqueta traducida.

**Aceptación:** para una reserva existente aparecen esos ocho datos; un id no existente sigue el comportamiento 404 estándar de la vista genérica (no comprobado mediante solicitud HTTP).

### RF-03 — Crear y actualizar

El formulario contiene cliente, profesional, servicio, fecha de inicio, fecha de fin, estado y validada. `fecha_creacion` no forma parte del formulario; el modelo la registra automáticamente. Los estados permitidos son `pendiente`, `confirmada`, `completada` y `cancelada`; el valor inicial del modelo es `pendiente`, y `validada` inicia en falso.

La validación compartida exige `fecha_fin > fecha_inicio` tanto al crear como al actualizar. Si la fecha final es igual o anterior, se genera el mensaje `La fecha de fin debe ser posterior a la fecha de inicio.` y no se persiste el cambio.

Al crear se muestra `Reserva '<representación textual>' creada correctamente` y se redirige a la actualización del registro. Al actualizar se muestra `Reserva '<representación textual>' actualizada correctamente` y se redirige a su actualización.

**Aceptación:** fechas ordenadas y relaciones válidas permiten guardar; intervalos de duración cero o negativa producen el mensaje exacto y no se guardan.

### RF-04 — Eliminar

La confirmación de `/core/reserva_delete/<pk>/` muestra el título `Eliminar reserva` y el texto `¿Está seguro de que desea eliminar esta reserva?`; el formulario común envía por POST con token CSRF.

Si el borrado se completa, la vista redirige a `reserva_list`. La vista no define un mensaje de éxito de eliminación. Para un id inexistente aplica el comportamiento 404 estándar de la vista genérica de borrado (no probado con una solicitud HTTP).

**Aceptación:** se muestran el título y texto exactos; al confirmar un registro eliminable, el navegador retorna al listado sin un mensaje de éxito generado por la vista.

### RF-05 — Relaciones y restricciones

- Reserva referencia cliente, profesional y servicio con `on_delete=PROTECT`; dichos objetos relacionados no se pueden borrar mientras la reserva los proteja.
- La especificación no afirma un manejo HTTP o mensaje para esos errores de borrado: `ReservaDeleteView` no captura explícitamente `ProtectedError`.
- La reserva se ordena por inicio descendente en el modelo, salvo cuando la vista selecciona orden por id mediante `ordering=asc|desc`.
- No se encontró en `ReservaForm` ni en `CoreValidationMixin` una comprobación de solapamiento de reservas, disponibilidad del profesional, estado activo o correspondencia entre servicio y profesional.
- Las vistas list, detail, create, update y delete usan `login_required`; no se encontró autorización por rol.

## Casos límite y errores no verificados

- Elección de un cliente, profesional o servicio no existente se limita a las opciones válidas del `ModelForm`; el texto exacto de error no está personalizado.
- Un estado fuera de las opciones declaradas se rechaza mediante validación de campo; no se atribuye un texto de error específico.
- El resultado HTTP de un intento de borrado que genera `ProtectedError` no se verificó ejecutando el servidor.
- `backend/core/tests.py` no contiene casos de prueba de dominio, solo el esqueleto inicial.

## Referencias al proyecto

- `backend/core/models.py`: `Reserva`, estado, valores predeterminados, relaciones `PROTECT`, orden y `__str__`.
- `backend/core/forms.py`: campos de `ReservaForm`.
- `backend/common/mixins.py`: validación de `fecha_fin` y mensaje.
- `backend/core/views.py`: vistas de lista, detalle y CRUD, autenticación, mensajes y redirecciones.
- `backend/core/urls.py` y `backend/bookflow/urls.py`: rutas.
- `backend/templates/core/reserva_list.html`, `backend/templates/core/reserva_detail.html`, `backend/templates/common/base_confirm_delete.html` y `backend/templates/common/base.html`: presentación, confirmación y visualización de mensajes.
