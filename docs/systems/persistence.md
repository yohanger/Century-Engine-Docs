---
title: "Project persistence and saved games"
sidebar_position: 11
---

Project persistence writes authoring data: scenes, resources and settings. A saved game records runtime logical and world state. Do not use a save slot as a backup of your project, or expect a Play session to overwrite the authored scene.

The save manager captures switches, variables, self-switches, logical state and time, inventory, actor and enemy states, party membership and journal. The host contributes world state. The load path validates world restoration, captures previous world and logical state, restores the saved state, and attempts rollback if restoration fails. If rollback also fails, the error is explicit; it is not safe to promise universal recovery.

Normal save slots range from 1 through the configured maximum; slot 0 is autosave. `game.save.canSave` controls ordinary save access. Autosave is an exception. Loading from an empty slot returns false. A load in progress rejects another load; saving also returns false while the manager is busy. A storage failure is reported, and save returns false.

```js
async function checkpoint() {
  const ok = await game.save.save(1, { name: 'Checkpoint' });
  if (!ok) game.log('Checkpoint was not saved');
}
```

The example uses slot 1 and therefore overwrites that slot when successful. Use a deliberate slot policy in a real game. Save data must be serializable; do not store live node handles as persistent references. See [SaveApi](../reference/api/save.md).
