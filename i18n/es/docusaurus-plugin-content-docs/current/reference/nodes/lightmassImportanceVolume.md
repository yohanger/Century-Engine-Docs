---
title: "Lightmass Importance Volume"
sidebar_position: 19
---

Prioriza una región durante la construcción de Lightmass. Afecta el horneado, no emite luz ni bloquea el movimiento.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `lightmassImportanceVolume` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Renderizado |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.weight` | `4` | Peso de prioridad de horneado |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Light](light.md), [Sky Light](skyLight.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface LightmassImportanceVolumeHandle extends NodeHandle {
  readonly type: 'lightmassImportanceVolume'
}
interface LightmassImportanceVolumeNodeScriptHandle extends NodeScriptHandle, LightmassImportanceVolumeHandle {
  readonly type: 'lightmassImportanceVolume'
}
```

[NodeHandle](../api/node.md).
