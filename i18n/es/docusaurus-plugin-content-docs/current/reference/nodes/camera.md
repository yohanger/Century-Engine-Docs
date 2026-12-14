---
title: "Camera"
sidebar_position: 21
---

Define un punto de vista y una proyección para gameplay o cinemáticas. El sistema de cámaras selecciona la cámara activa; una cámara no mueve personajes por sí sola.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `camera` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Gameplay |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.fov` | `70` | Grados; rango del descriptor 10–140 |
| `props.main` | `false` | Declaración de cámara principal |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Camera Shake Base](cameraShake.md), [CharacterBody3D](characterbody3d.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface CameraHandle extends NodeHandle {
  readonly type: 'camera'
  fov: number
  acquire(options?: CameraTransitionOptions): CameraLease | null
}
interface CameraNodeScriptHandle extends NodeScriptHandle, CameraHandle {
  readonly type: 'camera'
}
```

[NodeHandle](../api/node.md), [CameraApi](../api/camera.md).
