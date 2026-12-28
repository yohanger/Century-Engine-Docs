---
title: "Execution order and lifecycle"
sidebar_position: 3
---

## Why execution order matters

Imagine a door that opens after a conversation. An event changes game state, but the door may also have an animation, collision shape and script. Knowing which system runs first helps you understand when the new state becomes available and prevents several systems from trying to control the same property without regard for their responsibilities.

Century distinguishes the scene lifecycle, frame-based gameplay updates and fixed physics intervals. These are not interchangeable: a frame may contain zero, one or several physics steps. The order described below is observed in the inspected source revision; it does not make every internal call a stable public API.

## Preparing the game session

During initialization, after the relevant services have been prepared, Play loads scripts whose execution mode is not `node`. It reconciles Events pages before activating node lifecycle processing: pages and their bodies must exist before initialization callbacks. Initialization fails explicitly if this reconciliation cannot stabilize.

Play then attaches the node script runtime and the activation predicate to the lifecycle, marks scene signals available and starts that lifecycle. Audio sources are reset for autoplay after node script methods have been published and connected. If the session remains active, Play emits `start` followed by `scene`, awaiting each emission and checking for a stop request. It reconciles pages again after these callbacks. This describes that portion of `_start`, not the engine's entire startup sequence.

## Node lifecycle

A node stored in a project is not necessarily an active node. Lifecycle processing uses the representation already mounted by `SceneGraph`, the validated tree and effective activation. During editing, lifecycle processing remains inactive.

When the lifecycle starts or synchronizes, it identifies mounted, active nodes. Parents precede their descendants in traversal order. Before the first entry signals are emitted, scripts for all new nodes are prepared. This allows persistent `tree_entered` connections to be established before the first emission.

![The example script in the Code window. The side list shows its lifecycle callbacks, such as _ready and _process.](/img/script-editor-en.png)

1. Prepare scripts for new nodes.
2. Synchronize `tree_entered` connections.
3. Run `_enter_tree` and emit `tree_entered` for each new node, with parents before descendants.
4. Synchronize remaining connections, including methods published during entry.
5. Run `_ready` and emit `ready` immediately after the callback, with descendants before parents, when a new readiness notification is required.
6. Rebuild periodic processing registries and retry connections without emitting `ready` again.

### Choosing a callback

| Callback | Responsibility and timing |
| --- | --- |
| `_enter_tree` | Entry into the active tree. A parent may enter before its children. |
| `_ready` | Preparation after entry. Descendants become ready before parents. |
| `_process` | Periodic node work during the simulation step associated with a frame. |
| `_physics_process` | Periodic work within each fixed physics interval, before Jolt's step. |
| `_exit_tree` | Exit from the tree, while the script still participates in the exit lifecycle. |

These callbacks are recognized by `NodeScriptRuntime`. Processing registries contain only nodes with corresponding native work or script callbacks. They are not rebuilt every frame. Processing is skipped when the lifecycle is inactive or the supplied interval is non-finite or negative. If synchronization changes the dispatch version during traversal, that traversal stops; do not assume all remaining callbacks will run in the same dispatch.

### Reparenting and exit

A change in parent, object identity, type or script list can cause exit and re-entry. When a parent changes, its subtree also becomes affected. Exit follows the reverse of entry traversal. The lifecycle runs the exit callback, emits `tree_exiting`, removes logical membership and emits `tree_exited` before completing script teardown.

A change only in the hierarchy of a retained object does not necessarily clear its readiness marker; therefore, `_ready` is not a universal reparenting notification. Actual removal or changes in object identity, type or script list invalidate readiness according to the applicable synchronization branch. At session end, nodes are traversed in reverse order and entry, readiness and processing registries are cleared.

## Frame execution order

The viewport callback invokes `GameRuntime.frame(dt)` when stopping is not in progress and no frame failure is recorded. `dt` is the interval supplied to that call. If Play is inactive, it returns without simulating. During scene transition, physics restoration or initialization before scene signals are available, ordinary processing is skipped.

![The example running in Play Mode. The sequence below runs for each of these frames.](/img/play-mode-en.png)

The frame first restores the visual camera-shake offset so gameplay systems read the unperturbed pose. It updates the camera aspect ratio, synchronizes the input document and focus when applicable, processes input and synchronizes widget owners and the UI when a game session exists.

### Simulation and fixed physics steps

In the ordinary path, simulation advances when the game is not paused, the UI does not request a simulation pause and physics restoration is not in progress. Manual stepping is an explicit exception to the ordinary condition. Film mode has its own fixed 60 Hz path; it is not the same as the normal game physics configuration.

The normal path caps the frame interval at 0.05 seconds and accumulates time to execute an integer number of physics intervals. The duration `fdt` comes from the physics configuration. The accumulator keeps the remainder for the next frame and computes an interpolation factor clamped between zero and one. Manual stepping uses a 1/60-second interval.

For example, with a 1/60-second physics interval, a frame of approximately 1/120 seconds may produce no physics steps; one of approximately 1/30 seconds may produce two, depending on the accumulated remainder. These are illustrations of accumulator behavior, not performance measurements.

Within `_simStep`, the observed sequence is:

| Phase | Call order and responsibility |
| --- | --- |
| Preparation | Timers, Timeline, Timeline brush synchronization, `game.update`, periodic node processing. |
| Logical presentation | Progressive dialogue text and level-title updates when present. |
| Physics (0..n times) | Fluid pose/displacement synchronization, water step when applicable, `game.fixedUpdate`, node physics processing, motion sample preparation, Events velocity, Jolt step and sample/jump resolution. |
| Systems | Profiles, lights, animation and Navigation synchronization. |
| Events and input | Events update and input triggers. |
| World | Body updates, periodic water surface publication where applicable, liquid rendering updates, water effects and sensing. |
| End of step | `game.lateUpdate` and preservation of Timeline's final control over baked bodies. |

Fluids are updated before physics consumers in the same step; contributions requested during `fixedUpdate` apply in the following step according to the implementation comment. Jolt is requested once per fixed interval, even when no character is controlled, if a physics world exists.

### After simulation

The frame performs additional work outside `_simStep`: film callback when present, camera, audio, profile volumes, interaction, indicators, held actions, world-space widgets, LOD and streaming updates when their interval is reached. Visual camera shake is applied after these systems, and script resources are captured at the end. Pausing simulation does not suppress all frame work. Individual consumers may apply their own update conditions.

## Gameplay and scripting considerations

- Use periodic callbacks only for responsibilities that actually require periodic updates. Do not assume that a physics step equals a rendered frame.
- Do not treat visual presentation order as proof that game logic has already been updated.
- Distinguish Timeline control of baked bodies from the general physics update.
- Do not infer the internal priority of two Events operations solely from the position of `_events` within the frame. That priority depends on its scheduler and the relevant triggers.

## Failure and shutdown

If `frame` throws, the viewport wrapper records the failure and requests Play shutdown. If recovery fails, the error remains recorded. When Play ends, streaming closes, node lifecycle processing stops before session references are invalidated, runtime representations are cleared, outputs are closed, input listeners are removed and Timeline, cameras and animation are reset. Game executions are then cancelled, physics, water and audio resources are finalized, and presentation and imported resources are cleaned up. Full teardown and error paths must be checked against all consumers before claiming recovery guarantees.
