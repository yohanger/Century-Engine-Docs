---
title: "Operaciones dependientes del recurso"
sidebar_position: 2
---

El consumidor Widget resuelve estos descriptores contra el recurso seleccionado, las firmas de sus grafos y los recursos referenciados. A diferencia de las operaciones estáticas, no es posible enumerar sus pins concretos sin un recurso de autoría.

| Familia | Identidad y responsabilidad |
| --- | --- |
| `widget.resourceLiteral` | Identidad del recurso propio o referenciado. |
| `widget.reference`, `widget.event` | Identidad del control real y evento tipado compatible. |
| `event.lifecycle`, `event.variableChanged`, `event.signal`, `network.event` | Evento de ciclo de vida o nombre de señal. |
| `variable.get`, `variable.set` | Identidad y tipo declarado de variable del recurso. |
| `animation.reference`, `animation.play`, `animation.pause`, `animation.stop`, `animation.seek`, `animation.isPlaying` | Identidad de animación vinculada. |
| `function.entry`, `function.return`, `function.call` | Firma de grafo e identidad de parámetros. |
| `local.get`, `local.set` | Identidad local de función. |
| `instance.control`, `instance.call` | Recurso referenciado e instancia; llamadas entre instancias requieren funciones públicas. |
| `graph.reroute`, `graph.rerouteExec` | Redirección de datos o ejecución. |
| `event.bind`, `event.unbind` | Puertos de evento compatibles y función no pura sin retorno. |

Eventos de ciclo de vida: `initialized`, `preConstruct` (designTime: boolean), `construct`, `destruct`, `destroy`, `tick` (dt: number), `variableChanged` (name: string, value: json), `interfaceCommand` (command: string, value: json), `animationStarted` y `animationFinished` (name: string). Los eventos de señal reciben un valor JSON y pueden ser globales o dirigidos.

Cambiar un recurso puede invalidar un descriptor. Valida un grafo contra su recurso real, no contra un catálogo hipotético de todas las identidades posibles.

Regresar al [índice de operaciones](index.md).
