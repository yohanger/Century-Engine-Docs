---
title: "Primitive"
sidebar_position: 11
---

Geometría procedural anterior conservada para escenas existentes. Para objetos nuevos usa Mesh3D con Mesh Filter en lugar de crear un nodo Primitive.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `primitive` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Geometría |

**Compatibilidad:** este tipo tiene `creatable: false`. No lo utilices como entrada normal de Add Node en escenas nuevas.

## Variantes

| Identificador | Propósito |
| --- | --- |
| `box` | Sólido rectangular. |
| `ramp` | Cuña inclinada. |
| `stairs` | Escalera configurable. |
| `cylinder` | Cilindro circular. |
| `cone` | Sólido cónico. |
| `sphere` | Geometría esférica. |
| `plane` | Superficie plana. |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `mat.shader` | `"builtin:blockout"` | Shader anterior por defecto |
| `mat.mapping` | `"object"` | Mapeado |
| `mat.params` | `{}` | Parámetros |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Mesh3D](mesh.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface PrimitiveHandle extends NodeHandle {
  readonly type: 'primitive'
  material: ResourceRef<'materials'>
  setMaterial(material: ResourceRef<'materials'>): void
  color: string
  roughness: number
  metallic: number
  opacity: number
}
interface PrimitiveNodeScriptHandle extends NodeScriptHandle, PrimitiveHandle {
  readonly type: 'primitive'
}
```

[NodeHandle](../api/node.md).
