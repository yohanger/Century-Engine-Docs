---
title: "Spawn"
sidebar_position: 20
---

Representa un punto de aparición consumido por el sistema correspondiente, no un controlador de personaje. Se conserva para leer proyectos existentes; no se ofrece para nuevas altas.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `spawn` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Gameplay |

**Compatibilidad:** este tipo tiene `creatable: false`. No lo utilices como entrada normal de Add Node en escenas nuevas.

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.tag` | `"player"` | Etiqueta de aparición |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[CharacterBody3D](characterbody3d.md), [Node3D](node3d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface SpawnHandle extends NodeHandle {
  readonly type: 'spawn'
  spawnTag: string
}
interface SpawnNodeScriptHandle extends NodeScriptHandle, SpawnHandle {
  readonly type: 'spawn'
}
```

[NodeHandle](../api/node.md).
