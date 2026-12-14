---
title: "Fachada Game"
sidebar_position: 2
---

Las declaraciones son la autoridad de tipos del editor. Ref resuelve nombres o IDs numéricos; ResourceRef utiliza nombres/IDs textuales. Vec3 es una terna numérica. La fachada delega operaciones al host, por lo que los retornos declarados no garantizan disponibilidad en todo contexto. Las sobrecargas de on incluyen start, scene, update, fixedUpdate y lateUpdate. La fachada inspeccionada no expone idénticamente todos los miembros declarados históricamente: water está declarado pero no se localizó en el retorno de _buildApi inspeccionado. No dependas de ese miembro sin reconciliación adicional.

## Firmas declaradas

```ts
switch(x: Ref<'switches'>): boolean
setSwitch(x: Ref<'switches'>, value?: boolean): void
variable(x: Ref<'variables'>): any
setVariable(x: Ref<'variables'>, value: any): void
readonly variables: VariablesApi
once(name: string, fn: (data?: any) => void | Promise<void>): () => void
emit(name: string, data?: any, options?: { target?: string }): Promise<void>
onWidgetSignal(instanceId: string, name: string, fn: (data?: any) => void | Promise<void>): () => void
waitFor(name: string, timeout?: number, options?: { target?: string }): Promise<any>
readonly save: SaveApi
selfSwitch(ch: 'A' | 'B' | 'C' | 'D', ev?: NodeLike): boolean
setSelfSwitch(ch: 'A' | 'B' | 'C' | 'D', value?: boolean, ev?: NodeLike): void
state: Record<string, any>
ownResource<T extends { dispose(): void }>(resource: T): T
releaseResource(resource: { dispose(): void }): boolean
say(text: string, speaker?: string, position?: 'bottom' | 'center' | 'top', opts?: { key?: Ref<'texts'>; voice?: Ref<'clips'>; advance?: boolean; group?: Ref<'groups'>; widget?: ResourceRef<'uis'> } & DialogAnim): Promise<void>
lang: string
readonly languages: { code: string; name: string }[]
setLanguage(code: Ref<'languages'>): boolean
t(key: Ref<'texts'>, fallback?: string): string
choose(options: string[], cancel?: number, prompt?: string, opts?: DialogAnim & { widget?: ResourceRef<'uis'> }): Promise<number>
wait(seconds?: number): Promise<void>
fade(direction?: 'out' | 'in', seconds?: number, color?: string): Promise<void>
caption(text: string, seconds?: number, position?: 'bottom' | 'center' | 'top', opts?: DialogAnim): Promise<void>
showLevelName(text?: string, opts?: { position?: 'bottom-right' | 'bottom-left' | 'top-right' | 'top-left' | 'center'; delay?: number; fadeIn?: number; hold?: number; fadeOut?: number }): void
letterbox(percent?: number): void
readonly party: Party
readonly db: Record<string, any>
common(x: Ref<'commonEvents'>, options?: {signal?: AbortSignal}): Promise<void>
teleport(target: NodeLike, position: Vec3, options?: { yaw?: number }): boolean
teleportTo(target: NodeLike, destination: NodeLike, options?: { yaw?: number }): boolean
control(mode?: 'free' | 'locked' | 'frozen' | 'face' | boolean, target?: string | NodeHandle): boolean
readonly interaction: { open(options: InteractionOptions): Interaction }
raycast(origin: Vec3, direction: Vec3, maxDistance?: number, opts?: RayOptions): Hit | null
sensor(opts: SensorOptions): Sensor
node(name: NodeLike): NodeHandle | undefined
readonly prefabs: RuntimePrefabsApi
readonly scenes: RuntimeScenesApi
dontDestroyOnLoad(name: string, enabled?: boolean): boolean
readonly profile: ProfileApi
readonly input: InputApi
readonly graphics: GraphicsApi
readonly animation: AnimationApi
readonly camera: CameraApi
readonly cameraShake: CameraShakeApi
lights(tag?: string): LightHandle[]
findByTag(tag: string): NodeHandle[]
get_nodes_in_group(name: string): NodeHandle[]
call_group(group: string, method: string, ...args: any[]): void
findByLayer(name: string): NodeHandle[]
surfaceAt(x: number, y: number, z: number): string
event(name: Ref<'events'>): EventHandle | undefined
moveRoute(target: 'this' | NodeLike, steps: RouteStep[], opts?: { repeat?: boolean; skip?: boolean; source?: NodeLike }): Promise<void>
stopRoute(target?: 'this' | NodeLike): void
readonly timeline: TimelineApi
readonly nav: NavApi
goScene(scene: Ref<'scenes'>, options?: { target?: string; node?: string; tag?: string; pos?: Vec3; yaw?: number; fadeOut?: number; fadeIn?: number; color?: string }): Promise<void>
readonly audio: AudioApi
define(name: string, fn: (...args: any[]) => any): void
call(name: string, ...args: any[]): Promise<any>
on(name: 'start' | 'scene', fn: (payload?: any) => void | Promise<void>): () => void
on(name: 'update', fn: (dt: number) => void): () => void
on(name: 'lateUpdate', fn: (dt: number) => void): () => void
on(name: 'fixedUpdate', fn: (dt: number) => void): () => void
on(name: 'animationEvent', fn: (e: { node: string; clip: string; name: string }) => void | Promise<void>): () => void
on(name: 'action', fn: (e: { action: string; pressed: boolean }) => void | Promise<void>): () => void
on(name: 'triggerEnter' | 'triggerExit', fn: (trigger: TriggerInfo) => void | Promise<void>): () => void
on(name: 'triggerLook' | 'triggerLookEnd', fn: (trigger: TriggerInfo) => void | Promise<void>): () => void
on(name: 'jump', fn: (e: { air: boolean }) => void | Promise<void>): () => void
on(name: 'land', fn: (e: { speed: number; ground: 'stable' | 'steep' }) => void | Promise<void>): () => void
on(name: 'crouch', fn: (e: { on: boolean; nodeId: string }) => void | Promise<void>): () => void
on(name: 'splash', fn: (e: { speed: number; x: number; y: number; z: number; water: string; node?: string }) => void | Promise<void>): () => void
on(name: 'float', fn: (e: { node: string; state: 'air' | 'floating' | 'sunk' | 'ground' }) => void | Promise<void>): () => void
on(name: 'swim', fn: (e: { on: boolean }) => void | Promise<void>): () => void
on(name: 'underwater', fn: (e: { on: boolean }) => void | Promise<void>): () => void
on(name: 'drown', fn: (e: { breath: 0 }) => void | Promise<void>): () => void
on(name: 'footstep', fn: (e: { surface: string; running: boolean; landing: boolean; layer: string; action: 'walk' | 'run' | 'land' | 'jump' }) => void | Promise<void>): () => void
on(name: 'drop', fn: (e: { node: string; slot: string; thrown: boolean; force?: number; landed?: boolean; bounces?: number }) => void | Promise<void>): () => void
on(name: 'save' | 'load', fn: (e: SaveInfo) => void | Promise<void>): () => void
on(name: 'language', fn: (e: { lang: string }) => void | Promise<void>): () => void
on(name: string, fn: (data?: any) => void | Promise<void>): () => void
random(min?: number, max?: number): number
log(...values: any[]): void
readonly time: number
readonly ui: UiApi
readonly water: WaterApi
readonly physics: PhysicsApi
readonly level: LevelApi
readonly scene: SceneApi
```

Las firmas proceden de la declaración de scripting fijada, no de una verificación completa de ejecución de todos los tipos anidados.
