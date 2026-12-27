---
title: "WeatherApi"
sidebar_position: 45
---

Access through `game.weather`. It drives clouds, wind, rain and sunlight during the game and never writes to World Settings. See [Weather and sky](../../systems/weather.md).

`set` accepts a phenomenon name or an object, and a transition time in seconds: `game.weather.set('storm', 10)`.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

```ts
interface WeatherApi {
  readonly phenomenon: 'normal' | 'cloudy' | 'rain' | 'storm'
  readonly wind: { x: number; z: number; speed: number }
  readonly rain: number
  set(change: 'normal' | 'cloudy' | 'rain' | 'storm' | { phenomenon?: 'normal' | 'cloudy' | 'rain' | 'storm'; windSpeed?: number; windDir?: number; gust?: number; rain?: number; dropColor?: string }, seconds?: number): void
}
```
