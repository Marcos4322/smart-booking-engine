# Plan: Gestión CRUD de reservas

## Resumen

Artefacto de planificación documental para describir la gestión de reservas ya implementada. `spec.md` contiene el contrato observable; esta planificación no autoriza implementar funcionalidades.

## Contexto técnico verificado

- El modelo `Reserva` enlaza cliente, profesional y servicio y registra intervalos, estado, bandera de validación y fecha de creación.
- Las vistas genéricas se protegen con `login_required` y usan `ReservaForm`, `CoreValidationMixin` y `SuccessMessageMixin` en alta/actualización.
- La validación estricta de inicio/fin se realiza en `backend/common/mixins.py`; la vista de borrado no usa un mixin que capture `ProtectedError`.

## Decisiones técnicas documentadas

1. Mantener el vocabulario de estados y los valores por defecto exactamente como aparecen en el modelo.
2. Especificar solo la validación temporal `fecha_fin > fecha_inicio`; no inferir control de disponibilidad, solapamientos o reglas de agenda.
3. Diferenciar el borrado exitoso (redirección al listado, sin mensaje definido en la vista) de la excepción causada por relaciones protegidas, cuyo resultado HTTP no se verificó.
4. Mantener como campo de lectura `fecha_creacion`, fuera de los campos editables del formulario.
5. Referenciar tanto el código de las vistas como las plantillas para que la aceptación pueda comprobarse visualmente.

## Límites

No se diseñan estados adicionales, cancelación especial, permisos por rol, notificaciones, pagos ni reglas de disponibilidad.

## Validación documental

Contrastar cada escenario con modelos, formulario, mixin, vistas, rutas y plantillas; revisar UTF-8 y estructura de la especificación. No ejecutar pruebas de aplicación ni implementación.
