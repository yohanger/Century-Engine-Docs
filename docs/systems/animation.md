---
title: "Animation and cinematics"
sidebar_position: 12
---

A clip describes values over time. Tracks identify a target and property; keys store time and value. A Timeline coordinates scene targets, while AnimationTree specializes mesh animation with states, parameters and blend resources. Widget animation applies to a resource's controls. Do not assume a clip in one domain can directly control every other domain.

| Common registered property | Value kind | Initial value |
| --- | --- | --- |
| `position` | vec3 | `[0,0,0]` |
| `rotation` | vec3 (degrees) | `[0,0,0]` |
| `scale` | vec3 | `[1,1,1]` |
| `visible` | bool | `true` |
| `active` | bool | `true` |

Available interpolation IDs include `inOut`, `linear`, `in`, `out`, `bezier`, `back`, `bounce`, `elastic` and `cut`. A cut holds then changes at the key. Property availability is resolved from the target's registered channels. The editor must not expose a property merely because a different node type supports it.

![Timeline of the example: the door position has two keys.](/img/timeline-en.png)

## Create a short narrative sequence

Create a Timeline and add the chosen scene target and property. Define an initial position and an end position on separate keys. Preview and confirm the result, then add a camera-related sequence only after the basic motion works. An Event may use the Timeline command with its wait option to sequence later narrative logic. A clip that is skipped or interrupted must not be interpreted as always reaching the intended end state.

During normal simulation, Timeline updates before game.update and physics; its baked-body hold is applied after game.lateUpdate. This ordering matters if multiple systems write the same target. See [execution order](../fundamentals/execution-order.md), [Timeline API](../reference/api/timeline.md) and [AnimationTree](../reference/nodes/animationtree.md).
