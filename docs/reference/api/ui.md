---
title: "UiApi"
sidebar_position: 15
---

Create, attach, locate and close Widget instances through the native presentation system.

Access: `game.ui`. These signatures describe the scripting declaration used for editor tooling. Runtime support and valid target context must be checked separately.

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
