---
title: "NetworkApi"
sidebar_position: 52
---

Access through `game.network`. Replication is declared with [Network Spawner](../nodes/networkSpawner.md) and [Network Synchronizer](../nodes/networkSynchronizer.md); remote methods are published with `node.exposeRpc`.

Declarations for scripting tooling in 1.0.0. They do not by themselves certify dynamic behavior or availability in every context.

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
