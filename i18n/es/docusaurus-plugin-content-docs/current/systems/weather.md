---
title: "Clima y cielo"
sidebar_position: 16
---

Una escena puede tener un único clima. El mismo viento mueve nubes, vegetación, lluvia y agua, y las nubes atenúan por sí solas la luz del sol y de la luna. Una escena sin clima configurado conserva su viento y su luz de siempre.

![Clima en Configuración del mundo, con cielo nublado en la vista.](/img/weather-settings-es.png)

## Preparar el cielo

1. Añade [SkyMap](../reference/nodes/skyMap.md) y [Sky Light](../reference/nodes/skyLight.md). SkyMap dibuja el fondo; Sky Light necesita la iluminación construida (Build).
2. Añade un nodo [Cloud](../reference/nodes/cloud.md). Dibuja un solo cielo de nubes sobre SkyMap, así que su posición no influye. Sin SkyMap no hay cielo de fondo.
3. En World Settings, abre **Clima** y elige **Fenómeno**.

| Fenómeno | Resultado |
| --- | --- |
| Sin clima | La escena no usa el sistema de clima. |
| Normal | Nubes dispersas. |
| Nublado | Cielo cubierto y menos sol. |
| Lluvia | Cielo cubierto con lluvia. |
| Tormenta | Lluvia intensa y rayos. |

Los demás ajustes son Viento (0 a 40 m/s, inicial 3), Dirección del viento, Rachas y, con lluvia, Cantidad de lluvia y Color de gota. La lluvia se ve en Play: los techos la detienen y produce ondas en el agua. La luz horneada en lightmaps no cambia con el clima.

![Una tormenta en el Modo de juego.](/img/storm-es.png)

## Cambiar el clima durante la partida

```js
game.weather.set('storm', 10)                     // tormenta en 10 segundos
game.weather.set({ phenomenon: 'rain', windSpeed: 8 }, 5)
if (game.weather.rain > 0.5) game.log('Llueve con fuerza')
```

Los cambios afectan solo a la partida; no escriben en World Settings. Consulta [WeatherApi](../reference/api/weather.md).

## Agua y goteo

Al añadir [Water](../reference/nodes/water.md) se crea **Gotero (plano)**: agua quieta donde caen gotas. Océano, lago, estanque, río y charco están en el mismo menú. El gotero y el charco son láminas visuales en las que no se nada.

## Cámara en mano y Cámara ISO

El prefab First Person incluye un Camera Shake unido a su cámara, con distinta intensidad en reposo, al andar y al correr. Los prefabs que ya estaban en un proyecto no cambian.

**Cámara ISO** es un perfil de postproceso con aspecto de vídeo nocturno de móvil. Está en `Assets/Engine Data Source/Profiles`; al usarlo se crea una copia editable en el proyecto.
