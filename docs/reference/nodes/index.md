---
title: "Node reference"
sidebar_position: 1
---

Choose a node by responsibility, not by the shape of its editor icon. Compatibility records and specialized creation paths are distinguished from normal registered types.

## Structure

| Node | Base identifier | Purpose |
| --- | --- | --- |
| [Node](node.md) | `-` | Organizes logic, signals, scripts and children without a spatial transform. Use Node3D when the hierarchy needs a position in space. |
| [Node3D](node3d.md) | `node` | Groups objects under a shared local transform. A container does not create a mesh or a physics body by itself. |
| [Scene instance](sceneInstance.md) | `node3d` | Links another scene as a subtree. Edit linked content at its source; cyclic scene links are invalid. |
| [Spatial group](group.md) | `node3d` | Legacy spatial grouping preserved for existing scenes. Use Node3D for new spatial hierarchies, or editorial groups for organization. |
| [Marker](marker.md) | `node3d` | Scene anchor with a logical key, used for NPC points, routes and cameras. It has no geometry or collision in the game. |

## Physics

| Node | Base identifier | Purpose |
| --- | --- | --- |
| [StaticBody3D](staticbody3d.md) | `node3d` | Gives stationary geometry a physics body. Add a compatible CollisionShape3D. Forces do not move a static body as they do a rigid body. |
| [RigidBody3D](rigidbody3d.md) | `node3d` | Represents dynamic objects affected by mass, gravity and forces. Use compatible collision shapes; physics owns movement during play. |
| [CharacterBody3D](characterbody3d.md) | `node3d` | Represents controlled character motion, including velocity, slopes and steps. It needs compatible collision geometry and movement logic rather than free rigid-body simulation. |
| [Area3D](area3d.md) | `node3d` | Detects physical overlap with bodies and other areas through native signals. Configure monitoring and collision masks; attach a shape. Unlike Trigger, its authority is physics overlap. |
| [CollisionShape3D](collisionshape3d.md) | `node3d` | Defines the collision geometry of a body or Area3D without creating an independent body. A compatible physical parent is required; a triangular mesh is restricted to static bodies with a mesh source. |

## Geometry

| Node | Base identifier | Purpose |
| --- | --- | --- |
| [Primitive](primitive.md) | `node3d` | Legacy procedural geometry retained in existing scenes. For new objects use Mesh3D with a Mesh Filter instead of creating a Primitive node. |
| [Substract](subtract.md) | `node3d` | Defines a cutting region for constructive geometry. It requires intersecting compatible geometry; the cutter is not solid level geometry. |
| [Mesh Substract](meshSubtract.md) | `node3d` | Uses a mesh as a geometry cutter. Assign a valid source mesh and edit the source to change the cut. |
| [3D model](model.md) | `node3d` | Instantiates an imported 3D model resource. Assign a valid imported model. Use Mesh Filter for unified Mesh3D authoring where applicable. |
| [Mesh3D](mesh.md) | `node3d` | Represents editable 3D geometry using Mesh Filter, shared resources and materials. Choose a primitive or imported mesh; physics depends on collision configuration and body ownership. |
| [Road](road.md) | `node3d` | Creates a road surface from editable control points. Provide a valid path and adjust width and route in the road editor. |

## Rendering

| Node | Base identifier | Purpose |
| --- | --- | --- |
| [Light](light.md) | `node3d` | Illuminates the scene using direct light with configurable energy, shadows and effects. Range and mobility depend on the variant and renderer. Bake static lighting when the selected workflow requires it. |
| [SkyMap](skyMap.md) | `node3d` | Defines the sky and its environmental phases, including optional celestial synchronization. Sky Light is the separate ambient lighting source. |
| [Sky Light](skyLight.md) | `node3d` | Provides ambient illumination from a cubemap or SkyMap. Select its source and intensity; it does not replace direct lights or define the sky by itself. |
| [Sphere Reflection Capture](sphereReflectionCapture.md) | `node3d` | Defines a spherical reflection influence region. Configure bounds, blending and priority; quality depends on renderer support. |
| [Box Reflection Capture](boxReflectionCapture.md) | `node3d` | Defines a rectangular region of reflection influence, suitable for rooms. Configure bounds, blending and priority; it is not a physical collider. |
| [Lightmass Importance Volume](lightmassImportanceVolume.md) | `node3d` | Prioritizes a region during Lightmass construction. It affects lighting bake, does not emit light and does not obstruct movement. |
| [PostProcessVolume](postvolume.md) | `node3d` | Applies post-processing profiles with spatial influence and blending. Assign a profile and configure influence; effects depend on renderer support and the active view. |
| [Decal](decal.md) | `node3d` | Projects a texture onto scene surfaces for marks or details. Requires a texture and compatible receiving geometry; it is not an independent physical surface. |
| [3D text](text.md) | `node3d` | Displays configurable text in the 3D world. Set its content and appearance; screen-space interface text belongs to the UI system. |
| [Sprite3D](sprite3d.md) | `node3d` | Displays a flat image or pixel canvas in the 3D world. Configure texture, canvas and orientation; it is not volumetric geometry. |
| [VFX 3D](vfx.md) | `node3d` | Emits configurable 3D visual effects. Assign the effect resource and parameters and control runtime activation; it is not a solid physical volume. |

## Gameplay

| Node | Base identifier | Purpose |
| --- | --- | --- |
| [Spawn](spawn.md) | `node3d` | Represents a spawn location consumed by a corresponding spawn system, not a character controller. The node is retained for reading existing projects; it is not offered for new creation. |
| [Camera](camera.md) | `node3d` | Defines a scene viewpoint and projection for gameplay or cinematics. The camera system selects the active camera; a camera alone does not move a character. |
| [Camera Shake Base](cameraShake.md) | `node3d` | Configures camera shake and its spatial influence. Requires a camera and an applicable activation or effect flow; it does not replace the camera. |
| [Trigger](trigger.md) | `node3d` | Runs configured actions when spatial conditions such as entering, leaving or looking are met. Configure its region, conditions and actions; it is gameplay-oriented rather than an Area3D sensor. |
| [Navigation](navigation.md) | `node3d` | Bakes walkable samples and paths within a bounded region. Requires appropriate collision geometry or terrain. Rebake when inputs change; the green preview is a sampled NavGrid, not an exact continuous mesh. |
| [Event](event.md) | `node3d` | Defines a gameplay entity with pages, graphics, conditions and commands. Set page conditions and execution triggers; the graphic alone does not execute an event. |
| [Gameplay Object](gameplayObject.md) | `node3d` | Represents an interactable object associated with configured data records. Select the corresponding record and interaction configuration; this is not a generic rendering or physics node. |
| [Critter cluster](critters.md) | `node3d` | Distributes small visual animals with configurable movement and distribution. It does not replace a general CharacterBody3D controller. |
| [NPC](npc.md) | `node3d` | Links a Database record with a scene body, its points and its battler. It is an agent controller, not the visible character: assign the body it drives. |
| [Smart Object](smartObject.md) | `node3d` | World object that advertises interaction slots to agents. The runtime grants the reservations. |

## Animation

| Node | Base identifier | Purpose |
| --- | --- | --- |
| [AnimationTree](animationtree.md) | `mesh` | Specializes Mesh3D to control animation using state graphs and blend resources. Assign compatible mesh, clips and AnimationTree resource; transitions require configured parameters. |

## Environment

| Node | Base identifier | Purpose |
| --- | --- | --- |
| [Water](water.md) | `node3d` | Represents water surfaces: dripping plane, ocean, lake, pond, river or puddle. Set the shape and water parameters; a surface is not a bounded FluidContainer3D vessel. |
| [Fluid container](fluidcontainer3d.md) | `node3d` | Represents a vessel and its liquid content. Set vessel dimensions and fill volume; intended for bounded liquid rather than oceans or terrain water. |
| [Terrain](terrain.md) | `node` | Creates and edits relief through terrain tools. The node provides hierarchy identity; its renderer is owned by the terrain authority. Respect terrain resolution and piece boundaries. |
| [Nature](nature.md) | `node3d` | Places individual procedural vegetation or rocks. Choose a built-in variant and configure wind or shadows as supported. Distinct from foliage painted on terrain. |
| [Cloud](cloud.md) | `node3d` | Draws one volumetric cloud sky moved by the shared scene wind, with lightning only during storms. It is drawn over SkyMap and does not replace it; the position of the node has no effect. |

## Audio

| Node | Base identifier | Purpose |
| --- | --- | --- |
| [Audio source](audio.md) | `node3d` | Plays audio clips through spatial or non-spatial UI sources. Assign a valid clip and playback settings; distance attenuation applies to the spatial variant. |

## UI

| Node | Base identifier | Purpose |
| --- | --- | --- |
| [Canvas (Sprite2D)](canvas.md) | `node3d` | Presents an interface with a reference resolution and presentation order. Configure UI content and presentation; it is neither a physical mesh nor a gameplay trigger. |
| [Widget](widget.md) | `node3d` | Presents one or more reusable Widget resources in screen or world space. Add an entry with a .widget resource and configure camera, presentation space and input. |
| [Sprite2D](sprite2d.md) | `node3d` | Displays a screen-space image or editable pixel canvas. Supply a texture or canvas content; use Sprite3D for an image in the world. |

## Network

| Node | Base identifier | Purpose |
| --- | --- | --- |
| [Network Spawner](networkSpawner.md) | `node3d` | Declares which prefabs can be replicated and the instance limit of the target container. |
| [Network Synchronizer](networkSynchronizer.md) | `node3d` | Declares the replicated fields of its root object through a ReplicationConfig resource. |
