---
title: "Decal"
sidebar_position: 30
---

Proyecta una textura sobre superficies para marcas o detalles. Requiere textura y geometría receptora compatible; no es una superficie física independiente.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `decal` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Renderizado |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.targetId` | `""` | Malla destino |
| `props.image` | `""` | Recurso de imagen |
| `props.size` | `[1,1,0.5]` | Dimensiones de proyección |
| `props.opacity` | `1` | Opacidad |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Mesh3D](mesh.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface DecalHandle extends NodeHandle {
  readonly type: 'decal'
  image: ResourceRef<'textures'>
  size: Vec3
  opacity: number
}
interface DecalNodeScriptHandle extends NodeScriptHandle, DecalHandle {
  readonly type: 'decal'
}
```

[NodeHandle](../api/node.md).
