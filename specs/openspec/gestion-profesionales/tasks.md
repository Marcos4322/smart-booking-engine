# Tasks

## 1. Revisión del comportamiento existente

- [x] 1.1 Revisar el modelo `Profesional` y sus relaciones y verificar con el contenido de `proposal.md` que los campos, valores por defecto y restricciones documentados son exactos.
- [x] 1.2 Revisar las vistas y rutas de profesionales y verificar que el listado, detalle, creación, actualización y eliminación estén incluidos en `spec.md`.
- [x] 1.3 Revisar el formulario de profesionales y contrastar las validaciones de teléfono, correo y campos obligatorios con los escenarios de `spec.md`.

## 2. Documentación OpenSpec

- [x] 2.1 Completar `proposal.md` y verificar que su objetivo, alcance, capacidades e impacto reflejan únicamente funcionalidad existente.
- [x] 2.2 Crear la especificación en `specs/gestion-profesionales/spec.md` y verificar que cada requisito tiene escenarios comprobables con la sintaxis WHEN/THEN exigida.
- [x] 2.3 Completar `design.md` y verificar que las decisiones técnicas están justificadas por archivos reales y que no propone cambios de aplicación.
- [x] 2.4 Revisar que toda la documentación esté redactada en español y diferencie comportamientos verificados de aspectos no verificados.

## 3. Verificación final de documentación

- [x] 3.1 Ejecutar `openspec validate gestion-profesionales` y verificar que la propuesta, las especificaciones y las tareas cumplen la estructura OpenSpec.
- [x] 3.2 Comprobar que los cambios en `openspec/changes/gestion-profesionales/` son documentales y no modifican código de aplicación.
- [x] 3.3 Comparar los requisitos con el código de `core` y confirmar que no se ha atribuido ninguna funcionalidad futura o no demostrada.
