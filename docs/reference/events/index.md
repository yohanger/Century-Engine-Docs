---
title: "Event command reference"
sidebar_position: 1
---

The event command is selected by its code; the parameter names below come from the contractual command matrix. A parameter type here describes the editor selector, not necessarily a JavaScript argument type. Options can be conditional.

See [Century Events](../../systems/events.md) for the execution model.

## Messages

| Command | Code |
| --- | --- |
| [Display dialogue](text.md) | `text` |
| [Display choices](choices.md) | `choices` |
| [Subtitle](caption.md) | `caption` |
| [Display level name](levelName.md) | `levelName` |
| [Display book](book.md) | `book` |

## Flow

| Command | Code |
| --- | --- |
| [Wait](wait.md) | `wait` |
| [Wait for input](waitInput.md) | `waitInput` |
| [Modify Input Map](inputAction.md) | `inputAction` |
| [If condition](if.md) | `if` |
| [Match cases](match.md) | `match` |
| [Loop](loop.md) | `loop` |
| [Break loop](break.md) | `break` |
| [Exit event](exit.md) | `exit` |
| [Comment](comment.md) | `comment` |

## Data

| Command | Code |
| --- | --- |
| [Switch](switch.md) | `switch` |
| [Variable](variable.md) | `variable` |
| [Variable list](variableArray.md) | `variableArray` |
| [Self switch](selfSwitch.md) | `selfSwitch` |

## Advanced

| Command | Code |
| --- | --- |
| [Emit signal](signal.md) | `signal` |
| [Wait for signal](waitSignal.md) | `waitSignal` |
| [Run event](runEvent.md) | `runEvent` |
| [JavaScript script](script.md) | `script` |
| [Call script function](callFn.md) | `callFn` |

## Scene and interaction

| Command | Code |
| --- | --- |
| [Save game](saveGame.md) | `saveGame` |
| [Load game](loadGame.md) | `loadGame` |
| [Delete save](deleteSave.md) | `deleteSave` |
| [Save access](saveAccess.md) | `saveAccess` |
| [Open save/load screen](saveScreen.md) | `saveScreen` |
| [Input control](control.md) | `control` |
| [Move to view model](viewModel.md) | `viewModel` |
| [Release from view model](viewModelRelease.md) | `viewModelRelease` |
| [Stash item](stashItem.md) | `stashItem` |
| [Restore stashed item](unstashItem.md) | `unstashItem` |
| [Change scene](scene.md) | `scene` |
| [Screen fade](fade.md) | `fade` |
| [Letterbox](letterbox.md) | `letterbox` |
| [Show or close UI](ui.md) | `ui` |

## Characters and inventory

| Command | Code |
| --- | --- |
| [Change gold](gold.md) | `gold` |
| [Change inventory](items.md) | `items` |
| [Clear inventory](clearItems.md) | `clearItems` |
| [Change party](party.md) | `party` |
| [Change actor stat](actorStat.md) | `actorStat` |
| [Change level or experience](level.md) | `level` |
| [Change equipment](equip.md) | `equip` |
| [Equipped 3D weapon](weapon3D.md) | `weapon3D` |
| [Learn or forget skill](skill.md) | `skill` |
| [Change state](state.md) | `state` |
| [Recover party](recoverAll.md) | `recoverAll` |
| [3D Database item](item3D.md) | `item3D` |
| [Use item](useItem.md) | `useItem` |
| [Use skill](useSkill.md) | `useSkill` |
| [Rename actor](nameActor.md) | `nameActor` |
| [Call common event](commonEvent.md) | `commonEvent` |
| [Quests and documents](journal.md) | `journal` |
| [Database battle](databaseBattle.md) | `databaseBattle` |

## Movement

| Command | Code |
| --- | --- |
| [Teleport node](teleport.md) | `teleport` |
| [Move node](nodeMove.md) | `nodeMove` |
| [Set event velocity](setEventVelocity.md) | `setEventVelocity` |
| [Movement route](moveRoute.md) | `moveRoute` |

## Audio

| Command | Code |
| --- | --- |
| [Play sound](sound.md) | `sound` |
| [Stop sounds](soundStop.md) | `soundStop` |
| [Audio group volume](audioGroup.md) | `audioGroup` |

## Animation

| Command | Code |
| --- | --- |
| [Play timeline](timeline.md) | `timeline` |
| [Stop or skip timeline](timelineStop.md) | `timelineStop` |
| [Play animation](playAnimation.md) | `playAnimation` |
| [Stop animation](stopAnimation.md) | `stopAnimation` |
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

## World

| Command | Code |
| --- | --- |
| [Camera control](cameraControl.md) | `cameraControl` |
| [Show or hide node](nodeVisible.md) | `nodeVisible` |
| [DontDestroyOnLoad](nodePersist.md) | `nodePersist` |
| [Control light](light.md) | `light` |
| [Post-process profile](profile.md) | `profile` |
| [Erase this event](erase.md) | `erase` |
