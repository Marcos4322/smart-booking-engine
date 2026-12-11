# Entrega: especificaciones de BookFlow

Esta carpeta contiene cuatro especificaciones de funcionalidades que ya están implementadas en el proyecto. El objetivo es describir el comportamiento observado y poder contrastar sus criterios con el código; los documentos no proponen implementar cambios.

## Contenido

### `specs/openspec/`

Artefactos de dos cambios OpenSpec:

- **`gestion-profesionales/`** — gestión CRUD de profesionales. Incluye propuesta, delta de especificación, decisiones de diseño y tareas documentales.
- **`gestion-servicios/`** — gestión CRUD de servicios. Incluye propuesta, delta, diseño y tareas documentales.

OpenSpec organiza el trabajo sobre un proyecto existente mediante cambios con motivación (`proposal.md`), requisitos (`spec.md`), decisiones técnicas (`design.md`) y tareas (`tasks.md`). Los cambios fuente viven en `openspec/changes/`; los documentos de aquí son la copia de entrega. No se ha archivado ni aplicado ningún cambio.

### `specs/speckit/`

Artefactos de dos recorridos documentales basados en las fases de GitHub Spec Kit:

- **`gestion-horarios-laborales/`** — gestión CRUD de horarios laborales, con `spec.md`, `plan.md` y `tasks.md`.
- **`gestion-reservas/`** — gestión CRUD de reservas, con `spec.md`, `plan.md` y `tasks.md`.
- **`constitution.md`** — principios de trazabilidad y rigor aplicados a esta entrega.

La especificación define qué hace la funcionalidad; el plan registra contexto y decisiones técnicas verificadas; las tareas son de revisión documental y no de implementación.

## Comparación razonada

Ambas herramientas expresan requisitos y escenarios en Markdown versionable. OpenSpec resulta adecuado para las dos funcionalidades que se modelan como cambios de un sistema existente: separa el motivo del cambio, el delta de capacidades, el diseño y sus tareas. GitHub Spec Kit organiza las otras dos mediante una constitución compartida y artefactos de especificación, planificación y tareas, haciendo visible una secuencia más guiada de trabajo.

La asignación de profesionales y servicios a OpenSpec, y de horarios y reservas a Spec Kit, sigue la distribución requerida por la práctica; no implica que una herramienta sea técnicamente superior para esas entidades. La diferencia que se puede observar en esta entrega es la estructura documental: cambios y deltas en OpenSpec frente a principios y artefactos por fase en Spec Kit.

## Valoración personal

Después de preparar las especificaciones, considero que OpenSpec facilita especialmente la documentación de cambios sobre funcionalidades existentes, porque permite separar claramente la propuesta, los requisitos, el diseño y las tareas.

Por otro lado, GitHub Spec Kit ofrece una organización por fases que ayuda a estructurar el análisis y la planificación de una funcionalidad.

Para trabajar sobre BookFlow, ambas herramientas me han resultado útiles desde perspectivas diferentes. OpenSpec me ha permitido organizar los cambios documentales, mientras que Spec Kit me ha ayudado a estructurar las especificaciones, los planes y las tareas.

## Limitación de validación de herramientas

En el entorno usado para esta edición no están disponibles los ejecutables `openspec` ni `specify`, y no se instalaron dependencias ni se modificó la configuración. Los documentos Spec Kit se prepararon manualmente conforme a las fases y artefactos indicados en la guía de la práctica y a la documentación pública consultada; por tanto, no se afirma que se haya ejecutado `specify init` ni comandos `/speckit-*`. La validación estructural y de codificación de los Markdown se informa por separado. La propuesta de profesionales tuvo una validación OpenSpec satisfactoria en la sesión previa; la CLI no se pudo volver a ejecutar en este entorno.
