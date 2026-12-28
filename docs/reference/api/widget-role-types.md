---
title: "Widget presentation roles"
sidebar_position: 41
---

The role identifies configured presentation, not a control or live instance. Manual open/close/toggle accepts the narrower set.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
type WidgetPresentationRole = 'hud' | 'crosshair' | 'dialogue' | 'choices' | 'book' | 'interactionPrompt' | 'heldActions' | 'inventory' | 'phone' | 'pauseMenu' | 'gameOver' | 'screenFade' | 'subtitles' | 'cinematicBars' | 'levelName' | 'skipIndicator' | 'phoneNotification'

type ManualWidgetRole = 'inventory' | 'phone' | 'pauseMenu' | 'gameOver'
```
