---
title: "Shader Graph"
sidebar_position: 45
---

Shader Graph compiles a directed data graph into GLSL. A disconnected input uses its inline value, or the descriptor default. T represents a generic numeric dimension: the greatest connected input dimension determines the operation. The graph has no execution pins. Use a Surface Output for material channels, a Post Processing Output for screen effects and the optional Vertex Output for displacement.

To create a simple checker material, connect Checkerboard out to Surface Output albedo. The compiler performs the compatible numeric conversion; choose explicit Color and Lerp when two authored colors are needed. Do not connect fragment-only texture nodes to a vertex output.

![Shader Graph with a sample material graph and its preview.](/img/shader-graph-en.png)

## Descriptor catalog

| ID / Name | Inputs and defaults | Outputs | Restriction |
| --- | --- | --- | --- |
| `sceneColor` / Scene Color | `uv:vec2=uv` | `rgba:vec4; rgb:vec3` | Post only |
| `reroute` / Reroute | `a:T=0` | `out:T` |  |
| `time` / Time | `—` | `out:float` |  |
| `uv` / UV | `—` | `out:vec2` |  |
| `position` / Position (m) | `—` | `out:vec3` |  |
| `worldPosition` / World Position | `—` | `out:vec3` |  |
| `normal` / Mapping Normal | `—` | `out:vec3` |  |
| `viewDir` / View Direction | `—` | `out:vec3` | Fragment only |
| `float` / Float | `—` | `out:float` |  |
| `vec2` / Vector 2 | `—` | `out:vec2` |  |
| `vec3` / Vector 3 | `—` | `out:vec3` |  |
| `color` / Color | `—` | `out:vec3` |  |
| `property` / Property | `—` | `out:float` | Dynamic property output |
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
| `fresnel` / Fresnel | `power:float=2` | `out:float` | Fragment only |
| `tilingOffset` / Tiling and Offset | `uv:vec2=uv; tile:vec2=[1,1]; off:vec2=[0,0]` | `out:vec2` |  |
| `texture` / Sample Texture 2D | `uv:vec2=uv` | `rgba:vec4; rgb:vec3; a:float` | Fragment only |
| `triplanar` / Triplanar Texture | `size:float=2` | `rgba:vec4; rgb:vec3` | Fragment only |
| `packedOrm` / Packed ORM | `uv:vec2=uv` | `ao:float; roughness:float; metallic:float` | Fragment only |
| `triplanarNormal` / Triplanar Normal | `size:float=2; strength:float=1` | `out:vec3` | Fragment only |
| `surface` / Surface Output | `albedo:vec3; alpha:float; roughness:float; metallic:float; emissive:vec3; ao:float; normal:vec3` | `—` | Master |
| `postOutput` / Post Processing Output | `color:vec3; alpha:float` | `—` | Post only; master |
| `vertex` / Vertex Output | `offset:vec3=[0,0,0]` | `—` | Optional master |

Literal defaults: Float v = 1; Vector 2 v = [0,0]; Vector 3 v = [0,0,0]; Color v = #ffffff. Property and texture descriptors select the material property with prop; a texture property has the texture kind. Inputs with uv or pos defaults use engine expressions rather than literal numbers. See [rendering](../../systems/rendering.md).
