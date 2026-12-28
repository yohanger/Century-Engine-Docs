---
title: "Connect narrative state and scripts"
sidebar_position: 3
---

Signals allow one component to announce an occurrence without owning the receiving component. A custom game signal is different from the native `ready` signal of a node. Use an agreed payload and a stable name, and dispose subscriptions when their ownership ends.

![Signals panel of the selected event.](/img/signals-en.png)

A project script can subscribe to a custom game signal:

```js
const unsubscribe = game.on('note.read', data => {
  game.log('Note read', data);
});
```

Emit the signal from a compatible Event or script with the agreed payload. `game.emit` returns a promise; do not assume it is synchronous. Calling `unsubscribe()` removes the subscription. For scripts bound to an event context, the host also ties supported subscriptions to that context.

Node scripts declare their own signals through `node.define_signal` and emit through `node.emit_signal`. Native signal names are reserved. Use `node.expose` for named callable methods, not to publish a duplicate lifecycle callback. Retained handles must still be valid when used. Read [node lifecycle](../fundamentals/execution-order.md) and [node handle API](../reference/api/node.md).
