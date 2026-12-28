---
title: "Roles de presentación Widget"
sidebar_position: 41
---

El rol identifica presentación configurada, no un control o una instancia viva. Open/close/toggle manual acepta el conjunto más estrecho.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
type WidgetPresentationRole = 'hud' | 'crosshair' | 'dialogue' | 'choices' | 'book' | 'interactionPrompt' | 'heldActions' | 'inventory' | 'phone' | 'pauseMenu' | 'gameOver' | 'screenFade' | 'subtitles' | 'cinematicBars' | 'levelName' | 'skipIndicator' | 'phoneNotification'

type ManualWidgetRole = 'inventory' | 'phone' | 'pauseMenu' | 'gameOver'
```
