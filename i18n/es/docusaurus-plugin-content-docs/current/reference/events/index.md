---
title: "Referencia de comandos de Events"
sidebar_position: 1
---

El comando se identifica por su código; los parámetros proceden de la matriz contractual. Su tipo describe el selector editorial, no necesariamente un tipo de argumento JavaScript. Las opciones pueden ser condicionales.

Consulta [Century Events](../../systems/events.md) para el modelo de ejecución.

## Mensajes

| Comando | Código |
| --- | --- |
| [Mostrar texto](text.md) | `text` |
| [Mostrar opciones](choices.md) | `choices` |
| [Subtítulo](caption.md) | `caption` |
| [Mostrar nombre del mapa](levelName.md) | `levelName` |
| [Mostrar libro](book.md) | `book` |

## Flujo

| Comando | Código |
| --- | --- |
| [Esperar](wait.md) | `wait` |
| [Esperar entrada](waitInput.md) | `waitInput` |
| [Modificar Input Map](inputAction.md) | `inputAction` |
| [Condición (Si…)](if.md) | `if` |
| [Match (casos)](match.md) | `match` |
| [Bucle](loop.md) | `loop` |
| [Romper bucle](break.md) | `break` |
| [Salir del evento](exit.md) | `exit` |
| [Comentario](comment.md) | `comment` |

## Datos

| Comando | Código |
| --- | --- |
| [Interruptor](switch.md) | `switch` |
| [Variable](variable.md) | `variable` |
| [Variable: lista](variableArray.md) | `variableArray` |
| [Auto-interruptor](selfSwitch.md) | `selfSwitch` |

## Avanzado

| Comando | Código |
| --- | --- |
| [Emitir señal](signal.md) | `signal` |
| [Esperar señal](waitSignal.md) | `waitSignal` |
| [Ejecutar evento](runEvent.md) | `runEvent` |
| [Script (JavaScript)](script.md) | `script` |
| [Llamar función de script](callFn.md) | `callFn` |

## Interacción y escena

| Comando | Código |
| --- | --- |
| [Guardar partida](saveGame.md) | `saveGame` |
| [Cargar partida](loadGame.md) | `loadGame` |
| [Borrar partida guardada](deleteSave.md) | `deleteSave` |
| [Permitir / bloquear guardado](saveAccess.md) | `saveAccess` |
| [Abrir pantalla de guardado / carga](saveScreen.md) | `saveScreen` |
| [Control de la entrada](control.md) | `control` |
| [Mover al view model](viewModel.md) | `viewModel` |
| [Sacar del view model](viewModelRelease.md) | `viewModelRelease` |
| [Guardar objeto en variable](stashItem.md) | `stashItem` |
| [Sacar objeto guardado](unstashItem.md) | `unstashItem` |
| [Ir a otra escena](scene.md) | `scene` |
| [Fundido de pantalla](fade.md) | `fade` |
| [Barras de cine](letterbox.md) | `letterbox` |
| [Mostrar / cerrar interfaz](ui.md) | `ui` |

## Personajes e inventario

| Comando | Código |
| --- | --- |
| [Cambiar oro](gold.md) | `gold` |
| [Cambiar objetos / armas / armaduras](items.md) | `items` |
| [Vaciar inventario](clearItems.md) | `clearItems` |
| [Cambiar grupo](party.md) | `party` |
| [Cambiar vida / energía](actorStat.md) | `actorStat` |
| [Cambiar nivel / experiencia](level.md) | `level` |
| [Cambiar equipo](equip.md) | `equip` |
| [Arma equipada 3D](weapon3D.md) | `weapon3D` |
| [Aprender / olvidar habilidad](skill.md) | `skill` |
| [Cambiar estado](state.md) | `state` |
| [Recuperar a todo el grupo](recoverAll.md) | `recoverAll` |
| [Objeto 3D de Database](item3D.md) | `item3D` |
| [Usar objeto](useItem.md) | `useItem` |
| [Usar habilidad](useSkill.md) | `useSkill` |
| [Cambiar nombre / apodo](nameActor.md) | `nameActor` |
| [Llamar evento común](commonEvent.md) | `commonEvent` |
| [Misiones y documentos](journal.md) | `journal` |
| [Combate de Database](databaseBattle.md) | `databaseBattle` |

## Movimiento

| Comando | Código |
| --- | --- |
| [Teletransportar nodo](teleport.md) | `teleport` |
| [Mover nodo](nodeMove.md) | `nodeMove` |
| [Establecer velocidad de evento](setEventVelocity.md) | `setEventVelocity` |
| [Ruta de movimiento](moveRoute.md) | `moveRoute` |

## Audio

| Comando | Código |
| --- | --- |
| [Reproducir sonido](sound.md) | `sound` |
| [Detener sonidos](soundStop.md) | `soundStop` |
| [Volumen de un grupo](audioGroup.md) | `audioGroup` |

## Animación

| Comando | Código |
| --- | --- |
| [Reproducir timeline (cinemática)](timeline.md) | `timeline` |
| [Detener / omitir timeline](timelineStop.md) | `timelineStop` |
| [Reproducir animación](playAnimation.md) | `playAnimation` |
| [Detener animación](stopAnimation.md) | `stopAnimation` |
| [Set Animation Parameter](setAnimationParameter.md) | `setAnimationParameter` |
| [Get Animation Parameter](getAnimationParameter.md) | `getAnimationParameter` |
| [Bind Animation Parameter](bindAnimationParameter.md) | `bindAnimationParameter` |
| [Fire OneShot](fireAnimationOneShot.md) | `fireAnimationOneShot` |
| [Abort OneShot](abortAnimationOneShot.md) | `abortAnimationOneShot` |
| [Play State](playAnimationState.md) | `playAnimationState` |
| [Travel Animation State](travelAnimationState.md) | `travelAnimationState` |
| [Cross Fade State](crossFadeAnimationState.md) | `crossFadeAnimationState` |
| [Get Current State](getAnimationState.md) | `getAnimationState` |
| [Set Trigger](setAnimationTrigger.md) | `setAnimationTrigger` |
| [Reset Trigger](resetAnimationTrigger.md) | `resetAnimationTrigger` |
| [Set Animation Tree Active](setAnimationTreeActive.md) | `setAnimationTreeActive` |
| [Set Active BlendTree](setActiveBlendTree.md) | `setActiveBlendTree` |
| [Get Active BlendTree](getActiveBlendTree.md) | `getActiveBlendTree` |
| [Reset To Main BlendTree](resetToMainBlendTree.md) | `resetToMainBlendTree` |

## Mundo

| Comando | Código |
| --- | --- |
| [Controlar cámara](cameraControl.md) | `cameraControl` |
| [Mostrar / ocultar nodo](nodeVisible.md) | `nodeVisible` |
| [DontDestroyOnLoad](nodePersist.md) | `nodePersist` |
| [Controlar luz](light.md) | `light` |
| [Perfil de post-proceso](profile.md) | `profile` |
| [Borrar este evento](erase.md) | `erase` |
