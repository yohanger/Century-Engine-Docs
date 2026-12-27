---
title: "Referencia de operaciones Blueprint"
sidebar_position: 1
---

Blueprint separa conexiones de flujo y datos tipados. Los descriptores estáticos incluyen núcleo y operaciones explícitas del consumidor Widget. El consumidor también deriva operaciones de propiedades y descriptores dependientes del recurso; consulta sus familias.

Consulta [fundamentos de Blueprint](../../systems/blueprint.md) antes de crear un grafo.

## Flow

| Operación | ID | Clase |
| --- | --- | --- |
| [Branch](flow-branch.md) | `flow.branch` | `branch` |
| [Sequence](flow-sequence.md) | `flow.sequence` | `sequence` |
| [Switch](flow-switch.md) | `flow.switch` | `switch` |
| [For Each](flow-foreach.md) | `flow.foreach` | `foreach` |
| [Break](flow-break.md) | `flow.break` | `break` |
| [Delay](flow-delay.md) | `flow.delay` | `delay` |

## Math

| Operación | ID | Clase |
| --- | --- | --- |
| [Add](math-add.md) | `math.add` | `pure` |
| [Subtract](math-subtract.md) | `math.subtract` | `pure` |
| [Multiply](math-multiply.md) | `math.multiply` | `pure` |
| [Divide](math-divide.md) | `math.divide` | `pure` |
| [Modulo](math-modulo.md) | `math.modulo` | `pure` |
| [Minimum](math-min.md) | `math.min` | `pure` |
| [Maximum](math-max.md) | `math.max` | `pure` |
| [Greater Than](math-greater.md) | `math.greater` | `pure` |
| [Less Than](math-less.md) | `math.less` | `pure` |
| [Greater or Equal](math-ge.md) | `math.ge` | `pure` |
| [Less or Equal](math-le.md) | `math.le` | `pure` |
| [Power](math-power.md) | `math.power` | `pure` |
| [Negate](math-negate.md) | `math.negate` | `pure` |
| [Absolute](math-abs.md) | `math.abs` | `pure` |
| [Round](math-round.md) | `math.round` | `pure` |
| [Floor](math-floor.md) | `math.floor` | `pure` |
| [Ceil](math-ceil.md) | `math.ceil` | `pure` |
| [Truncate](math-truncate.md) | `math.truncate` | `pure` |
| [Square Root](math-sqrt.md) | `math.sqrt` | `pure` |
| [Sign](math-sign.md) | `math.sign` | `pure` |
| [Sin](math-sin.md) | `math.sin` | `pure` |
| [Cos](math-cos.md) | `math.cos` | `pure` |
| [Tan](math-tan.md) | `math.tan` | `pure` |
| [Atan2](math-atan2.md) | `math.atan2` | `pure` |
| [Normalize Range](math-normalize.md) | `math.normalize` | `pure` |
| [Map Range](math-mapRange.md) | `math.mapRange` | `pure` |
| [Inverse Lerp](math-inverseLerp.md) | `math.inverseLerp` | `pure` |
| [Make Vector2](vec2-make.md) | `vec2.make` | `pure` |
| [Break Vector2](vec2-break.md) | `vec2.break` | `pure` |
| [Add Vector2](vec2-add.md) | `vec2.add` | `pure` |
| [Subtract Vector2](vec2-subtract.md) | `vec2.subtract` | `pure` |
| [Scale Vector2](vec2-scale.md) | `vec2.scale` | `pure` |
| [Vector2 Length](vec2-length.md) | `vec2.length` | `pure` |
| [Normalize Vector2](vec2-normalize.md) | `vec2.normalize` | `pure` |
| [Clamp](math-clamp.md) | `math.clamp` | `pure` |
| [Lerp](math-lerp.md) | `math.lerp` | `pure` |
| [To Number](convert-number.md) | `convert.number` | `pure` |

## Logic

| Operación | ID | Clase |
| --- | --- | --- |
| [AND](logic-and.md) | `logic.and` | `pure` |
| [OR](logic-or.md) | `logic.or` | `pure` |
| [XOR](logic-xor.md) | `logic.xor` | `pure` |
| [NOT](logic-not.md) | `logic.not` | `pure` |
| [Equal](logic-equal.md) | `logic.equal` | `pure` |
| [Not Equal](logic-notEqual.md) | `logic.notEqual` | `pure` |
| [To Boolean](convert-boolean.md) | `convert.boolean` | `pure` |

## String

| Operación | ID | Clase |
| --- | --- | --- |
| [Append](string-append.md) | `string.append` | `pure` |
| [Format Text](string-format.md) | `string.format` | `pure` |
| [Contains](string-contains.md) | `string.contains` | `pure` |
| [Split](string-split.md) | `string.split` | `pure` |
| [Replace](string-replace.md) | `string.replace` | `pure` |
| [Text Length](string-length.md) | `string.length` | `pure` |
| [To String](convert-string.md) | `convert.string` | `pure` |
| [Text with Arguments](string-values.md) | `string.values` | `pure` |

## Collections

| Operación | ID | Clase |
| --- | --- | --- |
| [Get Item](array-get.md) | `array.get` | `pure` |
| [Set Item](array-set.md) | `array.set` | `pure` |
| [Add Item](array-add.md) | `array.add` | `pure` |
| [Remove Item](array-remove.md) | `array.remove` | `pure` |
| [Find Item](array-find.md) | `array.find` | `pure` |
| [Array Length](array-length.md) | `array.length` | `pure` |

## Structures

| Operación | ID | Clase |
| --- | --- | --- |
| [Get Field](object-get.md) | `object.get` | `pure` |
| [Set Field](object-set.md) | `object.set` | `pure` |
| [Object Keys](object-keys.md) | `object.keys` | `pure` |
| [Make json](value-json.md) | `value.json` | `pure` |
| [Make string](value-string.md) | `value.string` | `pure` |
| [Make number](value-number.md) | `value.number` | `pure` |
| [Make boolean](value-boolean.md) | `value.boolean` | `pure` |
| [Make vec2](value-vec2.md) | `value.vec2` | `pure` |
| [Make color](value-color.md) | `value.color` | `pure` |
| [Make array](value-array.md) | `value.array` | `pure` |
| [Make object](value-object.md) | `value.object` | `pure` |
| [Get Text Field](object-textField.md) | `object.textField` | `pure` |
| [Get Number Field](object-numberField.md) | `object.numberField` | `pure` |
| [Get Boolean Field](object-flag.md) | `object.flag` | `pure` |
| [Get Array Field](object-items.md) | `object.items` | `pure` |

## Debug

| Operación | ID | Clase |
| --- | --- | --- |
| [Print](debug-print.md) | `debug.print` | `effect` |
| [Watch](debug-watch.md) | `debug.watch` | `pure` |

## References

| Operación | ID | Clase |
| --- | --- | --- |
| [Self](widget-self.md) | `widget.self` | `pure` |
| [Get Child Widget](widget-child.md) | `widget.child` | `pure` |
| [Get Visible Row](widget-row.md) | `widget.row` | `pure` |
| [Get Widget Resource](widget-resource.md) | `widget.resource` | `pure` |
| [Asset Texture](asset-literal--texture.md) | `asset.literal:texture` | `pure` |
| [Asset Audio](asset-literal--audio.md) | `asset.literal:audio` | `pure` |
| [Asset Video](asset-literal--video.md) | `asset.literal:video` | `pure` |
| [Asset Font](asset-literal--font.md) | `asset.literal:font` | `pure` |

## Widget

| Operación | ID | Clase |
| --- | --- | --- |
| [Move Inventory Slot](widget-moveInventory.md) | `widget.moveInventory` | `effect` |
| [Set Widget Visible](widget-visible.md) | `widget.visible` | `effect` |
| [Complete Widget Request](widget-complete.md) | `widget.complete` | `effect` |
| [Emit Widget Intent](widget-intent.md) | `widget.intent` | `effect` |
| [Move List Selection](widget-selection.md) | `widget.selection` | `pure` |
| [Get List Item ID](widget-itemId.md) | `widget.itemId` | `pure` |
| [Numbered List Item](widget-numberedItem.md) | `widget.numberedItem` | `pure` |

## Multimedia

| Operación | ID | Clase |
| --- | --- | --- |
| [Set Waveform Source](widget-waveformSource.md) | `widget.waveformSource` | `effect` |
| [Play Media](media-play.md) | `media.play` | `latent` |
| [Pause Media](media-pause.md) | `media.pause` | `effect` |
| [Stop Media](media-stop.md) | `media.stop` | `effect` |
| [Seek Media](media-seek.md) | `media.seek` | `latent` |
| [Prepare Media](media-prepare.md) | `media.prepare` | `latent` |
| [Get Media State](media-state.md) | `media.state` | `pure` |
| [Is Playing](media-playing.md) | `media.playing` | `pure` |

## Animation

| Operación | ID | Clase |
| --- | --- | --- |
| [Play Animation](animation-target-play.md) | `animation.target.play` | `effect` |
| [Pause Animation](animation-target-pause.md) | `animation.target.pause` | `effect` |
| [Stop Animation](animation-target-stop.md) | `animation.target.stop` | `effect` |
| [Seek Animation](animation-target-seek.md) | `animation.target.seek` | `effect` |
| [Is Playing Animation](animation-target-isPlaying.md) | `animation.target.isPlaying` | `pure` |

## Signal

| Operación | ID | Clase |
| --- | --- | --- |
| [Emit Signal](signal-emit.md) | `signal.emit` | `latent` |
| [Emit to Widget](signal-directed.md) | `signal.directed` | `latent` |

## Gameplay

| Operación | ID | Clase |
| --- | --- | --- |
| [Get Switch](game-getSwitch.md) | `game.getSwitch` | `pure` |
| [Set Switch](game-setSwitch.md) | `game.setSwitch` | `effect` |
| [Get Game Variable](game-getVariable.md) | `game.getVariable` | `pure` |
| [Set Game Variable](game-setVariable.md) | `game.setVariable` | `effect` |
| [Get Gold](party-gold.md) | `party.gold` | `pure` |
| [Get Inventory](party-items.md) | `party.items` | `pure` |
| [Item Count](party-count.md) | `party.count` | `pure` |
| [Get Database Record](database-record.md) | `database.record` | `pure` |
| [Call Common Event](game-common.md) | `game.common` | `latent` |

## Text

| Operación | ID | Clase |
| --- | --- | --- |
| [Step Text Reveal](text-revealStep.md) | `text.revealStep` | `pure` |
| [Read Text Cursor](text-revealStatus.md) | `text.revealStatus` | `pure` |
| [Release Text Pause](text-releasePause.md) | `text.releasePause` | `pure` |
| [Reveal Full Text](text-revealAll.md) | `text.revealAll` | `pure` |
| [Get Revealed Text and Portrait](text-revealView.md) | `text.revealView` | `pure` |

## Network

| Operación | ID | Clase |
| --- | --- | --- |
| [Host Network Session](network-host.md) | `network.host` | `latent` |
| [Join Network Session](network-join.md) | `network.join` | `latent` |
| [Leave Network Session](network-leave.md) | `network.leave` | `latent` |
| [Get Network State](network-state.md) | `network.state` | `pure` |
| [Is Network Host](network-isHost.md) | `network.isHost` | `pure` |
| [Get Local Peer ID](network-localPeerId.md) | `network.localPeerId` | `pure` |
| [Get Host Peer ID](network-hostPeerId.md) | `network.hostPeerId` | `pure` |
| [Get Network Peers](network-peers.md) | `network.peers` | `pure` |
| [Get Network Profiles](network-profiles.md) | `network.profiles` | `pure` |
| [Get Node Authority](network-authorityOf.md) | `network.authorityOf` | `pure` |
| [Get Node Controller](network-controllerOf.md) | `network.controllerOf` | `pure` |
| [Set Node Controller](network-setController.md) | `network.setController` | `latent` |
| [Set Peer Visibility](network-visibility.md) | `network.visibility` | `latent` |
| [Call Remote Procedure](network-rpcTo.md) | `network.rpcTo` | `latent` |
| [Spawn Network Prefab](network-spawn.md) | `network.spawn` | `latent` |
| [Despawn Network Instance](network-despawn.md) | `network.despawn` | `latent` |

## Steam

| Operación | ID | Clase |
| --- | --- | --- |
| [Steam Available](steam-available.md) | `steam.available` | `pure` |
| [Unlock Steam Achievement](steam-unlockAchievement.md) | `steam.unlockAchievement` | `latent` |
| [Is Steam Achievement Unlocked](steam-isAchievementUnlocked.md) | `steam.isAchievementUnlocked` | `latent` |

## Achievements

| Operación | ID | Clase |
| --- | --- | --- |
| [Unlock Achievement](achievement-unlock.md) | `achievement.unlock` | `latent` |
| [Is Achievement Unlocked](achievement-isUnlocked.md) | `achievement.isUnlocked` | `pure` |

## Messages

| Operación | ID | Clase |
| --- | --- | --- |
| [Send Chat Message](messages-send.md) | `messages.send` | `effect` |
| [Show Phone Notification](messages-notify.md) | `messages.notify` | `effect` |
| [Open Chat](messages-open.md) | `messages.open` | `effect` |
| [Close Chat](messages-close.md) | `messages.close` | `effect` |
| [Set Chat Typing](messages-typing.md) | `messages.typing` | `effect` |
| [Get Unread Messages](messages-unread.md) | `messages.unread` | `pure` |

## Phone

| Operación | ID | Clase |
| --- | --- | --- |
| [Install Phone App](phone-app.md) | `phone.app` | `effect` |
| [Open Phone](phone-open.md) | `phone.open` | `effect` |
| [Go to Phone Home](phone-home.md) | `phone.home` | `effect` |
| [Close Phone](phone-close.md) | `phone.close` | `effect` |
| [Set App Badge](phone-badge.md) | `phone.badge` | `effect` |
| [Is Phone Open](phone-isOpen.md) | `phone.isOpen` | `pure` |

## PC

| Operación | ID | Clase |
| --- | --- | --- |
| [Install PC Program](pc-app.md) | `pc.app` | `effect` |
| [Use PC](pc-use.md) | `pc.use` | `effect` |
| [Leave PC](pc-close.md) | `pc.close` | `effect` |
| [Open PC Program](pc-open.md) | `pc.open` | `effect` |
| [Close PC Program](pc-closeApp.md) | `pc.closeApp` | `effect` |
| [Set PC Program Badge](pc-badge.md) | `pc.badge` | `effect` |
| [Is PC in Use](pc-isOpen.md) | `pc.isOpen` | `pure` |
| [Add PC File](pc-addFile.md) | `pc.addFile` | `effect` |
| [Move PC File to Bin](pc-removeFile.md) | `pc.removeFile` | `effect` |
| [Open PC File](pc-openFile.md) | `pc.openFile` | `effect` |
| [PC File Exists](pc-fileExists.md) | `pc.fileExists` | `pure` |

## Truitch

| Operación | ID | Clase |
| --- | --- | --- |
| [Start Truitch Stream](truitch-live.md) | `truitch.live` | `effect` |
| [Send Truitch Chat](truitch-chat.md) | `truitch.chat` | `effect` |
| [Show Truitch Event](truitch-event.md) | `truitch.event` | `effect` |
| [Set Truitch Viewers](truitch-viewers.md) | `truitch.viewers` | `effect` |
| [Open Truitch](truitch-open.md) | `truitch.open` | `effect` |
| [Play Truitch Video](truitch-play.md) | `truitch.play` | `effect` |
| [Pause Truitch Video](truitch-pause.md) | `truitch.pause` | `effect` |
| [End Truitch Stream](truitch-end.md) | `truitch.end` | `effect` |
| [Clear Truitch Chat](truitch-clear.md) | `truitch.clear` | `effect` |
| [Close Truitch](truitch-close.md) | `truitch.close` | `effect` |
| [Get Truitch State](truitch-state.md) | `truitch.state` | `pure` |

## Familias de propiedades

| Propiedad | Tipo de valor |
| --- | --- |
| [visibility](property-visibility--string.md) | `string` |
| [enabled](property-enabled--boolean.md) | `boolean` |
| [opacity](property-opacity--number.md) | `number` |
| [translation](property-translation--vec2.md) | `vec2` |
| [scale](property-scale--vec2.md) | `vec2` |
| [angle](property-angle--number.md) | `number` |
| [width](property-width--number.md) | `number` |
| [height](property-height--number.md) | `number` |
| [background](property-background--string.md) | `string` |
| [hoverBackground](property-hoverBackground--string.md) | `string` |
| [color](property-color--string.md) | `string` |
| [border](property-border--string.md) | `string` |
| [borderRadius](property-borderRadius--number.md) | `number` |
| [corners](property-corners--string.md) | `string` |
| [clip](property-clip--boolean.md) | `boolean` |
| [spacing](property-spacing--number.md) | `number` |
| [boxShadow](property-boxShadow--string.md) | `string` |
| [dialogueBox](property-dialogueBox--boolean.md) | `boolean` |
| [verticalAnchor](property-verticalAnchor--number.md) | `number` |
| [canvasInsetLeft](property-canvasInsetLeft--number.md) | `number` |
| [draggable](property-draggable--boolean.md) | `boolean` |
| [dragMode](property-dragMode--string.md) | `string` |
| [dragAxis](property-dragAxis--string.md) | `string` |
| [dragBounds](property-dragBounds--boolean.md) | `boolean` |
| [dragThreshold](property-dragThreshold--number.md) | `number` |
| [returnOnCancel](property-returnOnCancel--boolean.md) | `boolean` |
| [dragType](property-dragType--string.md) | `string` |
| [dragData](property-dragData--json.md) | `json` |
| [dropTarget](property-dropTarget--boolean.md) | `boolean` |
| [dropType](property-dropType--string.md) | `string` |
| [gestures](property-gestures--boolean.md) | `boolean` |
| [longPressMs](property-longPressMs--number.md) | `number` |
| [swipeThreshold](property-swipeThreshold--number.md) | `number` |
| [scrollOffset](property-scrollOffset--number.md) | `number` |
| [activeIndex](property-activeIndex--number.md) | `number` |
| [fontSize](property-fontSize--number.md) | `number` |
| [fontFamily](property-fontFamily--string.md) | `string` |
| [fontAsset](property-fontAsset--asset--font.md) | `asset:font` |
| [fontWeight](property-fontWeight--string.md) | `string` |
| [textAlign](property-textAlign--string.md) | `string` |
| [textVerticalAlign](property-textVerticalAlign--string.md) | `string` |
| [focusable](property-focusable--boolean.md) | `boolean` |
| [tabIndex](property-tabIndex--number.md) | `number` |
| [locKey](property-locKey--string.md) | `string` |
| [textShadow](property-textShadow--string.md) | `string` |
| [fontStyle](property-fontStyle--string.md) | `string` |
| [lineHeight](property-lineHeight--number.md) | `number` |
| [text](property-text--string.md) | `string` |
| [followDialog](property-followDialog--boolean.md) | `boolean` |
| [assetId](property-assetId--asset--texture.md) | `asset:texture` |
| [fit](property-fit--string.md) | `string` |
| [alt](property-alt--string.md) | `string` |
| [checked](property-checked--boolean.md) | `boolean` |
| [min](property-min--number.md) | `number` |
| [max](property-max--number.md) | `number` |
| [value](property-value--number.md) | `number` |
| [step](property-step--number.md) | `number` |
| [trackColor](property-trackColor--string.md) | `string` |
| [fillColor](property-fillColor--string.md) | `string` |
| [thumbColor](property-thumbColor--string.md) | `string` |
| [assetId](property-assetId--asset--audio.md) | `asset:audio` |
| [volume](property-volume--number.md) | `number` |
| [loop](property-loop--boolean.md) | `boolean` |
| [muted](property-muted--boolean.md) | `boolean` |
| [audioGroup](property-audioGroup--string.md) | `string` |
| [assetId](property-assetId--asset--video.md) | `asset:video` |
| [preload](property-preload--boolean.md) | `boolean` |
| [autoplay](property-autoplay--boolean.md) | `boolean` |
| [waveColor](property-waveColor--string.md) | `string` |
| [waveColumns](property-waveColumns--number.md) | `number` |
| [shape](property-shape--string.md) | `string` |
| [thickness](property-thickness--number.md) | `number` |
| [startAngle](property-startAngle--number.md) | `number` |
| [sweepAngle](property-sweepAngle--number.md) | `number` |
| [placeholder](property-placeholder--string.md) | `string` |
| [options](property-options--array.md) | `array` |
| [value](property-value--string.md) | `string` |
| [items](property-items--array.md) | `array` |
| [slots](property-slots--number.md) | `number` |
| [cellMin](property-cellMin--number.md) | `number` |
| [gap](property-gap--number.md) | `number` |
| [selectedSlot](property-selectedSlot--number.md) | `number` |
| [slotBackground](property-slotBackground--string.md) | `string` |
| [slotBorder](property-slotBorder--string.md) | `string` |
| [selectedSlotBackground](property-selectedSlotBackground--string.md) | `string` |
| [rowHeight](property-rowHeight--number.md) | `number` |
| [layoutMode](property-layoutMode--string.md) | `string` |
| [selectable](property-selectable--boolean.md) | `boolean` |
| [selectedIndex](property-selectedIndex--number.md) | `number` |
| [rowBackground](property-rowBackground--string.md) | `string` |
| [selectedBackground](property-selectedBackground--string.md) | `string` |
| [markerBorder](property-markerBorder--string.md) | `string` |


[Descriptores dependientes del recurso](dynamic.md)
