---
title: "Scene streaming"
sidebar_position: 15
---

![Scene Streaming in the Inspector. The other scene of the project is previewed in the distance.](/img/streaming-en.png)

Streaming loads spatial regions around the observer without making every region part of the active resident set. A chunk refers to an authored near scene and optionally a distant scene. Its bounding region is distinct from GPU geometry LOD and physical navigation chunks.

| Field | Default |
| --- | --- |
| `width`, `depth` | 128 each |
| `height` | 0 (vertical distance ignored) |
| `preload` | 80 |
| `distantRange` | 500 |
| `unloadMargin` | 30 |
| `unloadDelay` | 2 seconds |
| `parallel` | 1 (normalized 1–8) |

Distance is measured from the region bounds, not just its center. The distant range cannot be smaller than preload. A resident or pending chunk gains an unload margin; actual disposal waits for the unload delay. The queue favors nearer regions and detailed entries at equal distance. When the near representation is mounted, the far representation is hidden.

Streaming is disabled unless enabled explicitly. Self references are excluded, and export includes referenced streaming scenes transitively; a missing referenced scene produces an error. Closing the streamer aborts preparation and disposes mounted instances. This is a resource lifecycle policy, not a guarantee of zero loading stalls.

For a small interior game, start with one scene. Introduce streaming when a measured memory or loading problem justifies the additional resource boundaries. See [performance](optimization.md).
