---
title: "Rendering and geometry optimization"
sidebar_position: 7
---

## Lighting and geometry

Century Radiance is the lighting library based on TypeScript and GLSL ES 3.00. Its consumer provides the WebGL2 context. Three.js owns rasterization and base physically based rendering. SkyMap describes sky phases, while Sky Light supplies ambient illumination. Reflection capture regions and lightmass importance volumes have distinct purposes; they are not physical colliders.

![Lighting panel of an outdoor scene.](/img/lighting-en.png)

## TriangHor and LOD

TriangHor is the geometry simplification authority. Its conservative mode supports incremental terrain reduction and compatible rigid triangulated meshes; its approximate mode uses an explicitly supplied simplification backend. It retains material groups and rejects unacceptable reductions rather than forcing a target percentage. Skinning and morph targets are excluded from the approximate path.

Century LOD selects representations from a hierarchy of spatial clusters. A cut avoids drawing both a parent and its descendants. The combined index buffer avoids creating a separate draw object for every cluster. The estimated screen-space error budget is 0.65 pixels by default, with immediate refinement and 20% degradation hysteresis. These estimates are not a guarantee of imperceptibility.

The initial CPU index budgets are 32 MiB per hierarchy and 64 MiB globally for hierarchy and draw indices. They are not limits on total RAM or VRAM. The original geometry and GPU attributes remain available. Incompatible materials, deformable geometry, lightmaps or rejected reductions may use original paths. There is no disk paging or independent rasterizer in this module.

## Diagnose before reducing

Differentiate a geometry bottleneck from shader, lighting, draw call or simulation costs. Compare the same scene and settings before and after a change. A percentage of triangle reduction does not guarantee a proportional FPS increase. No performance target for specific hardware is certified by this chapter.

See [Mesh3D](../reference/nodes/mesh.md), [Light](../reference/nodes/light.md) and [Terrain](../reference/nodes/terrain.md).

## Choose a render configuration

At project creation, select Forward+, Mobile, Compatibility or Retro. These names select configurations of the WebGL renderer; they are not independent graphics backends. Forward+ uses the high quality profile and advanced effects. Mobile uses the medium profile with ambient occlusion disabled. Compatibility starts from the classic configuration with most effects disabled. Retro uses Century PBR shading, Century Radiance lighting, LOD and static batches; a Retro project does not offer the other methods in its settings. A lower quality mode does not remove the need for collision or event processing.

Start with Compatibility when building a small narrative scene on limited hardware. Place a directional light to establish orientation, then add an omni or spot light only where the story requires a local pool of light. Select the light and inspect its energy, color and range (where applicable). Use a static object for fixed geometry and a movable object for gameplay motion. Do not use a reflection capture or a lightmass importance volume as a light source: these describe different lighting responsibilities.

The internal render scale is fixed, from 0.25 to 1.0. Temporal AA and dynamic resolution are removed; selecting a profile does not restore them. A target of 60 FPS is a controller objective, not a measured result. Compare the same camera, level, render scale and workload when profiling.
