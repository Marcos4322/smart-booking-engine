# Spec Delta

## Purpose

Definir el comportamiento actualmente implementado para listar, consultar, crear, actualizar y eliminar profesionales en BookFlow.

## ADDED Requirements

### Requirement: Listado autenticado de profesionales

El sistema SHALL mostrar una lista paginada de profesionales a los usuarios autenticados.

#### Scenario: Listado disponible
- **WHEN** un usuario autenticado accede a `/core/profesional_list/`
- **THEN** el sistema muestra hasta cinco profesionales por página
- **AND** la plantilla enlaza cada profesional con su pantalla de actualización

#### Scenario: No existen profesionales
- **WHEN** no hay registros de profesionales
- **THEN** el sistema muestra el texto `No existen profesionales.`

#### Scenario: Ordenación ascendente por identificador
- **WHEN** el usuario solicita el listado con `ordering=asc`
- **THEN** el sistema ordena los profesionales por identificador ascendente

#### Scenario: Ordenación descendente por identificador
- **WHEN** el usuario solicita el listado con `ordering=desc`
- **THEN** el sistema ordena los profesionales por identificador descendente

#### Scenario: Acceso sin autenticar
- **WHEN** un usuario no autenticado accede al listado
- **THEN** el sistema redirige según la configuración de inicio de sesión

### Requirement: Consulta del detalle de un profesional

El sistema SHALL permitir consultar los datos principales de un profesional existente.

#### Scenario: Profesional existente
- **WHEN** un usuario autenticado accede a `/core/profesional_detail/<pk>/` con un identificador existente
- **THEN** el sistema muestra nombre, apellidos, correo electrónico, teléfono y estado activo

#### Scenario: Profesional inexistente
- **WHEN** el identificador no corresponde a ningún profesional
- **THEN** el sistema devuelve el resultado 404 estándar de Django para la vista de detalle

#### Scenario: Acceso sin autenticar
- **WHEN** un usuario no autenticado accede al detalle
- **THEN** el sistema redirige según la configuración de inicio de sesión

### Requirement: Creación de profesionales

El sistema SHALL permitir crear profesionales mediante un formulario autenticado.

#### Scenario: Datos válidos
- **WHEN** un usuario autenticado envía nombre, apellidos y correo válidos
- **THEN** el sistema crea el profesional
- **AND** muestra el mensaje `Profesional '<nombre completo>' creado correctamente`
- **AND** redirige a la pantalla de actualización del profesional creado

#### Scenario: Campos obligatorios
- **WHEN** se omiten nombre, apellidos o correo electrónico
- **THEN** el sistema no crea el profesional y vuelve a mostrar los errores del formulario

#### Scenario: Correo duplicado
- **WHEN** se introduce un correo electrónico ya registrado
- **THEN** el sistema no crea el profesional y muestra el error de unicidad del campo correo

#### Scenario: Correo con formato inválido
- **WHEN** se introduce un correo electrónico con formato inválido
- **THEN** el sistema no crea el profesional y mantiene el formulario con el error correspondiente

#### Scenario: Teléfono vacío
- **WHEN** el teléfono queda vacío
- **THEN** el sistema acepta el profesional

#### Scenario: Teléfono dentro de los límites admitidos
- **WHEN** el teléfono contiene al menos nueve caracteres
- **AND** no supera los veinte caracteres del campo
- **THEN** el sistema acepta el profesional

#### Scenario: Teléfono demasiado corto
- **WHEN** se introduce un teléfono que no está vacío y tiene menos de nueve caracteres
- **THEN** el sistema no crea el profesional y muestra `El teléfono debe tener al menos 9 caracteres.`

### Requirement: Actualización de profesionales

El sistema SHALL permitir actualizar los datos editables de un profesional existente.

#### Scenario: Actualización válida
- **WHEN** un usuario autenticado modifica el profesional y envía datos válidos
- **THEN** el sistema guarda los cambios
- **AND** muestra el mensaje `Profesional '<nombre completo>' actualizado correctamente`
- **AND** redirige a la pantalla de actualización del profesional

#### Scenario: Correo de otro profesional
- **WHEN** se intenta actualizar un profesional usando un correo ya registrado en otro profesional
- **THEN** el sistema no guarda el cambio y muestra el error de unicidad

#### Scenario: Profesional inexistente
- **WHEN** se intenta actualizar un identificador inexistente
- **THEN** el sistema devuelve el resultado 404 estándar de Django para la vista de actualización

### Requirement: Eliminación de profesionales

El sistema SHALL exigir confirmación antes de eliminar un profesional existente.

#### Scenario: Confirmación de eliminación
- **WHEN** un usuario autenticado accede a `/core/profesional_delete/<pk>/`
- **THEN** el sistema muestra el título `Eliminar profesional`
- **AND** muestra el mensaje `¿Está seguro de que desea eliminar este profesional?`

#### Scenario: Eliminación confirmada
- **WHEN** el usuario confirma el envío POST y el profesional puede eliminarse
- **THEN** el sistema elimina el profesional y redirige al listado
- **AND** la vista no define un mensaje de éxito de eliminación

#### Scenario: Profesional protegido por reservas
- **WHEN** existen reservas asociadas al profesional
- **THEN** la relación `PROTECT` impide la eliminación
- **AND** la vista no captura explícitamente `ProtectedError`
- **AND** la respuesta HTTP concreta ante este error no está verificada

#### Scenario: Dependencias de horarios o bloqueos
- **WHEN** existen horarios laborales o bloqueos asociados al profesional
- **THEN** las relaciones `CASCADE` permiten eliminar en cascada esos horarios y bloqueos cuando se elimina el profesional

#### Scenario: Profesional inexistente
- **WHEN** se intenta confirmar la eliminación de un identificador inexistente
- **THEN** el sistema devuelve el resultado 404 estándar de Django para la vista de eliminación

### Requirement: Restricciones verificadas del modelo de profesional

El sistema SHALL mantener las restricciones de datos declaradas en el modelo Profesional.

#### Scenario: Orden natural
- **WHEN** se consulta el listado sin `ordering=asc` ni `ordering=desc`
- **THEN** el modelo establece el orden por apellidos y después por nombre

#### Scenario: Representación textual
- **WHEN** se representa un profesional como texto
- **THEN** el resultado contiene su nombre seguido de sus apellidos

## Fuentes de verificación

- `backend/core/models.py`: campos, restricciones, orden predeterminado, representación textual y relaciones con horarios, reservas y bloqueos.
- `backend/core/forms.py`: campos y validación del teléfono del formulario.
- `backend/core/views.py`: autenticación, ordenación, paginación, mensajes y redirecciones CRUD.
- `backend/core/urls.py` y `backend/bookflow/urls.py`: rutas con prefijo `/core/`.
- `backend/templates/core/profesional_list.html`, `backend/templates/core/profesional_detail.html` y `backend/templates/common/base_confirm_delete.html`: presentación del listado, detalle y confirmación de borrado.
