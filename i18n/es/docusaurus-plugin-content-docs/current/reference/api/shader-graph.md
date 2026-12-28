---
title: "Shader Graph"
sidebar_position: 45
---

Shader Graph compila un grafo dirigido de datos a GLSL. Una entrada desconectada usa su valor en línea o el predeterminado. T representa una dimensión numérica genérica: la mayor dimensión conectada determina la operación. El grafo no tiene pins de ejecución. Usa Surface Output para canales de material, Post Processing Output para efectos de pantalla y Vertex Output opcional para desplazamiento.

Para crear un material de damero sencillo, conecta Checkerboard out a Surface Output albedo. El compilador realiza la conversión numérica compatible; usa Color y Lerp explícitamente cuando necesites dos colores definidos. No conectes nodos de textura exclusivos del fragmento a una salida de vértices.

![Grafo de shaders con un material de muestra y su vista previa.](/img/shader-graph-es.png)

## Catálogo de descriptores

| ID / Nombre | Entradas y valores iniciales | Salidas | Restricción |
| --- | --- | --- | --- |
| `sceneColor` / Scene Color | `uv:vec2=uv` | `rgba:vec4; rgb:vec3` | Solo postproceso |
| `reroute` / Reroute | `a:T=0` | `out:T` |  |
| `time` / Time | `—` | `out:float` |  |
| `uv` / UV | `—` | `out:vec2` |  |
| `position` / Position (m) | `—` | `out:vec3` |  |
| `worldPosition` / World Position | `—` | `out:vec3` |  |
| `normal` / Mapping Normal | `—` | `out:vec3` |  |
| `viewDir` / View Direction | `—` | `out:vec3` | Solo fragmento |
| `float` / Float | `—` | `out:float` |  |
| `vec2` / Vector 2 | `—` | `out:vec2` |  |
| `vec3` / Vector 3 | `—` | `out:vec3` |  |
| `color` / Color | `—` | `out:vec3` |  |
| `property` / Property | `—` | `out:float` | Salida dinámica de propiedad |
| `add` / Add | `a:T=0; b:T=0` | `out:T` |  |
| `sub` / Subtract | `a:T=0; b:T=0` | `out:T` |  |
| `mul` / Multiply | `a:T=0; b:T=1` | `out:T` |  |
| `div` / Divide | `a:T=0; b:T=1` | `out:T` |  |
| `pow` / Power | `a:T=0; b:T=2` | `out:T` |  |
| `min` / Minimum | `a:T=0; b:T=0` | `out:T` |  |
| `max` / Maximum | `a:T=0; b:T=0` | `out:T` |  |
| `mod` / Modulo | `a:T=0; b:T=1` | `out:T` |  |
| `abs` / Absolute | `a:T=0` | `out:T` |  |
| `sqrt` / Square Root | `a:T=0` | `out:T` |  |
| `floor` / Floor | `a:T=0` | `out:T` |  |
| `ceil` / Ceil | `a:T=0` | `out:T` |  |
| `fract` / Fraction | `a:T=0` | `out:T` |  |
| `sin` / Sine | `a:T=0` | `out:T` |  |
| `cos` / Cosine | `a:T=0` | `out:T` |  |
| `sign` / Sign | `a:T=0` | `out:T` |  |
| `negate` / Negate | `a:T=0` | `out:T` |  |
| `oneMinus` / One Minus | `a:T=0` | `out:T` |  |
| `saturate` / Saturate (0–1) | `a:T=0` | `out:T` |  |
| `clamp` / Clamp | `a:T=0; lo:float=0; hi:float=1` | `out:T` |  |
| `lerp` / Lerp | `a:T=0; b:T=1; t:float=0.5` | `out:T` |  |
| `step` / Step | `edge:float=0.5; x:T=0` | `out:T` |  |
| `smoothstep` / Smoothstep | `e0:float=0; e1:float=1; x:T=0.5` | `out:T` |  |
| `remap` / Remap | `x:float=0; a0:float=0; a1:float=1; b0:float=0; b1:float=1` | `out:float` |  |
| `dot` / Dot Product | `a:T=0; b:T=0` | `out:float` |  |
| `length` / Length | `a:T=0` | `out:float` |  |
| `distance` / Distance | `a:T=0; b:T=0` | `out:float` |  |
| `normalize` / Normalize | `a:T=1` | `out:T` |  |
| `cross` / Cross Product | `a:vec3=[1,0,0]; b:vec3=[0,1,0]` | `out:vec3` |  |
| `combine3` / Combine (Vec3) | `x:float=0; y:float=0; z:float=0` | `out:vec3` |  |
| `combine2` / Combine (Vec2) | `x:float=0; y:float=0` | `out:vec2` |  |
| `split` / Split | `a:vec4=[0,0,0,0]` | `x:float; y:float; z:float; w:float` |  |
| `noise` / Noise | `p:vec3=pos; scale:float=1` | `out:float` |  |
| `fbm` / Fractal Noise (FBM) | `p:vec3=pos; scale:float=1` | `out:float` |  |
| `checker` / Checkerboard | `uv:vec2=uv; scale:float=8` | `out:float` |  |
| `fresnel` / Fresnel | `power:float=2` | `out:float` | Solo fragmento |
| `tilingOffset` / Tiling and Offset | `uv:vec2=uv; tile:vec2=[1,1]; off:vec2=[0,0]` | `out:vec2` |  |
| `texture` / Sample Texture 2D | `uv:vec2=uv` | `rgba:vec4; rgb:vec3; a:float` | Solo fragmento |
| `triplanar` / Triplanar Texture | `size:float=2` | `rgba:vec4; rgb:vec3` | Solo fragmento |
| `packedOrm` / Packed ORM | `uv:vec2=uv` | `ao:float; roughness:float; metallic:float` | Solo fragmento |
| `triplanarNormal` / Triplanar Normal | `size:float=2; strength:float=1` | `out:vec3` | Solo fragmento |
| `surface` / Surface Output | `albedo:vec3; alpha:float; roughness:float; metallic:float; emissive:vec3; ao:float; normal:vec3` | `—` | Principal |
| `postOutput` / Post Processing Output | `color:vec3; alpha:float` | `—` | Principal de postproceso |
| `vertex` / Vertex Output | `offset:vec3=[0,0,0]` | `—` | Principal opcional |

Valores literales: Float v = 1; Vector 2 v = [0,0]; Vector 3 v = [0,0,0]; Color v = #ffffff. Property y las texturas seleccionan la propiedad de material mediante prop; las texturas requieren el tipo texture. Las entradas con uv o pos usan expresiones del motor en lugar de números literales. Consulta [renderizado](../../systems/rendering.md).
