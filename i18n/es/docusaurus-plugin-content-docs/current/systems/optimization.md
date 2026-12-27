---
title: "Diagnóstico de rendimiento"
sidebar_position: 14
---

Un límite de FPS no garantiza rendimiento. Un fotograma debe completarse en unos 16.7 ms para mantener 60 FPS; el presupuesto CPU/GPU depende de escena y hardware. Registra escena, cámara, renderer, resolución y ajustes antes de comparar mediciones.

| Ajuste | Significado |
| --- | --- |
| `frameRateLimit` | Límite de presentación entero 0–1000; 0 sin límite, inicial 60. |
| `physicsRate` | Frecuencia física fija, redondeada y acotada a 20–240 Hz; inicial 60. |
| `resScale` | Escala interna fija de render 0.25 a 1. |
| `renderLines` | Solo en Retro y al jugar: limita la escena a 720, 600, 480 o 360 líneas; 0 usa la resolución nativa. |
| `lightWater` | Agua con iluminación difusa y menos capas, para GPU modestas. Inicial: desactivado. |
| `targetFps` | Objetivo del controlador de rendimiento, no FPS medidos. |

Forward+, Mobile, Compatibility y Retro son preajustes de configuración WebGL, no APIs separadas ni promesas de plataformas verificadas. Mobile omite oclusión ambiental; Compatibility utiliza apariencia clásica sin AO, bloom ni profundidad de campo por defecto. TAA y resolución dinámica fueron retirados; sus campos normalizados permanecen false.

### Investigar un cuello de botella a la vez

Utiliza la misma cámara y escena guardada. Primero distingue complejidad CPU/física del coste de render; cambia temporalmente un ajuste. Bajar escala de render reduce trabajo de píxeles, no cantidad de cuerpos físicos. Utiliza simplificación y LOD en mallas rígidas densas compatibles; batching estático solo en decoración marcada y adecuada. Reducir triángulos no implica necesariamente reducir CPU o draw calls. Vuelve a medir en vez de afirmar un porcentaje esperado.

TriangHor posee la simplificación. Century LOD selecciona un corte jerárquico según error proyectado; su error es estimación, no prueba de diferencia imperceptible. Entradas deformables, incompatibles o fuera de presupuesto conservan sus rutas originales. Mantén la malla original y compara fidelidad visual.

En mundos mayores utiliza [streaming de escenas](streaming.md). Consulta [renderizado](rendering.md). No aumentes la tasa física como método general para resolver un cuello de botella gráfico.
