---
title: "MessagesApi"
sidebar_position: 46
---

Acceso mediante `game.messages`: chats, mensajes sin leer y notificaciones del móvil. `key` es una clave de Localization. El estado viaja en la partida guardada. Consulta [Móvil y PC](../../systems/devices.md).

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface ChatContact {
  name?: string
  nameKey?: string
  avatar?: string
  status?: string
  statusKey?: string
}

interface MessagesApi {
  send(chat: string, text: string, options?: ChatContact & { key?: string; from?: 'them' | 'me'; time?: string; notify?: boolean; seconds?: number; image?: Ref<'textures'>; video?: string }): number
  notify(title: string, text?: string, options?: { titleKey?: string; key?: string; avatar?: string; chat?: string; seconds?: number }): void
  contact(chat: string, options?: ChatContact): void
  typing(chat: string, on?: boolean): void
  open(chat?: string): Promise<unknown>
  close(): boolean
  readonly isOpen: boolean
  unread(chat?: string): number
  list(chat: string): { id: number; from: 'them' | 'me'; text: string; time: string; image?: string; video?: string }[]
  clear(chat?: string): void
}
```
