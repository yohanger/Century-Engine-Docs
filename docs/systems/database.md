---
title: "Database and narrative state"
sidebar_position: 10
---

Database describes reusable game records, not the current state of every instance. An item record can define a key, while the inventory records whether the current party owns that key. A switch can express that a door is unlocked without changing the item definition.

| Section ID | Purpose |
| --- | --- |
| `actors`, `classes` | Characters and progression definitions. |
| `skills`, `items` | Skills and consumable or usable records. |
| `weapons`, `armors` | Equipment definitions. |
| `enemies`, `states` | Enemy and state records. |
| `commonEvents` | Reusable narrative logic. |
| `quests`, `lore` | Quest and document definitions. |

Global switches and variables belong to the logical game state; self-switches address a particular Event. Names are resolved through project data. Author-defined messages and names are not translated automatically when the editor language changes. Localization has its own text keys.

System settings include title, initial gold, currency, initial party, maximum item count (default 99), save slots (default 20, range 1–99), default save UI and optional scene autosaving. Slot 0 is the autosave slot. Saving project resources and saving a player's game are different operations.

### Design a key pickup

Create an item record for a key. Configure an Event or appropriate Gameplay Object to reference it. On pickup, use an inventory command and a switch or self-switch to record the one-time interaction; a later event page can display a different state. Test both first and repeated interaction; the second must not award another key unless intended.

See [Events](events.md), [saving](persistence.md), and [command reference](../reference/events/index.md).
