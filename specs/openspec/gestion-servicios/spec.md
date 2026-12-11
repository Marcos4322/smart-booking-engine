# Spec Delta

## Purpose

Describe el comportamiento que BookFlow expone actualmente para listar, consultar, crear, actualizar y eliminar servicios, incluidos sus vínculos con profesionales y reservas.

## ADDED Requirements

### Requirement: Listado autenticado de servicios

El sistema SHALL mostrar a los usuarios autenticados un listado paginado de servicios.

#### Scenario: Listado y navegación de página
- **WHEN** un usuario autenticado accede a `/core/servicio_list/`
- **THEN** se muestran hasta cinco servicios por página
- **AND** cada elemento del listado enlaza con la pantalla de actualización de ese servicio
- **AND** se incluye el componente común de paginación cuando el conjunto tiene varias páginas

#### Scenario: Listado vacío
- **WHEN** no existen servicios
- **THEN** el listado muestra `No existen servicios.`

#### Scenario: Ordenación ascendente
- **WHEN** la petición incluye `ordering=asc`
- **THEN** los servicios se ordenan por identificador ascendente

#### Scenario: Ordenación descendente
- **WHEN** la petición incluye `ordering=desc`
- **THEN** los servicios se ordenan por identificador descendente

#### Scenario: Ordenación predeterminada
- **WHEN** no se solicita `ordering=asc` ni `ordering=desc`
- **THEN** se aplica el orden por nombre declarado en el modelo

#### Scenario: Acceso anónimo
- **WHEN** un usuario no autenticado solicita el listado
- **THEN** el acceso queda protegido por `login_required` y se aplica la ruta de inicio de sesión configurada

### Requirement: Consulta del detalle del servicio

El sistema SHALL permitir consultar los campos del servicio y los profesionales asignados.

#### Scenario: Servicio existente
- **WHEN** un usuario autenticado accede a `/core/servicio_detail/<pk>/` con un identificador existente
- **THEN** el detalle muestra nombre, descripción, duración, precio y estado activo
- **AND** muestra los profesionales asignados

#### Scenario: Sin profesionales asignados
- **WHEN** el servicio no tiene profesionales relacionados
- **THEN** el detalle muestra `No hay profesionales asignados.`

#### Scenario: Servicio inexistente
- **WHEN** el identificador solicitado no corresponde a un servicio
- **THEN** la vista genérica de detalle sigue el comportamiento 404 estándar de Django

#### Scenario: Acceso anónimo al detalle
- **WHEN** un usuario no autenticado solicita el detalle
- **THEN** el acceso queda protegido por `login_required`

### Requirement: Creación de servicios

El sistema SHALL permitir crear servicios con los campos definidos por el formulario actual.

#### Scenario: Creación válida
- **WHEN** un usuario autenticado envía datos válidos para nombre, profesionales, descripción, duración, precio y estado
- **THEN** se crea el servicio
- **AND** se muestra `Servicio '<representación del servicio>' creado correctamente`
- **AND** se redirige a la pantalla de actualización del servicio creado

#### Scenario: Precio no positivo
- **WHEN** el precio enviado es cero o negativo
- **THEN** el formulario rechaza la creación con `El precio debe ser mayor que 0.`

#### Scenario: Descripción vacía
- **WHEN** la descripción se envía vacía
- **THEN** el modelo permite ese valor porque el campo está declarado con `blank=True`

#### Scenario: Campos inválidos o requeridos ausentes
- **WHEN** se envía un campo requerido vacío o un valor incompatible con el tipo o límites declarados por el modelo
- **THEN** la validación del `ModelForm` impide guardar el servicio y devuelve el formulario con sus errores

### Requirement: Actualización de servicios

El sistema SHALL permitir actualizar un servicio existente con el formulario definido para el modelo.

#### Scenario: Actualización válida
- **WHEN** un usuario autenticado envía datos válidos para un servicio existente
- **THEN** se guardan los cambios
- **AND** se muestra `Servicio '<representación del servicio>' actualizado correctamente`
- **AND** se redirige a la pantalla de actualización del mismo servicio

#### Scenario: Precio inválido al actualizar
- **WHEN** se envía un precio cero o negativo durante una actualización
- **THEN** el formulario rechaza el cambio con `El precio debe ser mayor que 0.`

#### Scenario: Servicio inexistente
- **WHEN** se solicita actualizar un identificador que no existe
- **THEN** la vista genérica de actualización sigue el comportamiento 404 estándar de Django

### Requirement: Eliminación de servicios

El sistema SHALL presentar una confirmación antes de eliminar un servicio y, si se elimina, retornar al listado.

#### Scenario: Confirmación de borrado
- **WHEN** un usuario autenticado accede a `/core/servicio_delete/<pk>/` para un servicio existente
- **THEN** la plantilla muestra el título `Eliminar servicio`
- **AND** muestra `¿Está seguro de que desea eliminar este servicio?`
- **AND** ofrece la confirmación mediante formulario POST con token CSRF

#### Scenario: Borrado confirmado
- **WHEN** el usuario confirma por POST la eliminación de un servicio sin reservas que lo protejan
- **THEN** la vista elimina el servicio
- **AND** redirige a `servicio_list`
- **AND** no se define un mensaje de éxito de eliminación en la vista

#### Scenario: Servicio referenciado por reservas
- **WHEN** hay reservas que hacen referencia al servicio
- **THEN** la relación `Reserva.servicio` con `on_delete=PROTECT` impide eliminarlo
- **AND** la vista no captura explícitamente `ProtectedError`
- **AND** la respuesta HTTP concreta y el mensaje resultante no están verificados

#### Scenario: Servicio inexistente
- **WHEN** se solicita la confirmación de borrado para un identificador inexistente
- **THEN** la vista genérica de borrado sigue el comportamiento 404 estándar de Django

### Requirement: Restricciones declaradas del modelo Servicio

El sistema SHALL conservar en los datos de servicio las propiedades y relaciones declaradas actualmente.

#### Scenario: Valores predeterminados y orden
- **WHEN** se crea un servicio sin cambiar el estado
- **THEN** el modelo declara `activo=True` como valor predeterminado
- **AND** el orden predeterminado del conjunto es por nombre

#### Scenario: Representación textual
- **WHEN** el servicio se representa como texto
- **THEN** el resultado usa el formato `<nombre> (<precio>€)`

#### Scenario: Campos numéricos
- **WHEN** se valida la duración o el precio
- **THEN** la duración usa `PositiveIntegerField` y el precio `DecimalField(max_digits=8, decimal_places=2)`
- **AND** no se atribuyen al modelo otras validaciones de negocio no declaradas

## Fuentes de verificación

- `backend/core/models.py`: campos, `ManyToManyField`, `PROTECT` desde reservas, orden, valores predeterminados y representación textual.
- `backend/core/forms.py`: campos de `ServicioForm` y validación explícita de precio.
- `backend/core/views.py`: protección de acceso, paginación, orden, mensajes y URL de éxito para las vistas CRUD.
- `backend/core/urls.py` y `backend/bookflow/urls.py`: nombres y prefijo de las rutas.
- `backend/templates/core/servicio_list.html`, `backend/templates/core/servicio_detail.html` y `backend/templates/common/base_confirm_delete.html`: contenido observable de listado, detalle y confirmación.
- `backend/common/mixins.py`: patrón de manejo de `ProtectedError`; no está aplicado a `ServicioDeleteView`.
