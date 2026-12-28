---
title: "Mostrar libro"
sidebar_position: 88
---

Abre un libro de páginas ilustradas que el jugador pasa y cierra.

Código: `book`.

Categoría: Mensajes.

## Parámetros de autoría

| Parámetro | Selector | Opciones declaradas |
| --- | --- | --- |
| `widget` | `ui` | — |
| `title` | `text` | — |
| `pages` | `list` | — |
| `sound` | `audio` | — |

La tabla combina la matriz original con incorporaciones del registro actual inspeccionadas. No todos los parámetros son visibles simultáneamente. No se infieren valores iniciales no inspeccionados.

Cada entrada de `pages` tiene `text`, `image` (una textura) y `loc` (clave de localización). La imagen ocupa la pantalla y el texto aparece encima. Una página sin imagen conserva la ilustración anterior; una sin texto muestra solo la imagen; una sin ambos se omite. El evento se detiene con un error si ninguna página tiene contenido. El evento espera hasta que se cierra el libro: con `ui_cancel`, con el botón de cerrar o avanzando desde la última página. `ui_left` y `ui_right` pasan las páginas e `interact` avanza. `sound` suena en cada cambio de página. El selector opcional `widget` elige la presentación; si está vacío, se usa el rol `book` del proyecto. Consulta [Mostrar un libro](../../systems/events.md#mostrar-un-libro).

## Compilación

Clases de instrucciones registradas por la matriz: `HOST_CALL`, `HALT`. No es un listado fijo de bytecode para cualquier programa que lo contenga.

Esta instrucción delega la operación sobre el mundo al host. Un objetivo o recurso válido sigue siendo necesario cuando el comando lo requiere.
