---
title: "Trigger"
sidebar_position: 23
---

Ejecuta acciones configuradas al cumplirse condiciones espaciales como entrar, salir o mirar. Configura región, condiciones y acciones; está orientado al gameplay y no equivale a Area3D.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `trigger` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Gameplay |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.tag` | `"zona"` | Etiqueta |
| `props.onEnter` | `""` | Evento de entrada |
| `props.onExit` | `""` | Evento de salida |
| `props.look` | `false` | Detección de mirada |
| `props.lookDistance` | `3` | Distancia de mirada |
| `props.onLook` | `""` | Evento de mirada |
| `props.onLookEnd` | `""` | Fin de mirada |
| `scale` | `[4,3,4]` | Volumen inicial |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Area3D](area3d.md), [Event](event.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface TriggerHandle extends NodeHandle {
  readonly type: 'trigger'
  triggerTag: string
  look: boolean
  lookDistance: number
}
interface TriggerNodeScriptHandle extends NodeScriptHandle, TriggerHandle {
  readonly type: 'trigger'
}
```

[NodeHandle](../api/node.md).
