---
title: "Step by step: a horror short with cutscenes"
sidebar_position: 2
---

You are going to build “Alone Until Midnight”, a short first-person horror game. You are home alone at night, your mum texts you, so does somebody else, the power goes out and an intruder walks in. If he catches you, you lose. If you hide in time, you survive.

The style is that of home-alone horror shorts told through phone messages. The story, house, texts and sounds are original and you may reuse them.

![Cutscene: the intruder comes in through the kitchen door.](/img/midnight-break-in-en.png)

**Downloads**

- [Starter project](pathname:///downloads/Alone-Until-Midnight-Start-1.0.0-EN.lfproj): the house, lights, sounds, player and intruder figure. It has no film cameras, events or rules. Follow the steps with this one.
- [Finished project](pathname:///downloads/Alone-Until-Midnight-1.0.0-EN.lfproj): the result, to compare when something does not match.

**What you will learn**

| Step | You build | You use |
|---|---|---|
| 1–2 | The state of the game | Database |
| 3–4 | An opening with three cameras | Camera3D and Timeline |
| 5 | The start and the messages | Events and phone |
| 6–7 | The door and the power cut | Node Script and saving |
| 8 | The break-in | Four cameras and node animation |
| 9–10 | The chase and the defeat | Script, signal and Game Over |
| 11 | The hiding place and the ending | Three cameras and animated lights |

Keep the names written as `code`: the scripts find nodes and switches by that name.

## Step 1. Open the house and walk

1. In the Hub choose **Add > Import Project…** and select the downloaded `.lfproj`. Do not use **Import Folder…**: it only accepts a folder that already contains a `project.lfproj`.
2. The project appears with the text **No Associated Folder**, which is normal. Select it and press **Open Editor**.
3. The system asks for a folder. Choose any, for example your games folder: the editor creates a subfolder inside it, saves the project there and opens it.
4. Press **F5**. Move with WASD and look with the mouse. Click the game view if the mouse does not respond.
5. Walk around the house and press **F5** again to leave.

![The house from above: kitchen, bedroom, hall and living room.](/img/midnight-house-en.png)

The kitchen, with the back door, is at the far left. The bedroom, with the wardrobe, is at the far right. The hall crosses the house and ends at the fuse box, to the west. You start in the living room. The ceiling is hidden in the picture; you will see it in the project.

**Check:** you can walk from the living room to the kitchen and the bedroom without going through walls.

## Step 2. Create the three switches

The game only has to remember three facts.

1. Open the **Database** and go to **Switches and Variables**.
2. Type `Power cut` in 0001, `Intruder inside` in 0002 and `Hidden` in 0003.
3. Press **Accept**.

![The three switches in the Database.](/img/midnight-switches-en.png)

**Check:** when you reopen the window, the three names are still in that order.

## Step 3. Place the cameras

A cutscene with several cameras is a list of cuts between Camera3D nodes. First you place the cameras, then you decide when each one is live.

1. Click an empty spot so nothing is selected.
2. Open **Create**, search for `camera`, choose **Camera** and press **Create**.
3. In the Inspector change the **Name**, the position and rotation under **Transform**, the **FOV °**, and set **FOV Axis** to **Horizontal**. Leave **Main Camera** unchecked.
4. Repeat for every row.

| Name | Position | Rotation | FOV | Parent |
|---|---|---|---|---|
| `cam-street` | -5, 1.4, 15.2 | 0.5, -26.11, 0 | 60 | |
| `cam-hall` | 5.4, 1.9, 0.3 | -3.51, 88.49, 0 | 70 | |
| `cam-living` | -1.4, 1.5, 2 | -8.9, -120.58, 0 | 65 | |
| `cam-fuse` | -4.9, 1.55, 0.35 | -7, 70.71, 0 | 55 | |
| `cam-yard` | -7.2, 1.7, -11.6 | -4.57, -153.43, 0 | 60 | |
| `cam-kitchen` | -1.3, 1.7, -1.6 | -6.23, 36.87, 0 | 65 | |
| `cam-mask` | 0.05, 1.6, -0.95 | 1.2, 176.99, 0 | 50 | `Intruder` |
| `cam-low` | 0.3, 0.75, -1.15 | 32.25, 165.38, 0 | 65 | `Intruder` |
| `cam-wardrobe` | 5.5, 1.5, -4.4 | -6.68, 121.83, 0 | 70 | |
| `cam-corner` | 0.4, 2.4, -1.4 | -14.3, -56.89, 0 | 75 | |
| `cam-end` | -7, 2.6, 18 | -4.5, -31.61, 0 | 60 | |

`cam-mask` and `cam-low` are children of `Intruder`: drag them onto it in the Scene tree **before** typing their position, because those values are relative to the parent. They then follow him anywhere and always keep him in frame.

![A selected camera, with its framing in the preview.](/img/midnight-camera-en.png)

**Check:** when you select `cam-kitchen`, the preview shows the back door. Adjust any framing you like.

## Step 4. Assemble the opening with three cameras

### The cuts

1. Open **Window > Timeline**. With nothing selected, press **Create** and call it `Opening`.
2. In the Inspector set **Duration (s)** to 12 and the letterbox, labelled **Barras de cine (%)**, to 12. Keep **Block Gameplay Input** checked: it locks the player during the scene.
3. Right-click the track area and choose **Add camera shot > cam-street**.
4. Select the shot and type **Start (s)** 0 and **Duration (s)** 4.5 in the Inspector.
5. Add the other two on the same track, one after another.

| Shot | Start | Duration |
|---|---|---|
| `cam-street` | 0 | 4.5 |
| `cam-hall` | 4.5 | 3.5 |
| `cam-living` | 8 | 4 |

![The menu that adds a shot with any of the cameras.](/img/midnight-add-shot-en.png)

When a shot starts exactly where the previous one ends, you get a hard cut. When they overlap, they blend.

### Camera movement

Each camera is a node, so you animate it like any other.

1. Select `cam-street` in the scene.
2. Right-click the track area and choose **Add track**, then the node track. Its **Position** track appears.
3. Right-click that track, choose **Add Key Here** and type the time and position in the Inspector.
4. New keys already use Ease In Out until the next one, so the camera starts and stops gently.

| Camera | First key | Last key |
|---|---|---|
| `cam-street` | 0 s: -5, 1.4, 15.2 | 4.5 s: -2.4, 1.4, 13.6 |
| `cam-hall` | 4.5 s: 5.4, 1.9, 0.3 | 8 s: 3.6, 1.9, 0.3 |
| `cam-living` | 8 s: -1.4, 1.5, 2 | 12 s: -0.5, 1.4, 2.5 |

### Subtitles and sound

1. Add a commands track. On it, choose **Add Key Here** and press **Edit Commands…** in the Inspector.
2. Insert **Subtitle** with its text and seconds, and uncheck the wait option so the scene does not stop.
3. For sound, add the audio track of the `Wind` node at second 0 and `Hum` at 4.5.

| Time | Subtitle | Seconds |
|---|---|---|
| 0.8 | Friday, 11:40 p.m. | 3 |
| 4.8 | Your parents are out until midnight. | 2.8 |
| 8.6 | You are home alone. | 2.8 |

![The finished opening: shots, movement, subtitles and sound.](/img/midnight-timeline-en.png)

**Check:** turn on **Preview** and press play. You see the three cuts with their movement.

![The first shot of the opening, seen in Play.](/img/midnight-opening-en.png)

Some labels in this panel still appear in Spanish when the editor is in English.

## Step 5. Start the scene and send the messages

1. Open **Create**, search for `event`, create an **Event** and call it `Opening`. Place it at 0, 0, 8.
2. In the Inspector set **Participant** to `Player`. An event that starts by itself needs to know who it affects; without this it does not run.
3. Press **Edit Pages and Commands…** and set the **Trigger** to **Autorun**. In **Options**, set **Input during event** to **Free**: the player can walk while the messages arrive. The Timeline still locks the controls on its own.
4. Insert these commands with **Insert Command…**:

| # | Command | Values |
|---|---|---|
| 1 | Screen fade | To black, 0 s |
| 2 | Screen fade | From black, 1.5 s |
| 3 | Play Timeline (Cutscene) | `Opening`, wait |
| 4 | Wait | 1 s |
| 5 | Script (JavaScript) | First message |
| 6 | Wait | 3 s |
| 7 | Script (JavaScript) | Second message |
| 8 | Self Switch | A = ON |

Each message reaches the phone with one line:

```js
game.messages.send('mum', 'We are leaving the restaurant. Did you lock the back door?', { name: 'Mum' })
```

```js
game.messages.send('mum', 'Please check it. The one in the kitchen.', { name: 'Mum' })
```

5. Press **+** to add page 2. Check the **Self Switch A** condition, set the trigger to **On Signal** and leave it without commands. It is the “already happened” page.
6. Press **OK**.

On an autorun page the self switch always goes last: it changes the page and cancels whatever comes after it.

![The phone with the messages, opened with Tab.](/img/midnight-phone-en.png)

**Check:** press F5. After the opening two notifications arrive, and **Tab** opens the conversation. You can also skip the scene with the button at the top right, labelled **Omitir**.

## Step 6. Make the house react

A single script applies the switches to the house: lights, flashlight, door and goal. Because it reads the state, it is also right after loading a game.

1. In **Project**, right-click the `Scripts` folder, create a **Node Script (.js)** and call it `House.js`.
2. Paste this code and save.
3. Select the `House` node that holds the walls, not the scene root of the same name, and add the script under **Node Scripts > Add Script**.

```js title="House.js"
const goals = {"lock": "Lock the back door in the kitchen.", "fuse": "Reset the fuse box at the west end of the hall.", "hide": "HIDE. Wardrobe, bedroom."};
const houseLights = ['living-light', 'kitchen-light', 'bedroom-light', 'hall-light'];
let last = '';

function goal() {
  if (game.switch('Hidden')) return '';
  if (game.switch('Intruder inside')) return goals.hide;
  if (game.switch('Power cut')) return goals.fuse;
  return goals.lock;
}
function _process() {
  const cut = game.switch('Power cut'), inside = game.switch('Intruder inside'), hidden = game.switch('Hidden');
  const state = [cut, inside, hidden].join();
  if (state === last) return;
  last = state;
  for (const name of houseLights) game.node(name).light.on = !cut || (inside && name === 'hall-light');
  game.node('flashlight').light.on = cut && !hidden;
  game.node('back-door').rotation = [0, inside ? -100 : 0, 0];
  game.emit('tutorial.status', goal());
}
```

**Check:** in Play the goal “Lock the back door in the kitchen.” appears and the flashlight is off.

## Step 7. The door, the stranger and the power cut

1. Create an **Event** called `Lock the door` at -4.5, 0, -5.2. The name is shown on screen next to the E key.
2. Open it, set **Action Range** to 1.6, keep the trigger on **Action Button** and set **Input during event** to **Free**.
3. Insert the commands:

| # | Command | Values |
|---|---|---|
| 1 | Play Sound | `Switch.wav` |
| 2 | Show Text | Locked. (Thought, 2 s) |
| 3 | Wait | 1.5 s |
| 4 | Script (JavaScript) | Stranger, message 1 |
| 5 | Wait | 4 s |
| 6 | Script (JavaScript) | Stranger, message 2 |
| 7 | Wait | 2.5 s |
| 8 | Play Sound | `Switch.wav` |
| 9 | Switch | `Power cut` = ON |
| 10 | Wait | 1 s |
| 11 | Show Text | The power is out. (Thought, 3 s) |
| 12 | Self Switch | A = ON |
| 13 | Save Game | Fixed slot 1 |

```js
game.messages.send('stranger', 'I saw you lock it.', { name: 'Unknown number' })
```

```js
game.messages.send('stranger', 'You should have looked outside first.', { name: 'Unknown number' })
```

4. Add an empty page 2 with the **Self Switch A** condition, as in step 5.

In every **Show Text**, choose **Dialogue** in the **Widget** field. If you leave it on “None”, the event stops with an error when it reaches the text.

For these two texts, set **While Shown** to **Thought: the player keeps moving** and type the seconds in **Duration (s)**. A thought goes away by itself and does not stop the player. Leave **Dialogue** when you want the player to stop and press a key, as in the ending.

The save at the end is the point of return: if you lose, you come back here and not to the beginning.

![The thirteen commands of the door.](/img/midnight-event-door-en.png)

**Check:** when you lock the door the two messages arrive, the house goes dark, the flashlight turns on and the goal changes.

![The hall in the dark, lit only by the flashlight.](/img/midnight-dark-en.png)

## Step 8. The break-in, with four cameras

Create another Timeline, `Break in`, 10 seconds long with a 12% letterbox.

| Shot | Start | Duration | What it tells |
|---|---|---|---|
| `cam-fuse` | 0 | 1.6 | The fuse box, up close |
| `cam-yard` | 1.6 | 2.8 | Somebody walks to the door |
| `cam-kitchen` | 4.4 | 3.6 | The door opens and he comes in |
| `cam-mask` | 8 | 2 | His face |

Now move the intruder and the door. Add a node track for `Intruder` and another for `back-door`; on the latter, change **Property** to rotation. For the intruder, set the interpolation of each key to Linear.

| Node | Keys |
|---|---|
| `Intruder`, position | 0 s and 1.6 s: -4.5, 0, -9 · 3.8 s and 5.8 s: -4.5, 0, -6.7 · 7.8 s and 10 s: -4.5, 0, -4.8 |
| `Intruder`, rotation | 0 s and 10 s: 0, 180, 0 |
| `back-door`, rotation | 0 s and 4.8 s: 0, 0, 0 · 6 s: 0, -100, 0 |

Two consecutive keys with the same value are a pause: the intruder stands at the door while it opens.

| Time | Track | Content |
|---|---|---|
| 0.4 | Audio | `Switch` |
| 1.8 | Audio | `Wind` |
| 2 | Commands | Subtitle: The lock. Someone is turning the lock. (2.2 s) |
| 4.6 | Audio | `Creak` |
| 8 | Audio | `Sting` |
| 8.2 | Commands | Subtitle: Hide. (1.6 s) |

![Break in: four shots over the movement of the intruder and the door.](/img/midnight-timeline-break-in-en.png)

Launch it from the fuse box:

1. Create an **Event** called `Fuse box` at -5.3, 0, 0, with a range of 1.6.
2. Page 1: trigger **On Signal**, no commands. It cannot be used before the power cut.
3. Page 2: condition **Switch** `Power cut`, trigger **Action Button** and three commands: **Play Timeline** `Break in` with wait, **Switch** `Intruder inside` = ON and **Self Switch** A = ON.
4. Page 3: condition **Self Switch A**, trigger **On Signal**, no commands.

![Page 2 of the fuse box, active only during the power cut.](/img/midnight-event-fuse-en.png)

The last page whose conditions are met wins. That is why the order is before, during and after.

**Check:** without the power cut the box offers nothing. With it, E launches the scene and the goal becomes hiding.

## Step 9. The chase

1. Create the node script `Intruder.js` and paste the code.
2. Add it to the `Intruder` node.

```js title="Intruder.js"
const speed = 1.9, reach = 0.9;
const doors = { kitchen: [-3, -1], bedroom: [3, -1], living: [0, 1] };
let caught = false, stride = 0, before = null;

const room = ([x, , z]) => z > 1 ? 'living' : z < -1 ? (x < 0 ? 'kitchen' : 'bedroom') : 'hall';

// Next point: straight if they share a room; otherwise through the right door.
function next(from, to) {
  const a = room(from), b = room(to);
  if (a === b) return [to[0], to[2]];
  const [x, z] = doors[a === 'hall' ? b : a], side = Math.sign(z);
  if (a === 'hall') return Math.abs(from[0] - x) > 0.2 ? [x, 0] : [x, z + side * 0.6];
  return Math.abs(from[0] - x) > 0.2 ? [x, z + side * 0.6] : [x, 0];
}
function swing(delta) {
  const [x, , z] = node.worldPosition;
  const moved = before ? Math.hypot(x - before[0], z - before[1]) : 0;
  before = [x, z];
  stride += moved * 5;
  const angle = moved > 0.0005 && moved < 0.5 ? Math.sin(stride) * 28 : 0;
  game.node('intruder-leg-left').rotation = [angle, 0, 0];
  game.node('intruder-leg-right').rotation = [-angle, 0, 0];
}
function _process(delta) {
  swing(delta);
  if (!game.switch('Intruder inside')) { caught = false; return; }
  if (caught || game.switch('Hidden') || game.input.controlMode !== 'free') return;
  const player = game.node('Player').worldPosition, here = node.position;
  if (Math.hypot(player[0] - here[0], player[2] - here[2]) < reach) {
    caught = true;
    game.emit('caught');
    return;
  }
  const [x, z] = next(here, player);
  const dx = x - here[0], dz = z - here[2], length = Math.hypot(dx, dz) || 1;
  const step = Math.min(length, speed * delta);
  node.position = [here[0] + dx / length * step, here[1], here[2] + dz / length * step];
  node.rotation = [0, Math.atan2(-dx, -dz) * 180 / Math.PI, 0];
}
```

The intruder goes from room to room through the doors. He walks at 1.9 metres per second and you at 2.7: you can escape if you do not stop. When he is less than 0.9 metres away he emits the `caught` signal and stops chasing.

**Check:** after the cutscene he walks towards you. Nothing happens yet when he reaches you.

## Step 10. Get caught and lose

1. Create the Timeline `Caught`, 3.6 seconds long, with a 12% letterbox.
2. Add the shots `cam-low` (start 0, duration 1.1) and `cam-mask` (start 1.1, duration 2.5).
3. Add the audio `Sting` at 0 and `Heart` at 1.1.
4. Create an **Event** called `Caught` at 0, 0, 9 and set **Participant** to `Player`.
5. On its page set the trigger to **On Signal** and type `caught` as the custom signal.
6. Insert **Play Timeline** `Caught` with wait and **Change HP / Energy**: actor 1, HP, subtract 9999.

![The event that listens for the signal and removes the HP.](/img/midnight-event-caught-en.png)

You do not have to program the defeat. When the whole party has no HP left, the engine opens Game Over. The starter project already selects it in `House.gamemanager`, as the Game Over presentation; in a project of your own you have to assign it there.

![Close-up of the intruder when he catches you.](/img/midnight-caught-en.png)

![The defeat screen with its two options.](/img/midnight-game-over-en.png)

The engine's own Game Over texts are in Spanish: **Continuar** is Continue and **Terminar** is Quit.

**Check:** let him catch you. **Continuar** takes you back to the power cut, with the house dark and the intruder outside.

## Step 11. Hide and survive

Create the Timeline `Hidden`, 17 seconds long with a 12% letterbox.

| Shot | Start | Duration | What it tells |
|---|---|---|---|
| `cam-wardrobe` | 0 | 8 | You watch him approach through the slats |
| `cam-corner` | 8 | 4.6 | He looks at the wardrobe and leaves |
| `cam-end` | 12.6 | 4.4 | The street and the sirens |

| Node | Keys |
|---|---|
| `Intruder`, position | 0 s: 3, 0, 0 · 2.6 s: 3, 0, -2.2 · 5 s and 9.4 s: 4.1, 0, -4 · 12.4 s: 3, 0, -1.4 · 17 s: 3, 0, 0 |
| `Intruder`, rotation | 0 s and 2.6 s: 0, 0, 0 · 3.2 s and 5 s: 0, -32, 0 · 5.8 s and 9 s: 0, -90, 0 · 9.6 s and 17 s: 0, -203, 0 |
| `cam-end`, position | 12.6 s: -7, 2.6, 18 · 17 s: -5, 2.6, 17 |

For the sirens, animate the energy of the `police-red` and `police-blue` lights: alternate 0 and 3 every 0.35 seconds from second 8.6, one opposite to the other, with cut interpolation.

| Time | Track | Content |
|---|---|---|
| 0, 3 and 6 | Audio | `Heart` |
| 0.5 | Commands | Subtitle: Do not breathe. (2.4 s) |
| 5.2 | Commands | Subtitle: He is right there. (2.4 s) |
| 8.6 and 12.6 | Audio | `Siren` |
| 13 | Commands | Subtitle: The sirens came at 11:58. (3.4 s) |

And the wardrobe event:

1. Create an **Event** called `Hide` at 4.5, 0, -4.4, with a range of 1.6.
2. Page 1: trigger **On Signal**, no commands.
3. Page 2: condition **Switch** `Intruder inside`, trigger **Action Button** and these commands:

| # | Command | Values |
|---|---|---|
| 1 | Switch | `Hidden` = ON |
| 2 | Play Timeline (Cutscene) | `Hidden`, wait |
| 3 | Show Text | You survived the night. End of the tutorial. (Widget: Dialogue) |
| 4 | Screen fade | To black, 1.5 s |
| 5 | Script (JavaScript) | `game.ui.quit()` |

`Hidden` is set first so the chase stops before the scene starts.

![The intruder seen from inside the wardrobe.](/img/midnight-hidden-en.png)

**Check:** reach the wardrobe before he does and press E. In the final text, the first E completes the sentence and the second one closes it; the screen fades and Play ends.

## Step 12. Play both endings

Save the project and go through this list in one sitting:

- [ ] The opening has three cuts and can be skipped.
- [ ] The door turns the house dark and saves the game.
- [ ] The fuse box launches the break-in.
- [ ] If you stand still, he catches you and Game Over appears.
- [ ] **Continuar** returns to the power cut.
- [ ] If you run to the wardrobe, you see the ending.

If something fails, open the **Console**:

| What you see | Usual cause |
|---|---|
| “no triggering participant or assigned CharacterBody3D” | **Participant** is missing in `Opening` or `Caught` |
| “el rol dialogue requiere un recurso de presentación” | A **Show Text** has no **Dialogue** widget selected |
| The screen stays black at the start | The self switch of `Opening` is not the last command |
| The intruder does not follow you | The script is not on `Intruder`, or a switch has another name |
| The player dies and nothing appears | Game Over is missing in the GameManager |

## Make it yours

- Change `speed` in `Intruder.js`: 1.6 is forgiving and 2.4 is cruel.
- Replace the box figure with an animated model, as a child of `Intruder`.
- Add messages the player can answer. See [phone and PC](../systems/devices.md).
- Add another room and its door to the `doors` table.

The finished project has been played in the editor's Play mode in both languages, including defeat, continue and ending. The exported game has not been tested; before publishing it follow [game export](../distribution/game.md) and [test your game](validation.md).
