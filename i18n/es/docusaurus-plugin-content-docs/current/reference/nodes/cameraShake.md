---
title: "Camera Shake Base"
sidebar_position: 22
---

Configura la sacudida de cámara y su influencia espacial. Requiere cámara y flujo de activación o efecto correspondiente; no sustituye a la cámara.

| Campo | Valor |
| --- | --- |
| Identificador de registro | `cameraShake` |
| Tipo base | [Node3D](node3d.md) |
| Categoría | Gameplay |

## Campos declarados seleccionados

| Campo | Valor inicial | Propósito |
| --- | --- | --- |
| `props.camera` | `""` | Referencia de cámara |
| `props.enabled` | `true` | Activación |
| `props.autoPlay` | `true` | Reproducción inicial |
| `props.loop` | `true` | Bucle |
| `props.pattern` | `"sine"` | Patrón |
| `props.clip` | `""` | Referencia de clip |
| `props.position` | `[0,0.012,0]` | Amplitud de posición |
| `props.rotation` | `[0,0,0.12]` | Amplitud de rotación |
| `props.frequency` | `0.65` | Frecuencia |
| `props.duration` | `0` | Duración |
| `props.blendIn` | `0.4` | Mezcla de entrada |
| `props.blendOut` | `0.25` | Mezcla de salida |
| `props.positionFrequency` | `[1,1,1]` | Frecuencia de posición |
| `props.rotationFrequency` | `[1,1,1]` | Frecuencia de rotación |
| `props.positionPhase` | `[0,0,0]` | Fase de posición |
| `props.rotationPhase` | `[0,0,0]` | Fase de rotación |

Son los valores observados del modelo o creación, no una lista exhaustiva de propiedades del Inspector o Runtime. Los campos heredados se documentan en el tipo base.

## Ciclo de vida

Los nodos registrados heredan metadatos comunes de señales de ciclo de vida. Consulta el [ciclo de vida](../../fundamentals/execution-order.md) para conocer activación, procesamiento y salida.

## Nodos relacionados

[Camera](camera.md).

## Scripting: tipos declarados

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface CameraShakeHandle extends NodeHandle {
  readonly type: 'cameraShake'
  enabled: boolean
  autoPlay: boolean
  loop: boolean
  pattern: "sine" | "noise" | "clip"
  shakePosition: Vec3
  shakeRotation: Vec3
  frequency: number
  positionFrequency: Vec3
  rotationFrequency: Vec3
  positionPhase: Vec3
  rotationPhase: Vec3
  duration: number
  blendIn: number
  blendOut: number
  playShake(options?: { intensity?: number }): boolean
  stopShake(): boolean
  setShakeIntensity(intensity: number): boolean
  isShakePlaying(): boolean
}
interface CameraShakeNodeScriptHandle extends NodeScriptHandle, CameraShakeHandle {
  readonly type: 'cameraShake'
}
```

[NodeHandle](../api/node.md).
