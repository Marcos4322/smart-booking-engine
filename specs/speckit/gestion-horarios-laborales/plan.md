# Plan: Gestión CRUD de horarios laborales

## Resumen

Artefacto de planificación documental para describir las vistas ya existentes de horarios laborales. El alcance funcional se define en `spec.md`; no se plantea implementar ni alterar la aplicación.

## Contexto técnico verificado

- El recurso es el modelo `HorarioLaboral` en `backend/core/models.py`.
- Las vistas son genéricas y usan `HorarioLaboralForm`, `CoreValidationMixin` y `login_required`.
- Las rutas están bajo `/core/`; las plantillas específicas están en `backend/templates/core/`.
- El formulario no añade validaciones propias. La regla de hora final posterior a la inicial está en el mixin compartido.

## Decisiones técnicas documentadas

1. Conservar como contrato el identificador de día numérico presentado por la plantilla de detalle; no inferir que se muestra el nombre localizado.
2. Distinguir unicidad exacta del conjunto (profesional, día, inicio, fin) de detección de solapamientos, que no está implementada.
3. Describir la respuesta de error de rangos inválidos como mensaje Django observable; no asignarle código HTTP que el código no establece.
4. Registrar los textos de eliminación desde la vista y la plantilla común; no atribuir un mensaje de éxito al borrado.
5. Dejar los resultados HTTP de identificadores inexistentes sin probar como no verificados, aunque las vistas genéricas definen el comportamiento habitual.

## Límites

No se añaden reglas para disponibilidad, descansos, intervalos superpuestos distintos o profesionales activos. Tampoco se corrige la presentación numérica del detalle.

## Validación documental

Comprobar cada requisito contra las referencias indicadas en `spec.md`, confirmar la estructura de escenarios y revisar la codificación UTF-8. No se ejecutan pruebas funcionales ni implementación.
