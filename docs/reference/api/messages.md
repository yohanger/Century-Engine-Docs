---
title: "MessagesApi"
sidebar_position: 46
---

Access through `game.messages`: chats, unread messages and phone notifications. `key` is a Localization key. The state is stored in saved games. See [Phone and PC](../../systems/devices.md).

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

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
