---
title: "Weather and sky"
sidebar_position: 16
---

A scene can have a single weather. The same wind moves clouds, vegetation, rain and water, and clouds dim the sun and moon lights by themselves. A scene without configured weather keeps its usual wind and light.

![Weather in World Settings, with a cloudy sky in the viewport.](/img/weather-settings-en.png)

## Prepare the sky

1. Add [SkyMap](../reference/nodes/skyMap.md) and [Sky Light](../reference/nodes/skyLight.md). SkyMap draws the background; Sky Light needs built lighting (Build).
2. Add a [Cloud](../reference/nodes/cloud.md) node. It draws one cloud sky over SkyMap, so its position has no effect. Without SkyMap there is no background sky.
3. In World Settings, open **Weather** and choose a **Phenomenon**.

| Phenomenon | Result |
| --- | --- |
| Not used | The scene does not use the weather system. |
| Normal | Scattered clouds. |
| Cloudy | Overcast sky and less sunlight. |
| Rain | Overcast sky with rain. |
| Storm | Heavy rain and lightning. |

The other settings are Wind (0 to 40 m/s, default 3), Wind direction, Gusts and, with rain, Rain amount and Drop color. Rain is shown in Play: roofs stop it and it makes ripples in water. Light baked into lightmaps does not change with the weather.

![A storm in Play Mode.](/img/storm-en.png)

## Change the weather during the game

```js
game.weather.set('storm', 10)                     // storm within 10 seconds
game.weather.set({ phenomenon: 'rain', windSpeed: 8 }, 5)
if (game.weather.rain > 0.5) game.log('Heavy rain')
```

Changes affect only the running game; they do not write to World Settings. See [WeatherApi](../reference/api/weather.md).

## Water and dripping

Adding [Water](../reference/nodes/water.md) creates a dripping plane: still water where drops fall. Ocean, lake, pond, river and puddle are in the same menu. The dripping plane and the puddle are visual sheets where the player does not swim.

## Handheld camera and ISO camera

The First Person prefab includes a Camera Shake linked to its camera, with different strength when idle, walking and running. Prefabs already present in a project do not change.

The ISO camera is a post-processing profile that looks like a night video recorded with a phone. It is in `Assets/Engine Data Source/Profiles`; using it creates an editable copy in the project.
