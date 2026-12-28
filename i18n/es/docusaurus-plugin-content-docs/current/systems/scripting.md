---
title: "Scripting JavaScript"
sidebar_position: 5
---

## Scripts y referencias

El scripting de gameplay utiliza la fachada pública `game` y referencias de nodos. Una referencia identifica un objeto montado en una sesión; no es un objeto serializado permanente. Comprueba `is_valid()` antes de utilizar referencias conservadas después de cambiar de escena. Las referencias exponen `position` local, rotación en grados y posición y dirección mundial de solo lectura. El frente local es Z negativo.

![Ventana Código con el script del ejemplo.](/img/script-editor-es.png)

Los scripts de nodo reconocen `_enter_tree`, `_ready`, `_process`, `_physics_process` y `_exit_tree`. Consulta el [orden de ejecución](../fundamentals/execution-order.md) para conocer sus momentos. Los scripts pueden publicar métodos con `node.expose(name, fn)`, declarar señales mediante `node.define_signal(name)` y emitirlas con `node.emit_signal(name, ...args)`. Los nombres duplicados o reservados se rechazan en lugar de sobrescribirse silenciosamente.

## Fachada game: firmas seleccionadas

| Firma | Propósito |
| --- | --- |
| `game.switch(x)`, `game.setSwitch(x, v = true)` | Leer y establecer un interruptor. |
| `game.variable(x)`, `game.setVariable(x, v)` | Leer y establecer una variable. |
| `game.selfSwitch(ch, ev)`, `game.setSelfSwitch(ch, v, ev)` | Interruptor asociado al evento. |
| `game.say(text, speaker = '', pos = 'bottom', opts = {})` | Solicitar presentación de diálogo. |
| `game.choose(options, cancel = -1, prompt = '', opts = {})` | Solicitar presentación de opciones. |
| `game.wait(seconds = 1)` | Esperar mediante el timer del host; espera no positiva cede a un fotograma posterior. |
| `game.node(name)` | Obtener una referencia de nodo cuando esté disponible. |
| `game.get_nodes_in_group(name)` | Consultar pertenencia a grupo. |
| `game.call_group(name, method, ...args)` | Invocar métodos publicados de un grupo. |
| `game.on(name, fn)`, `game.once(name, fn)` | Suscribirse; devuelven función de desuscripción. |
| `game.emit(name, data, options)` | Emitir mediante la autoridad de señales. |
| `game.waitFor(name, timeout = 0, options = {})` | Esperar datos de señal; undefined si no se recibe. |
| `game.goScene(scene, options = {})` | Solicitar transición de escena. |
| `game.control(mode = 'free', target = null)` | Configurar política de control. |

Los diálogos y opciones utilizan recursos de presentación; las solicitudes simultáneas pueden rechazarse. Una lista de opciones no puede estar vacía. La fachada `game` delega operaciones del mundo al host actual.

Otras partes de la fachada: [`game.weather`](../reference/api/weather.md), [`game.messages`](../reference/api/messages.md), [`game.phone`](../reference/api/phone.md), [`game.pc`](../reference/api/pc.md), [`game.truitch`](../reference/api/truitch.md), [`game.battle`](../reference/api/database-battle.md), [`game.ai`](../reference/api/ai.md) y [`game.network`](../reference/api/network.md).

## Capacidades de referencias

Los métodos comunes incluyen `get_class()`, `is_class(type)`, `get_node(path)`, `call(name, ...args)`, `connect(name, receiver, method)` y `disconnect(name, receiver, method)`. Las propiedades adicionales dependen de los tipos registrados. CharacterBody3D expone velocidad controlada e información de contacto; RigidBody3D expone velocidad, masa, `push(impulse, at)` y `applyForce(force, at)`; Area3D expone `overlaps()`.

## Integración del runtime

Para integradores del motor, `engine/runtime/index.js` expone SceneGraph, GameRuntime, estado de juego, operaciones de guardado y paquetes, UiRoot y openGame. Esta entrada es distinta de la fachada de scripting de gameplay. No trates los métodos internos de implementación como contratos públicos de scripting.

Este capítulo cubre firmas seleccionadas inspeccionadas en el código. Las API anidadas, propiedades de script por nodo, contratos de retorno y ejemplos ejecutables aún requieren revisión integral.

- [Firmas declaradas](../reference/api/index.md)
