---
title: "VFX 3D"
sidebar_position: 44
---

Emite efectos visuales 3D configurables. Asigna recurso y parámetros, y controla la activación en ejecución; no es un volumen físico sólido.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `vfx` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Renderizado |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.vfxId` | `""` | Recurso de efecto |
| `props.enabled` | `true` | Activación |
| `props.seed` | `1` | Semilla |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Event](event.md), [Light](light.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface VfxHandle extends NodeHandle {
  readonly type: 'vfx'
  enabled: boolean
}
interface VfxNodeScriptHandle extends NodeScriptHandle, VfxHandle {
  readonly type: 'vfx'
}
```

[NodeHandle](../api/node.md).
