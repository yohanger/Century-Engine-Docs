---
title: "Conectar estado narrativo y scripts"
sidebar_position: 3
---

Las señales permiten que un componente anuncie una ocurrencia sin poseer al receptor. Una señal personalizada de juego es distinta de la señal nativa `ready` de un nodo. Utiliza datos acordados y nombre estable; libera suscripciones al terminar su responsabilidad.

![Panel Señales del evento seleccionado.](/img/signals-es.png)

Un script de proyecto puede suscribirse a una señal personalizada:

```js
const unsubscribe = game.on('note.read', data => {
  game.log('Nota leída', data);
});
```

Emite la señal desde un Event o script compatible con los datos acordados. `game.emit` devuelve una promesa; no asumas que es síncrona. Llamar `unsubscribe()` retira la suscripción. Para scripts asociados a un contexto de evento, el host también vincula suscripciones compatibles a dicho contexto.

Los scripts de nodo declaran señales con `node.define_signal` y emiten mediante `node.emit_signal`. Los nombres de señales nativas están reservados. Usa `node.expose` para métodos públicos con nombre, no para publicar un callback de ciclo duplicado. Los handles retenidos deben seguir siendo válidos al utilizarlos. Consulta [ciclo de vida](../fundamentals/execution-order.md) y [API del handle de nodo](../reference/api/node.md).
