---
title: "Resource-dependent operations"
sidebar_position: 2
---

The Widget consumer resolves these descriptors against the selected resource, its graph signatures and referenced resources. Unlike static operations, their concrete pins cannot be enumerated without an authored resource.

| Family | Identity and responsibility |
| --- | --- |
| `widget.resourceLiteral` | Resource identity of self or referenced resource. |
| `widget.reference`, `widget.event` | Actual control identity and compatible typed event. |
| `event.lifecycle`, `event.variableChanged`, `event.signal`, `network.event` | Lifecycle event or signal name. |
| `variable.get`, `variable.set` | Resource variable identity and declared type. |
| `animation.reference`, `animation.play`, `animation.pause`, `animation.stop`, `animation.seek`, `animation.isPlaying` | Bound animation identity. |
| `function.entry`, `function.return`, `function.call` | Graph signature and parameter identity. |
| `local.get`, `local.set` | Function-local identity. |
| `instance.control`, `instance.call` | Referenced resource and instance; cross-instance calls require public functions. |
| `graph.reroute`, `graph.rerouteExec` | Data or execution rerouting. |
| `event.bind`, `event.unbind` | Compatible event ports and non-pure void function. |

Lifecycle events: `initialized`, `preConstruct` (designTime: boolean), `construct`, `destruct`, `destroy`, `tick` (dt: number), `variableChanged` (name: string, value: json), `interfaceCommand` (command: string, value: json), `animationStarted` and `animationFinished` (name: string). Signal events receive a JSON payload and can be global or directed.

Resource changes can invalidate a descriptor. Validate a graph against its actual resource, not against a hypothetical catalog of all possible resource identities.

Return to the [operation index](index.md).
