---
title: "Widget"
sidebar_position: 40
---

Presenta uno o varios recursos Widget reutilizables en pantalla o mundo. Añade una entrada con recurso .widget y configura cámara, espacio de presentación y entrada.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `widget` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Interfaz |

## Variantes

| Identificador | Propósito |
| --- | --- |
| `widget` | Recursos Widget reutilizables con instancias independientes. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.cameraMode` | `"active"` | Cámara objetivo |
| `props.cameraId` | `""` | ID de cámara |
| `props.space` | `"screen"` | Espacio de presentación |
| `props.visible` | `true` | Visibilidad |
| `props.opacity` | `1` | Opacidad |
| `props.entries` | `[]` | Entradas de recursos |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Node3D](node3d.md), [Camera](camera.md), [Canvas (Sprite2D)](canvas.md).

## Scripting

No hay un WidgetNodeHandle especializado en la declaración inspeccionada. La API declarada utiliza instancias obtenidas mediante `game.ui.widgetEntry(nodeId, entryId)`; consulta [UiApi](../api/ui.md) y [WidgetInstance](../api/widget-instance.md).
