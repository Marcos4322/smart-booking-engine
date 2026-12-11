# Feature Specification: Gestión CRUD de horarios laborales

## Objetivo y contexto

BookFlow dispone de operaciones autenticadas para listar, consultar, crear, actualizar y eliminar horarios asociados a un profesional. Esta especificación registra exclusivamente el comportamiento que se observa en el código existente.

## Requisitos funcionales

### RF-01 — Listar y ordenar horarios

El usuario autenticado puede consultar `/core/horariolaboral_list/`. La vista muestra cinco registros por página; con `ordering=asc` los ordena por id ascendente y con `ordering=desc` por id descendente. Si no se aplica uno de esos parámetros se conserva el orden del modelo: día de semana y hora de inicio. La plantilla enlaza cada fila a la actualización.

**Aceptación:** con más de cinco registros la página muestra cinco; con una colección vacía aparece `No existen horarios laborales.`; los dos valores de ordenación indicados alteran el orden por id.

### RF-02 — Consultar detalle

La ruta `/core/horariolaboral_detail/<pk>/` muestra profesional, día de semana, hora de inicio y hora de fin para el registro existente. La plantilla imprime `object.dia_semana`, por lo que presenta el valor numérico (0–6), no la etiqueta del día. El `__str__` usado en otros contextos sí utiliza la etiqueta, pero no es el valor que imprime el detalle.

**Aceptación:** para un horario de martes, el detalle imprime el código `1` en el campo del día.

### RF-03 — Crear y actualizar

El formulario expone profesional, día de semana, hora de inicio y hora de fin. Los días válidos definidos son 0 lunes, 1 martes, 2 miércoles, 3 jueves, 4 viernes, 5 sábado y 6 domingo.

La vista rechaza un horario si la hora final es igual o anterior a la inicial. Genera el mensaje `La hora de fin debe ser posterior a la hora de inicio.` y no guarda el formulario. La regla se aplica tanto a la creación como a la actualización.

Al crear se muestra `Horario laboral '<representación textual>' creado correctamente` y se redirige a la actualización del registro creado. Al actualizar se muestra `Horario laboral '<representación textual>' actualizado correctamente` y se redirige a su actualización.

**Aceptación:** un intervalo con fin posterior al inicio se acepta si las demás validaciones pasan; fin igual o anterior produce el mensaje indicado y no persiste cambios.

### RF-04 — Eliminar

La ruta `/core/horariolaboral_delete/<pk>/` requiere autenticación. La confirmación presenta el título `Eliminar horario laboral` y el texto `¿Está seguro de que desea eliminar este horario laboral?`. La plantilla común solicita POST y envía CSRF.

Si la eliminación termina correctamente, la vista redirige a `horariolaboral_list`. La vista no define un mensaje de éxito de borrado. Un identificador inexistente sigue el comportamiento 404 estándar de `DeleteView`.

**Aceptación:** al mostrar la confirmación aparecen el título y el texto exactos; al confirmar un horario existente se borra y se retorna al listado sin mensaje de éxito generado por esa vista.

### RF-05 — Restricciones y casos límite

- El modelo impone unicidad de la combinación exacta profesional, día, hora de inicio y hora de fin.
- La relación del horario con profesional usa `CASCADE`: borrar al profesional elimina sus horarios relacionados.
- La restricción compuesta no demuestra una validación general de solapamiento: no se afirma que intervalos distintos pero superpuestos sean rechazados.
- No se encontró una validación adicional de disponibilidad del profesional o de estado activo en `HorarioLaboralForm`.
- Las vistas CRUD aplican `login_required`; no se encontró autorización granular por rol.

## Errores y aspectos no verificados

- Identificador inexistente en detalle, actualización o borrado: se espera el comportamiento estándar de las vistas genéricas; no se ejecutaron pruebas HTTP.
- Duplicado exacto: existe la restricción de unicidad compuesta del modelo. El texto exacto del error de formulario no se personaliza en `HorarioLaboralForm` y no se afirma aquí.
- No se encontraron pruebas automatizadas específicas; `backend/core/tests.py` contiene únicamente el esqueleto inicial de Django.

## Referencias al proyecto

- `backend/core/models.py`: `HorarioLaboral`, opciones `DIAS_SEMANA`, `Meta.ordering`, `unique_together` y `__str__`.
- `backend/core/forms.py`: `HorarioLaboralForm`.
- `backend/common/mixins.py`: condición de orden inicio/fin y mensaje de error.
- `backend/core/views.py`: vistas de lista, detalle y CRUD, `paginate_by=5`, `login_required`, mensajes y URL de éxito.
- `backend/core/urls.py` y `backend/bookflow/urls.py`: rutas con prefijo `/core/`.
- `backend/templates/core/horariolaboral_list.html`, `backend/templates/core/horariolaboral_detail.html`, `backend/templates/common/base_confirm_delete.html` y `backend/templates/common/base.html`: valores presentados, confirmación y mensajes.
