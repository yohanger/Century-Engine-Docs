---
title: "Autoría de Blueprint"
sidebar_position: 3
---

Century Blueprint distingue cables de ejecución de cables de datos tipados. Level Widget Blueprint consume esta infraestructura. Un nodo del grafo no es un nodo de escena y una referencia de control no es su nombre como texto.

Abre un recurso Widget y cambia de Designer a Blueprint. Shift+A abre el catálogo en el cursor. Arrastrar desde un pin filtra operaciones compatibles. Arrastra un control desde Hierarchy para crear una referencia o un evento según corresponda. Los cables de ejecución son blancos; los de datos usan el color de su tipo.

### Ejemplo: cambiar una etiqueta al pulsar un botón

1. En Designer, crea controles Button y TextBlock. Dales nombres distintos.
2. En Blueprint, crea el evento click del botón y una referencia a TextBlock.
3. Añade Set Text (`widget.set:text:string`). Conecta la salida `then` del evento a `in`. Conecta la salida `value` de la referencia TextBlock a `target` y escribe el texto deseado en la entrada de valor.
4. Compila, lee Console y guarda. Al montar este Widget de manera interactiva, pulsar el botón debería cambiar la etiqueta de esa instancia.

![Blueprint del Widget del ejemplo: una señal cambia el texto de estado.](/img/widget-blueprint-es.png)

Set Width y Set Height son distintos de Set Value. Set Value requiere objetivo y tipo compatibles; modificar la anchura de un Button es una operación de layout. Un texto o ID serializado no sustituye la referencia viva tipada.

Alt desconecta. Shift sobre un pin conectado transfiere una conexión de manera transaccional; el enlace anterior se conserva hasta confirmar un reemplazo compatible. Doble clic sobre el cable inserta Reroute tipado. Los ciclos de ejecución y datos se rechazan; utiliza iteración estructurada para bucles. No se corrige un cable incompatible convirtiendo tipos arbitrariamente.

Compile comprueba el documento del grafo, pero no guarda. Save utiliza la persistencia confirmada del editor. Compilación y checkpoint guardado son independientes; inspecciona el recurso, grafo, nodo y pin del diagnóstico. Consulta el [catálogo de operaciones](../reference/blueprint/index.md) y [operaciones dependientes del recurso](../reference/blueprint/dynamic.md). El ejemplo es un ejercicio documentado; no se ha certificado su ejecución.
