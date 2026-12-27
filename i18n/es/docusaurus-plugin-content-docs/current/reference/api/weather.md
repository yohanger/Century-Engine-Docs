---
title: "WeatherApi"
sidebar_position: 45
---

Acceso mediante `game.weather`. Gobierna nubes, viento, lluvia y luz del sol durante la partida y nunca escribe en World Settings. Consulta [Clima y cielo](../../systems/weather.md).

`set` admite el nombre de un fenómeno o un objeto, y la duración de la transición en segundos: `game.weather.set('storm', 10)`.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface WeatherApi {
  readonly phenomenon: 'normal' | 'cloudy' | 'rain' | 'storm'
  readonly wind: { x: number; z: number; speed: number }
  readonly rain: number
  set(change: 'normal' | 'cloudy' | 'rain' | 'storm' | { phenomenon?: 'normal' | 'cloudy' | 'rain' | 'storm'; windSpeed?: number; windDir?: number; gust?: number; rain?: number; dropColor?: string }, seconds?: number): void
}
```
