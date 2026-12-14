---
title: "UiApi"
sidebar_position: 15
---

Crea, monta, localiza y cierra instancias Widget mediante la presentación nativa.

Acceso: `game.ui`. Estas firmas describen la declaración de scripting utilizada por las herramientas del editor. La disponibilidad en Runtime y el contexto válido del objetivo se verifican por separado.

```ts
configuredResource(role: WidgetPresentationRole): string
configuredWidget(role: WidgetPresentationRole): WidgetInstance | null
openConfigured(role: ManualWidgetRole, variables?: Record<string, unknown>, options?: {inputMode?: 'game' | 'ui' | 'both'; pause?: boolean; layer?: number}): Promise<unknown>
closeConfigured(role: ManualWidgetRole, result?: unknown): boolean
toggleConfigured(role: ManualWidgetRole, variables?: Record<string, unknown>, options?: {inputMode?: 'game' | 'ui' | 'both'; pause?: boolean; layer?: number}): Promise<unknown>
signal(instanceId: string, name: string, data?: unknown): Promise<void>
resolve(name: Ref<'uis'>): WidgetInstance | null
createWidget(resource: ResourceRef<'uis'>, options?: { variables?: Record<string, unknown> }): WidgetInstance
getWidget(instanceId: string): WidgetInstance | null
widgetEntries(nodeId: string): WidgetInstance[]
widgetEntry(nodeId: string, entryId: string): WidgetInstance | null
open(name: Ref<'uis'>, props?: object, opts?: { modal?: boolean; layer?: number | string; inputMode?: 'game' | 'ui' | 'both'; pause?: boolean }): Promise<any>
close(name: Ref<'uis'>, result?: any): boolean
toggle(name: Ref<'uis'>, props?: object, opts?: { modal?: boolean; layer?: number | string; inputMode?: 'game' | 'ui' | 'both'; pause?: boolean }): Promise<any>
isOpen(name: Ref<'uis'>): boolean
closeAll(): void
next(): void
pick(index: number): void
resume(): void
quit(): void
```
