---
title: "JavaScript scripting"
sidebar_position: 5
---

## Scripts and handles

Game scripting uses the public `game` facade and node handles. A node handle identifies a mounted object in a session; it is not a permanent serialized object. Check `is_valid()` before using retained references after scene changes. Node handles expose local `position`, rotation in degrees, and read-only world position and forward direction. The local forward direction is negative Z.

![Code window with the example script.](/img/script-editor-en.png)

Node scripts recognize `_enter_tree`, `_ready`, `_process`, `_physics_process` and `_exit_tree`. See [execution order](../fundamentals/execution-order.md) for their timing. Scripts may expose named methods with `node.expose(name, fn)`, declare signals with `node.define_signal(name)`, and emit them with `node.emit_signal(name, ...args)`. Duplicate or reserved names are rejected rather than silently overwritten.

## Game facade: selected signatures

| Signature | Purpose |
| --- | --- |
| `game.switch(x)`, `game.setSwitch(x, v = true)` | Read and set a switch. |
| `game.variable(x)`, `game.setVariable(x, v)` | Read and set a variable. |
| `game.selfSwitch(ch, ev)`, `game.setSelfSwitch(ch, v, ev)` | Event-associated switch. |
| `game.say(text, speaker = '', pos = 'bottom', opts = {})` | Request dialogue presentation. |
| `game.choose(options, cancel = -1, prompt = '', opts = {})` | Request choice presentation. |
| `game.wait(seconds = 1)` | Wait using the host timer; nonpositive waits yield to a following frame. |
| `game.node(name)` | Obtain node handle when available. |
| `game.get_nodes_in_group(name)` | Query group membership. |
| `game.call_group(name, method, ...args)` | Invoke exposed methods on a group. |
| `game.on(name, fn)`, `game.once(name, fn)` | Subscribe; return a disposer. |
| `game.emit(name, data, options)` | Emit through the signal authority. |
| `game.waitFor(name, timeout = 0, options = {})` | Await signal data; undefined if not received. |
| `game.goScene(scene, options = {})` | Request scene transition. |
| `game.control(mode = 'free', target = null)` | Configure control policy. |

Dialogue and choices use presentation resources; simultaneous requests may be rejected. A choice list must be nonempty. The `game` facade delegates world operations to the current host.

Other parts of the facade: [`game.weather`](../reference/api/weather.md), [`game.messages`](../reference/api/messages.md), [`game.phone`](../reference/api/phone.md), [`game.pc`](../reference/api/pc.md), [`game.truitch`](../reference/api/truitch.md), [`game.battle`](../reference/api/database-battle.md), [`game.ai`](../reference/api/ai.md) and [`game.network`](../reference/api/network.md).

## Handle capabilities

Common methods include `get_class()`, `is_class(type)`, `get_node(path)`, `call(name, ...args)`, `connect(name, receiver, method)` and `disconnect(name, receiver, method)`. Additional properties depend on registered node types. CharacterBody3D exposes controlled velocity and contact information; RigidBody3D exposes velocity, mass, `push(impulse, at)` and `applyForce(force, at)`; Area3D exposes `overlaps()`.

## Runtime integration

For engine integrators, `engine/runtime/index.js` exposes SceneGraph, GameRuntime, play state, save and package operations, UiRoot and openGame. This entry point is distinct from the gameplay scripting facade. Do not treat internal implementation methods as user-facing script contracts.

This chapter covers selected signatures inspected in the source. Nested APIs, per-node script properties, return contracts and runtime examples still require full review.

- [Declared API signatures](../reference/api/index.md)
