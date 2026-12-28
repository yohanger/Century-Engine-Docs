---
title: "Trabajar con Event Editor"
sidebar_position: 5
---

Un nodo Event contiene páginas narrativas. Selecciona o abre un Event en el editor para trabajar con sus páginas. Las tres columnas describen la página actual, no tres eventos separados.

![Editor de eventos con el evento de la llave del ejemplo: páginas, condiciones y comandos.](/img/event-editor-es.png)

1. Las pestañas seleccionan la página que vas a editar. Crear otra página no la hace elegible durante el juego por sí solo.
2. La columna izquierda contiene las condiciones y la vista del gráfico. Interruptores, objetos y auto-interruptores determinan si la página puede seleccionarse.
3. La columna central configura movimiento autónomo, física, opciones, disparador y mirada. Action requiere una interacción elegible; Automatic puede repetirse mientras la página permanezca elegible.
4. La columna derecha contiene la lista ordenada de comandos. Utiliza Insert Command para abrir el selector por categorías, busca el comando y confirma sus parámetros. Aquí puedes editar o reordenar los comandos seleccionados.
5. El pie de diagnóstico indica problemas de compilación. Lee el error original y localiza el comando o campo, en lugar de crear otro evento para evitarlo.

## Una nota que puede leerse dos veces

Crea un Event nuevo y deja elegible su primera página. Selecciona Action como disparador y configura el alcance de interacción. Inserta Mostrar texto (`text`), escribe «La puerta está cerrada» y confirma. Si no hay recurso de presentación configurado, configura el Widget de diálogo en GameManager o selecciona el Widget opcional del comando. Guarda el evento y el proyecto. En Play, acércate al evento, apunta si es necesario y activa la acción de interacción asignada. Termina el diálogo y vuelve a interactuar. Ambas interacciones deberían mostrar el mismo mensaje: este comando no modifica la elegibilidad del evento.

Para que la nota se comporte de otro modo después de leerla, inserta Auto-interruptor (`selfSwitch`) después del diálogo, activa A y crea una segunda página con A como condición y un mensaje distinto. Comprueba la página seleccionada y su elegibilidad en el editor. Así se entiende por qué la progresión narrativa es un cambio de estado, no un evento duplicado.

Consulta [comandos de Events](../reference/events/index.md) y [ejecución de Events](../systems/events.md). Este recorrido procede de las fuentes; no es una partida grabada.
