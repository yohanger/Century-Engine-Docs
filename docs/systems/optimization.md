---
title: "Performance diagnosis"
sidebar_position: 14
---

A frame-rate cap is not a performance guarantee. A frame must finish within about 16.7 ms to sustain 60 FPS; the available CPU and GPU budget depends on the scene and hardware. Record scene, camera, renderer, resolution and settings before comparing measurements.

| Setting | Meaning |
| --- | --- |
| `frameRateLimit` | Presentation limit, integer 0–1000; 0 is unlimited, default 60. |
| `physicsRate` | Fixed physics frequency, rounded and clamped to 20–240 Hz; default 60. |
| `resScale` | Fixed internal render scale from 0.25 to 1. |
| `renderLines` | Retro only, while playing: limits the scene to 720, 600, 480 or 360 lines; 0 uses the native resolution. |
| `lightWater` | Water with diffuse lighting and fewer layers, for modest GPUs. Default: off. |
| `targetFps` | Performance-controller goal, not a measured frame rate. |

Forward+, Mobile, Compatibility and Retro are presets of the WebGL rendering configuration, not separate APIs or verified platform promises. Mobile omits ambient occlusion; Compatibility defaults to the classic look without AO, bloom or depth of field. TAA and dynamic resolution are removed; the normalized fields remain false.

### Investigate one bottleneck at a time

Use the same camera and saved scene. First compare CPU/physics complexity with render cost; temporarily vary a single setting. A lower render scale reduces pixel work, not the number of physics bodies. Use geometry simplification and LOD for suitable dense rigid meshes; use static batching only for appropriate marked decoration. A reduction in triangles is not necessarily a reduction in CPU or draw-call cost. Measure again rather than asserting an expected percentage.

TriangHor owns simplification. Century LOD selects a hierarchy cut based on projected error; its error is an estimate rather than proof of imperceptible differences. Unsupported deformable, incompatible and out-of-budget inputs retain original routes. Keep the original mesh and compare visual fidelity.

For larger worlds, use [scene streaming](streaming.md). Consult [rendering](rendering.md). Do not increase physics frequency as a general method of fixing a graphics bottleneck.
