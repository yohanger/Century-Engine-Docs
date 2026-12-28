---
title: "Streaming de escenas"
sidebar_position: 15
---

![Streaming de escenas en el Inspector. La otra escena del proyecto se previsualiza a lo lejos.](/img/streaming-es.png)

Streaming carga regiones espaciales alrededor del observador sin mantener todas las regiones residentes. Un chunk refiere una escena cercana y opcionalmente una distante. Su región de límites es distinta del LOD geométrico GPU y de los chunks de navegación física.

| Campo | Valor inicial |
| --- | --- |
| `width`, `depth` | 128 cada uno |
| `height` | 0 (ignora distancia vertical) |
| `preload` | 80 |
| `distantRange` | 500 |
| `unloadMargin` | 30 |
| `unloadDelay` | 2 segundos |
| `parallel` | 1 (normalizado 1–8) |

La distancia se mide desde los límites, no solo desde el centro. El alcance distante no puede ser menor que preload. Un chunk residente o pendiente obtiene margen de descarga; la liberación espera el retardo. La cola favorece regiones más próximas y detalle a igual distancia. Al montar representación cercana se oculta la distante.

Streaming está desactivado salvo habilitación explícita. Se excluyen autorreferencias, y export incluye escenas referenciadas transitivamente; una escena ausente produce error. Cerrar el streamer aborta preparación y libera instancias montadas. Es una política de ciclo de vida de recursos, no garantía de ausencia de pausas de carga.

Para un juego interior pequeño, comienza con una sola escena. Introduce streaming cuando un problema medido de memoria o carga justifique límites de recursos adicionales. Consulta [rendimiento](optimization.md).
