---
title: "Box Reflection Capture"
sidebar_position: 18
---

Define una región rectangular de influencia de reflexión, útil en habitaciones. Configura límites, mezcla y prioridad; no es un colisionador.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `boxReflectionCapture` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Renderizado |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.priority` | `0` | Prioridad |
| `props.blend` | `1` | Mezcla |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Sphere Reflection Capture](sphereReflectionCapture.md), [Sky Light](skyLight.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface BoxReflectionCaptureHandle extends NodeHandle {
  readonly type: 'boxReflectionCapture'
}
interface BoxReflectionCaptureNodeScriptHandle extends NodeScriptHandle, BoxReflectionCaptureHandle {
  readonly type: 'boxReflectionCapture'
}
```

[NodeHandle](../api/node.md).
