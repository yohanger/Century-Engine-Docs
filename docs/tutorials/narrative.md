---
title: "Your first narrative game"
sidebar_position: 2
---

The downloadable project contains an original small first-person game and all authored resources needed by the exercise. It is separate from the built-in First Person template: its compact Player.js is included for studying the public API. Century supplies native dialogue, physics, input and execution.

[Download the English project](/downloads/First-Narrative-1.0.0-EN.lfproj).

![The example room from above: note on the left table, key on the right table, door and exit marker.](/img/room-plan-en.png)

## 1. Open the project

From the Editor use File > Open Project (.lfproj) or Ctrl+O. Select the downloaded file, open Room and inspect the Scene tree. The player is a CharacterBody3D with a capsule, camera and HUD node. Floor and walls have a StaticBody3D parent, box collider and Mesh3D child. The scene World Settings points to Room.gamemanager. Save a working copy before editing.

Press F5 to enter Play. WASD moves, mouse turns the view, E interacts, F6 saves slot 1 and F7 loads it. These keys belong to Input Map, not hard-coded editor shortcuts. Click the game view when pointer lock requires focus.

## 2. Understand the scene and state

Walk to the left table and interact with note-event. Before taking the brass key, try door-event at the north opening. The first page shows a locked message. Interact with key-event near the right table: it adds item 1 and sets Self Switch A. Its second page requires A and does not award the item again. The final eligible page takes precedence.

Database contains three logical switches: note read, exit unlocked and exercise complete. Inventory holds the key. The key is not consumed when the door opens. The scene marker and text are presentation, not proof of progress.

## 3. Open the door and inspect Timeline

Page 2 of door-event requires item 1. It plays Open door for one second, waits, sets switch 2 and displays the success message. The Timeline animates door-panel position from [0,1.05,0] to [0,3.85,0] in its parent space. It does not move the StaticBody3D. Player.js reconciles the authored door state against switch 2, sets the panel to the absolute final position and disables door-shape. This is deliberate: the logical state, visible state and collision must agree after a load. Page 3 is conditioned on switch 2 and does not replay the animation.

The green marker is past the door. Interact with exit-event to finish.

## 4. Follow a signal into Blueprint

Open Assets/UI/Status.widget. The HUD contains a CanvasPanel, a status TextBlock and the control legend. In its Event Graph, event.signal listens for tutorial.status. Connect data to convert.string value; connect result to widget.set:text:string value. A widget.reference pointing to status supplies target. Connect then to in for execution. Events emit status messages; Player.js also reconciles the status after loading. The graph changes presentation only.

The original Chime.wav is a short synthesized PCM sound played by the key event. No external assets or private engine code are distributed in this project.

![Blueprint of the Status widget in the example.](/img/widget-blueprint-en.png)

## 5. Validate and export

Save before taking the key, take it, unlock the door and load the earlier slot. The key must return, the door close and block the passage again, and the HUD report the restored objective. Repeat with a checkpoint after opening. Follow [game export](../distribution/game.md) and [test your game](validation.md).

The provided files passed static archive, resource reference, graph connection and JavaScript syntax checks, including negative cases. They have not been opened or played in Century in the documentation preparation environment. Native import, physical behavior, UI and exported execution require runtime QA before publication.
