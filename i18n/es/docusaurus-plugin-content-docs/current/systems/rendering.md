---
title: "Renderizado y optimización geométrica"
sidebar_position: 7
---

## Iluminación y geometría

Century Radiance es la biblioteca de iluminación basada en TypeScript y GLSL ES 3.00. Su consumidor proporciona el contexto WebGL2. Three.js conserva la rasterización y el renderizado físicamente basado fundamental. SkyMap describe fases del cielo, mientras que Sky Light proporciona iluminación ambiental. Las regiones de captura de reflexión y los volúmenes de importancia Lightmass tienen propósitos distintos; no son colisionadores físicos.

![Panel Iluminación de una escena exterior.](/img/lighting-es.png)

## TriangHor y LOD

TriangHor es la autoridad de simplificación geométrica. Su modo conservador admite reducción incremental de terreno y mallas trianguladas rígidas compatibles; el modo aproximado utiliza un backend de simplificación suministrado explícitamente. Conserva grupos de materiales y rechaza reducciones inaceptables en vez de forzar un porcentaje objetivo. Skinning y morph targets quedan fuera de la ruta aproximada.

Century LOD selecciona representaciones de una jerarquía de clusters espaciales. Un corte evita dibujar simultáneamente un padre y sus descendientes. El índice combinado evita crear un objeto de dibujo por cluster. El presupuesto de error estimado en pantalla es 0,65 píxeles por defecto, con refinamiento inmediato e histéresis de degradación del 20 %. Estas estimaciones no garantizan imperceptibilidad.

Los presupuestos iniciales de índices CPU son 32 MiB por jerarquía y 64 MiB globales para índices jerárquicos y de dibujo. No son límites de RAM o VRAM total. Se conservan geometría original y atributos GPU. Materiales incompatibles, geometría deformable, lightmaps o reducciones rechazadas pueden utilizar rutas originales. Este módulo no ofrece paginación desde disco ni rasterizador independiente.

## Diagnosticar antes de reducir

Distingue un cuello de botella geométrico del coste de shaders, iluminación, llamadas de dibujo o simulación. Compara la misma escena y configuración antes y después del cambio. Un porcentaje de reducción de triángulos no garantiza un aumento proporcional de FPS. Este capítulo no certifica objetivos de rendimiento para hardware concreto.

Consulta [Mesh3D](../reference/nodes/mesh.md), [Light](../reference/nodes/light.md) y [Terrain](../reference/nodes/terrain.md).

## Elegir una configuración de renderizado

Al crear un proyecto, selecciona Forward+, Mobile, Compatibility o Retro. Estos nombres seleccionan configuraciones del renderizador WebGL; no son backends gráficos independientes. Forward+ usa el perfil alto y efectos avanzados. Mobile usa el perfil medio con oclusión ambiental desactivada. Compatibility parte de la configuración clásica, con la mayoría de efectos desactivados. Retro utiliza sombreado Century PBR, iluminación Century Radiance, LOD y lotes estáticos; un proyecto Retro no ofrece los demás métodos en sus ajustes. Reducir la calidad gráfica no elimina el procesamiento de colisiones o Events.

Comienza con Compatibility si construyes una escena narrativa pequeña en un equipo limitado. Coloca una luz direccional para orientar el escenario y añade una luz omni o spot solo donde la narrativa necesite iluminación local. Selecciona la luz e inspecciona energía, color y alcance cuando corresponda. Emplea objetos estáticos para geometría fija y objetos movibles para el movimiento de gameplay. No uses una captura de reflexión ni un volumen Lightmass Importance como fuente de luz: tienen otras responsabilidades.

La escala interna de renderizado es fija, entre 0.25 y 1.0. TAA y resolución dinámica fueron retirados; elegir un perfil no los restaura. Los 60 FPS son un objetivo del controlador, no un resultado medido. Compara la misma cámara, nivel, escala de renderizado y carga de trabajo al diagnosticar rendimiento.
