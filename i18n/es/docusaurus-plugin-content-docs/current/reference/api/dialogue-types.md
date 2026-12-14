---
title: "Tipos de diálogo y disparadores"
sidebar_position: 31
---

TriggerInfo identifica un Trigger; Area3DSignalEvent identifica un solapamiento físico. No son intercambiables. La animación de diálogo es opcional.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface DialogAnim {
  enter?: 'none' | 'fade' | 'rise' | 'pop' | 'slide'
  exit?: 'none' | 'fade' | 'sink' | 'shrink' | 'slide'
  duration?: number
}
interface TriggerInfo {
  id: string
  name: string
  tag: string
}
interface Area3DSignalEvent {
  areaId: string
  type: 'body' | 'area'
  id: string
}
```
