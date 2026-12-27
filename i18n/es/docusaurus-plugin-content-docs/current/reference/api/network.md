---
title: "NetworkApi"
sidebar_position: 52
---

Acceso mediante `game.network`. La replicación se declara con [Network Spawner](../nodes/networkSpawner.md) y [Network Synchronizer](../nodes/networkSynchronizer.md); los métodos remotos se publican con `node.exposeRpc`.

Firmas declaradas para herramientas de scripting en 1.0.0. No acreditan por sí mismas el comportamiento dinámico ni el acceso en todos los contextos.

```ts
interface NetworkPeerInfo { id: string; controller: boolean }

interface NetworkProfileInfo { id: string; version: string; listen: boolean; connect: boolean }

interface NetworkInfo { state: string; role: string; localPeerId: string | null; hostPeerId: string | null; epoch: number; isHost: boolean; peers: readonly NetworkPeerInfo[] }

interface NetworkApi {
  host(profile?: string, listenEndpoint?: string): Promise<NetworkInfo>
  join(profile: string | undefined, connectEndpoint: string): Promise<NetworkInfo>
  leave(): Promise<void>
  spawn(spawner: NodeLike, prefab: string, initialData?: Record<string, any>): NodeHandle | null
  despawn(spawner: NodeLike, instance: NodeLike | string): boolean
  setVisibilityFor(synchronizer: NodeLike, peerId: string, visible: boolean): void
  profiles(): readonly NetworkProfileInfo[]
  readonly state: 'offline' | 'opening' | 'negotiating' | 'synchronizing' | 'playing' | 'closing'
  readonly localPeerId: string | null
  readonly hostPeerId: string | null
  peers(): readonly NetworkPeerInfo[]
  isHost(): boolean
  authorityOf(node: NodeLike): string | null
  controllerOf(node: NodeLike): string | null
  setController(node: NodeLike, peerId: string | null): void
  rpcTo(peerId: string, node: NodeLike, name: string, args?: any[]): { accepted: boolean; target: string; name: string; sequence: number }
  on(name: 'stateChanged' | 'peerJoined' | 'peerLeft' | 'error', fn: (data?: any) => void): () => void
}
```
