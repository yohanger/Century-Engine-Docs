---
title: "SkyMap"
sidebar_position: 15
---

Define el cielo y sus fases ambientales, con sincronización celeste opcional. Sky Light es la fuente separada de iluminación ambiental.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `skyMap` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Renderizado |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.skyPhases` | `[]` | Fases del cielo |
| `props.syncCelestial` | `false` | Sincronización celeste |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Sky Light](skyLight.md), [Light](light.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface SkyMapHandle extends NodeHandle {
  readonly type: 'skyMap'
  material: ResourceRef<'environmentMaterials'>
  setMaterial(material: ResourceRef<'environmentMaterials'>): void
  readonly projection: string
}
interface SkyMapNodeScriptHandle extends NodeScriptHandle, SkyMapHandle {
  readonly type: 'skyMap'
}
```

[NodeHandle](../api/node.md).
