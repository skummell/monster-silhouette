# Monster Silhouette - Beta Player Guide (v0.1.0)

**Disclaimer:** This document includes spoilers for *Monster Silhouette* Demo content.
## About This Build 

This is the first closed beta build of *Monster Silhouette*'s demo. 

Everything described below under **What's in This Build** is implemented and testable. Everything not described there is either missing intentionally or not yet implemented. 

**Build Info** 

- **Version:** 0.1.0-beta (Demo Closed Beta Launch)
- **Release Date:** Dec 22, 2026
- **Platforms:** Windows, Linux, MacOS, Web (Desktop)
- **Developer Mode:** Enabled - all developer tools available 
- **Save Compatibility:** Not guaranteed across beta builds. Saves may not work in future builds. 

*Monster Silhouette* is a Desktop game. You may be able to get the web build running on mobile, tablet, or console, but full feature support is not guaranteed. 

A complete playthrough is expected to take somewhere around 30–45 minutes. This estimate is based on visual novel averages, accounting for the script's length and the additional time spent on interactions.

This guide is structured to let you know what "working" looks like. If something behaves differently from what's described here, it's a candidate for a bug report. If something described under **What's Not in This Build** doesn't exist, that's expected, do not report. 

Read **Before You Play** first - it lists choices and inputs that will carry and change how the rest of the playthrough goes. 

**Launch instructions**

1. Inside distribution bundle folder
2. Download correct file(s) inside according to your platform
    - (PC: Windows & Linux) `MonsterSilhouette-0.1.0-beta-pc.zip`
    - (MacOS) `MonsterSilhouette-0.1.0-beta-mac.zip`
	- (Web Host with Python) `MonsterSilhouette-0.1.0-beta-web.zip`
	- (Web Host with on Windows w/ Websitino) `MonsterSilhouette-0.1.0-beta-web/`
3. Unzip your zip file 
4. Enter unzipped folder and run build  
	 - Windows: Double click `MonsterSilhouette.exe`
	 - Linux: 
		1. Open terminal on folder (Right click file manager)
		2. Run: `chmod +x MonsterSilhouette.sh` 
		3. Then run: `./MonsterSilhouette.sh`
	- MacOS: Double click `MonsterSilhouette.app`
	- (Web) Run from web server 
		1. Open terminal on web build folder
		2. Check you have dependencies
			- (Local Host with Python) Python must be pre-installed
				- It's natively installed with MacOS & Linux
				- You need to install it yourself in Windows
			- (Local Host on Windows w/ Websitino) Requires `websitino.exe` 
				- Bundled if you downloaded `MonsterSilhouette-0.1.0-beta-web/`
				- Not included if you downloaded the `.zip` directly
		3. Run command to serve
			- (Local Host with Python)
				- Windows : `python -m http.server`
				- MacOS & Linux: `python3 -m http.server`
			- (Local Host with Websitino) `websitino.exe --index`
		 4. Open browser:
			  - (Python) `http://localhost:8000`
			  - (Websitino) `http://localhost:8123`

**Open terminal at a folder (shortcut)**
- Windows: 
	1. Right click file explorer while inside folder
	2. Select "Open in Terminal"
- Linux: 
	1. Right click file manager while inside folder
	2. Select "Open in Terminal" or "Open Terminal Here"
- MacOS:
	1. Right click folder in finder
	2. Select "New Terminal at Folder" or "New Terminal Tab at Folder"

**Relevant Links** 

[Itch.io Page](https://skummell.itch.io/monster-silhouette)
[Public Git Repo](https://github.com/skummell/monster-silhouette)
[Source Code Docs](https://skummell.github.io/monster-silhouette/)
[0.1.0 Beta Release Notes](https://github.com/skummell/monster-silhouette/releases/tag/v0.1.0-beta)
[Latest Beta Player Guide - Public Copy](https://skummell.github.io/monster-silhouette/beta/BETA-GUIDE/)
[Current Beta Player Guide - Public Copy](https://skummell.github.io/monster-silhouette/beta/BETA-GUIDE-0.1.0/) (If guide is deprecated)

## Game Info Guide 

**Core Characters**

- **Player Character**: "You". The character you get to make choices for. A Horror Mystery writer. 
- **Theo**: Player Character's best friend. You get to talk to him through multiple chat instances throughout the story (2-4). Chat Name: "And".
- **Victor**: Player Character's other close friend. Owns the tea lounge that is the main location of the core narrative of day 1. 
- **Mephisto:** Mysterious individual you meet at Victor's lounge. 
- **Your Manager**: Your manager and editor. You get to talk to her through a chat in Wrap Phase. Chat Name: "Golden Manager".

**Most Helpful Shortcuts:**

- **ESC** — Access Computer UI Menu (Game Menu). Exit game menus and apps from inside Game Menu. 
- **Click** — Outside range of interactables/buttons: Advances dialogue. 
- **Ctrl** — Skips dialogue while held down. 
- **H** — Hides user interface (All overlays included)
- **Wheel Up** — Rollback to earlier dialogue 
- **Wheel Down** — Rolls forward to later dialogue 

Refer to the **Help** screen for a list of all game native shortcuts and tips.

**Quick Menu Guide:**

Tooltips available on hover. 

- 💻 (Menu) — Open Computer UI Menu (Game Menu version of Computer UI)
	- Game Menu Hub 
	- Access to all meta screens through Dock Buttons 
		- (History, Save & Load, Preferences, Endings, About, Help)
	- Exit Game / Return to Main Menu through Power Off Button 
	- Access to app screens when buttons are unlocked
- ⇐ (Back) — Rollback through game
- ⇒ (Skip) — Skip dialogue
- ↺ (Auto) — Put dialogue on auto
- 🎞️ (History) — Check dialogue history 
- 💾 (Save & Load) — Load or Save the game 
- ⚙ (Preferences) — Change Game Preferences / Settings

For developer tools refer to **Developer Mode & Testing Tools** section in this guide. 

## Before You Play 

### Player Name 

When a game asks for you name, there are a few *special* names that are either guarded (you can't use them) or the True Name. Every other name works normally and won't unlock additional content that the True Name does. 

The True Name is **Caligo**. The handful of names rejected on purpose are: **Theo**, **Victor**, **Mephisto**, **Larissa**, **Omen**. As well as some variants of those names. If you type one of these, the game will respond with a message and ask for a different name. That's intended. A blank name will also not be accepted. 

Upon input the name will get formatted. It will be stripped of all non-alpha characters (anything that's not a letter). The first letter will become capitalized and all following letters will be turned lower case. 

### First Choice (Chat with Theo)

In the first choice you get to make in this game, each will set a flag that carries forward, locks and unlocks narrative and options. 

- **"Sorry. I was spacing out."** - Will set `ms.early_day = True`. Making it possible to arrive in the tea lounge early and unlock scenes with Victor before Mephisto arrives. 
- **"Must've been the wind."** - No flags set for the Demo of the game. 
- **"(Player Name) is currently not available"** - Will set `ms.suck_up = True`. This will unlock a trend of choices you can make while chatting with Theo in later conversations. 
- **"*Cough* Hypocrite."** - Will set `ms.theo_chat_volume = True` . Making Theo send additional chat messages throughout your day. 

Different playthroughs to see these play out are worthwhile. 

### Prep Phase Choices 

The clothing, wallet, and nap choices you make during Prep Phase carry into the rest of the day. Certain combinations trigger unique dialogue from characters later.

- **Top:** Dress Shirt or Thin Turtle Neck
- **Bottom:** Lightweight Cargo Pants or Dress Jeans
- **Wallet:** Take or Leave
- **Bed (if you woke up early):** Take a Nap or Go to Victor's Early

### Lounge Choices 

When talking to Mephisto you will unlock the two stats **Suspicion** and **Rapport**. Which will be incremented and decremented from based on your interactions with him. 

The **Suspicion** stat will affect the Player Character's attitude towards Mephisto and their narrative point of view in the story. 

The **Rapport** stat will affect Mephisto's attitude towards the Player Character. 

The flags are `ms.suspicion` and `ms.rapport` respectively. They go from `None` to `0-10`. You should not reach `0` in the Demo. If you do please report. 

## What's in This Build 

Each entry below has: 

- **Try:** what to do
- **Working looks like:** what a correct outcome should be
- **Report if:** what should be reported as a problem

### Computer UI

**Try:** Clicking app icons once they've been unlocked. Watch the time change. 

**Working looks like:** 

- Clicking an app icon with a hover tooltip opens the respective app screen above Computer UI. 
	- When apps are locked in the introduction you will not be able to access them. This is correct. 
- Clicking the Profile Icon opens Profile App. Clicking the Chat Icon opens Chat App. Clicking the Draft Icon opens Draft App. 
- You can exit Computer UI through time when relevant
	- A freeze will occur when you need to exit it manually 
	- The Menu version always has this button enabled. It will return you to the game without having to use the shortcut
- App exit buttons are disabled during required interactions. App exit buttons are enabled outside of required interactions
- Profile App functionality: 
	- Reflects the Player Name you chose.
	- Reflects increase and decrease of stats (Suspicion & Rapport) once unlocked.
	- Reflects your choice to carry wallet with you or not. 
	- Shows days until book deadline.
- Chat App functionality: 
	- Clicking a contact on the side panel opens the contact's respective chat box and has the contact's chat history in it, which you can scroll through. 
	- Contacts are locked until the first time you chat with them. 
	- Contacts are locked if you are actively chatting with one. 
- Draft App functionality: 
	- Tooltips for all Icons 
		- Toolbar and Settings bar icons do not have functionality besides tooltips
	- Up and down arrows correctly auto scroll accordingly through the file 
	- Draft File contents updates 
		- The contents are empty at the start
		- Updated content during interlude 1 when Player Character first writes into the Epilogue Draft. Single variant. 
		- Updated content during Monitor Click in Wrap Phase. Variant depends on your Suspicion Stat. 
- Dock Icons & Power Off 
	- Visible only when Quick Menu is hidden
	- Not interactable in game 
	- Always visible and always interactable in menu
	- `H` in game to hide Quick Menu and other overlays (Hint, Tooltips, etc) 
	- `ESC` to bring up menu

**Report if:** 

Exit is enabled during an interaction or when you do not need to manually exit the Computer UI. Exit is not enabled when you are in a freeze that requires you to manually exit. 

App functionality does not reflect **Working looks like**. 

You can access meta screens through dock buttons outside of Menu version of Computer UI. 
You can't access meta screens through dock buttons inside Menu version of Computer UI. 
### Prep Phase 

**Try:** Click around the bedroom. Open the wardrobe, choose a top and bottom, click **Dressed**. Click the laptop. Try the bed and the wallet too. Then click the key to leave.

**Working looks like:**

- All interctables should be clickable 
- Hovering a clickable prop shows its tooltip 
	- If it doesn't have a tooltip you can't interact with it
	- Interactable props: **Bed**, **Wallet**, **Wardrobe**, **Key**, **Laptop**
- Required interactions: Wardrobe, Laptop, Key 
- Optional interactions: Bed, Wallet
- **Key attempt hint:** if you click the key before completing required interactions, the hint will update from the generic one to one that tells you what's still needed before finishing the phase. 
- **Wardrobe:** opens as a panel over the bedroom. 
	- **Dressed** is not usable until both a top and a bottom are selected.
	- Clothing Sprites are all interactables 
- **Laptop**: Can be picked up at any point before leaving
- **Wallet:** optional — choice gets reflected in profile app; consequences in future narrative. 
- **Bed:** optional — script changes depending on whether you woke up early or not
	- If you wake up early, you can choose to take a nap.
		- This will cancel out `ms.early_day`. 
		- Changes when you arrive at the lounge.
- **Key**: Does not let you leave until the required interactions are complete.

**Report if:** 

A clickable prop does nothing while its disabler is off. Disabler should be on if you're in the middle of another interaction. If it's off and you can click a prop before finishing the current interaction, report it. This should not happen.

The Dressed button becomes usable with only one garment selected. 

The key lets you leave early. The hint never changes or points at the wrong next step. 
(Note: Hint will only change if you click key early)

### Lounge 

**Try:** Arrive at the tea lounge. Seat yourself. Talk to Victor. Talk to Mephisto. Respond to any choices that come up. Open the Chat App when you're notified.

**Working looks like:** 

- The arrival sequence plays; clicking the table seats the Player Character. 
- Victor's responses play through — narrative and attitude reflect your previous choices. 
- The Mephisto conversation plays through — what he says and what options you get may differ based on your earlier choices.
- Clicking the laptop during lounge events when it's interactable opens the Computer UI. 
- The lounge is where the main route variation shows up — different choices produce different content

**Report if:** Chat buttons are unresponsive during Chat lounge events. Your choices are not accurately recorded and reflected in narrative.

### Wrap Phase 
  
**Try:** Interact with the table, bed, the monitor, the bed, and the medical paper. Sit through the monitor chat sequence.

**Working looks like:**

- Interactables gated by others.
- Hovering a clickable prop shows its tooltip.
	- If it doesn't have a tooltip you can't interact with it
	- Interactable props: **Table**, **Monitor**, **Bed**, **Medical Paper** 
- Required interactions: Table, Monitor, Bed 
- Optional interactions: Medical Paper 
- **Sleep attempt hint:** if you click the bed before completing required interactions, the hint will update from the generic one to one that tells you what's still needed before finishing the phase. 
-  **Table:** click sequence — key, then wallet, then laptop, then done. Each stage updates the hint. After the final stage, the table locks and the monitor unlocks.
- **Monitor:** becomes clickable only after the table's final stage.
- **Monitor chat sequence:** check your draft (it reflects your suspicion-based route variant), then chat with Theo and Your Manager in any order. After the chat ends, exit Computer UI via the time button on the status bar.
- **Medical Paper:** optional — clicking it shows an easter egg for the Player Character inside.
- **Bed:** Does not let you sleep until the required interactions are complete.

**Report if:** 

A clickable prop does nothing while its disabler is off. Disabler should be on if you're in the middle of another interaction. If it's off and you can click a prop before finishing the current interaction, report it. This should not happen.

Interactable is interactive before the conditions have been met. Interactable is still interactive after it should have been locked. 

You can exit Computer UI before Monitor interaction is completed. 
You can't exit Computer UI after Monitor interaction is completed. 

Bed lets you sleep early. The hint never changes or points at the wrong next step. 
(Note: Hint will only change if you click bed early)
### End of Day 1 

**Try:** Complete Wrap Phase and click forward. 

**Working looks like:** The screen goes black after Wrap Phase is completed. The words "THANK YOU FOR PLAYING" shows up in the dialogue box. After you advance past that, you return to the main menu. 

**Report if:** You're stuck in the bedroom after finishing the day. The thank-you message doesn't appear. You don't return to the main menu.

### Rollback / Rollforward 

**How to test:**
- **Scroll up** — rollback
- **Scroll down** — roll forward
- **Back button** (quick menu) — rollback

**Working looks like:** Rolling back and forward through the story preserves state correctly. Flags, screens, disablers, chat buffers, and freeze states should all restore to how they were at that point.

**Pay particular attention at these moments:**

- **Freezes** — when a lightbulb hint is on screen, rollback/forward should still work cleanly
- **Prep Phase** and **Wrap Phase** — interactable scenes are the most state-heavy part of the build. Test rollback/forward through clicks here especially
- **Pauses** — timed pauses are the most likely place for rollback to fail. If rollback or rollforward doesn't work at a pause, press **D** to open Interactive Director and check whether it's a timed pause that's causing the issue

**Report if:** State doesn't match after rolling back. Buttons that were enabled become disabled (or vice versa) incorrectly. A scene shows the wrong state. A click was duplicated or skipped during forward. Chat history duplicates or loses messages. Any timed pause blocks rollback or rollforward.

**Dev Comment:** This feature is what delayed the Beta Release and had me going crazy to work around engine limitations and restructure the Prep and Wrap Phases after the semester ended. Please make sure this shit works. Begging you as the Developer. :,< Look at my tragic tears. 

### Freezes & Hints

**Try:** During any point where a lightbulb hint is visible, click the lightbulb icon to toggle the hint. Try clicking buttons nearby or pressing keys to advance. Follow hint when unsure of what to do. 

**Working looks like:** During a freeze, most buttons are disabled to prevent you from diverging from the current objective. The hint tells you what to do. Hints clear or update as you complete one or multiple objectives.

**Report if:** A button that should be disabled is enabled during a freeze — for example, if you can exit a location before its objective is complete. Or the hint doesn't update when you complete a step.
## What's Not in This Build 

**Not yet implemented — planned before official demo release / in later beta builds:**

- Warning screen
- Custom loading screen
- Wallpapers for Computer UI home screen and lock screen
- Asset updates (character sprites, etc.)
- Audio Integration  
	- Sound Effects
	- Background Music 
- Additional polish
	- Clock time changes after 8:30 PM
		- Timestamps print multiple times for 8:30 PM in wrong timing due to this
		- Chat timestamps will be corrected once clock changes are added 
	- Scene Transitions 
	- Clean up of some scenes 
	- Proper end message 
	- Day progression 
	- Notifications when you're not already inside of Computer UI 

**Not planned for the demo:**

- Tutorial
- Upgrades to Meta Screens (History, Save & Load, Preferences, Endings, About, Help)
- Full new gameplay features beyond what's listed under **What's in This Build**
- More script / narrative content (expansion of Day 1, Day 2+)
- Larger library of sprites / assets (character / props)
- Endings 
- In web version the input screen is not customized. This is an engine limitation. 

**Save compatibility:** Saves are not guaranteed to work across beta builds. When a new beta is released, start a fresh save.
## Developer Mode & Testing Tools 

Developer mode is **on** for this build. All Ren'Py developer tools are available.

**Shortcuts:**

- **Shift+D** — Developer Menu. All developer tools are accessible from here.
	- Useful viewers
		- Variable Viewer 
		- Persistent Viewer
- **D** — Interactive Director. Shows the script line that's executing, including filename and line number. Useful for reporting exact locations.
- **Shift+O** — Developer Console.

For deeper documentation on Ren'Py's developer tools: https://www.renpy.org/doc/html/developer_tools.html

### Using Console 

#### Console Commands — Read-Only 

The following commands only read state. Safe to use freely while testing. 

**Check current value of a variable:** `variable_name`

All variables that are reassigned after initialization have a `ms.` store prefix. 

**Check all button states:** `button_disabler_status()`

Prints every button type and button id along with whether it's currently disabled. Use this first if a button isn't responding — it will tell you whether it's intentionally disabled or actually broken.

**Check a specific button or button type:** 

```python
button_disabled(button_type)
button_disabled(button_id)
button_disabled(button_type_or_id, report=True)
```

Without an argument, checks the global disabler. With a button type or button id, checks that specific target. Primary types and IDs you might check:

- **Types:** 
	- `app_button` — For App Icon buttons, which open app screens 
	- `app_exit` — For App Exit buttons, which close app screens 
	- `contact_button` — For all contact buttons 
	- `prep_busy`, `wrap_busy` — For bedroom interactables during Prep and Wrap Phases respectively 
	- `closet_busy` — For closet interactables (Clothing sprites & Dressed button)
	- `lounge_busy` — For lounge interactables (Laptop only for now)
- **IDs:**
	- App Icon buttons: `app_name + "_app"`. Eg. `"profile_app"`. 
		- Same thing as the screen name for each app. 
	- App Exit buttons: `app_title`. Eg. `"Profile"`
	- Contact buttons: Contact names (Only Theo's and Manager's contacts will be relevant)
		- `"And"` for Theo. Variable shortcut: `chat_t.name`
		- `"Golden Manager"` for Manager. Variable shortcut: `chat_l.name`
	- Wrap Phase buttons: Wrap Phase Interactables 
		- `"Night " + tooltip`

`report=True` prints a detailed report explaining which disabler level is responsible for the status. 

**Check if a screen is showing:** `renpy.get_screen(screen_name, layer="master")`

In game, all screens that are part of the scene will be in the `master` layer. 

Use this to verify what's currently active in the scene. 

Screen names can also be checked in Interactive Director (**D**) when a `show_screen "screen_name"` statement first runs to show the screen. 
#### Console Commands — State-Altering

The following commands alter the game's state or flow. **Using them will produce a state that may not match the story position.** Flags that would have been set by skipped content will be unset. Scene elements may be in the wrong state. Screen tracking for rollback and roll forward may be off sync. Any bug you then report may be a consequence of the changed state rather than an actual real issue in the build 

**Do not use these unless you are certain you know what you're doing. If you do use one, please note in your bug report that you used it.**

**Jump / call — heavily discouraged:** 

```python 
jump <label>
call <label>
```

Moves the script pointer to a different label, bypassing everything in between. Flags set by the skipped content remain unset. The state after a `jump` does not correspond to any natural playthrough.

If you need to reach a later point in the story, save files and the Skip feature produce much more realistic state.

**Screen / scene manipulation — not for testing:**

```python 
renpy.show_screen(...)
renpy.hide_screen(...)
renpy.scene(...)
```

Changes what's displayed on the layer specified (or `screen` layer by default) without going through the Scene System. Screens shown this way don't have their associated disablers or support of other systems correctly applied, and many things may behave unexpectedly as a result.

**Variable assignment — only if you're certain:** `variable_name = value`

Directly assigns a variable. Only appropriate if you know exactly what the variable does and how it's supposed to be gated by other flags. Variables interact with each other — setting one without setting the others that depend on it will produce inconsistent state.

**Reload the script — not useful during this beta:** `reload`

Reloads the game's script code. The code won't change while you're testing, so this has no benefit during the beta. The shortcut version is **Shift+R**. 

#### Advice on Using the Console

Use read-only commands as you please for your own convenience if you want to be more aware of the internal state of the code. You can use `watch(command)` to pin a command return to the right upper corner of the screen and it will stay there after you close console. 

The only state-altering commands you might want to touch is **variable assignment** — but only if you're certain you know what it does and how it should be properly gated. If you're not aware of how a variable works in relation to other variables, don't touch assignment.

**Playing the game linearly is the most optimal testing strategy.**

### Viewers

Two read-only inspection tools open from the Developer Menu (**Shift+D**). Neither changes anything — they just show current values. Close with the **Return** button.

Both are snapshots taken at the moment you open them. If values have changed since, close and reopen to see the new values.
#### Variable Viewer

**What it is:** A list of the game's variables and their current values, sorted alphabetically, one per line in `name = value` form.

**What it shows:**
- Every variable that has been changed at least once since the game started — the variables that actually hold state. In this build that includes variables all variables with the `ms.` prefix.
- Values in Python form: 
	- `True`/`False` for booleans, numbers as numbers, strings in quotes, lists/dicts in `[...]`/`{...}` notation. 
	- Long values are truncated.
- Variables that were changed earlier but are no longer in the store show as `= deleted`. The **Hide deleted / Show deleted** button toggles them.
- Internal variables whose names begin with a single underscore (for example `ms._in_chat_block`, `ms._chat_contact`, `ms._current_hint`) are hidden from the list.
- `nvl_list` (the live chat buffer) is hidden from the list.

You can check all variable current values through console by entering the variable name. Including any variables hidden from the variable viewer. 

**Things worth checking with it:**

- After naming yourself: `ms.player_name` matches what you typed after formatting; `ms.true_name` is `True` only if you named yourself **Caligo**.
- After the first chat choice: exactly one of `ms,early_day`, `ms.suck_up`, `ms.theo_chat_volume` or none should be `True`.
- During Prep Phase: `ms.wallet_on_person`, the clothing flags (`ms.semiformal_top`/`ms.contour_top`, `ms.many_pockets`/`ms.heavy_pants`), `ms.top_selected`, `ms.bottom_selected`, `ms.closet_clicked`, `ms.laptop_clicked`, `ms.key_attempted`, and `ms.ready_to_leave` (only after the key is clicked with all required interactions complete)
- Lounge - Seating Down: `ms.seated_in_lounge` is `True` after clicking the table
- Stats: `ms.suspicion` and `ms.rapport` — `None` until unlocked
- `ms.deadline` — starts at 7 and stays throughout demo

#### Persistent Viewer

**What it is:** The same kind of list, but for `persistent` data — values that are not tied to a save slot. Persistent data survives across saves, new games, and restarts.

**What it shows:**
- Fields on the `persistent` object, one per line in `name = value` form, sorted alphabetically.
- Underscore-prefixed fields (Ren'Py's own bookkeeping — seen text, preferences, etc.) are hidden, same as the Variable Viewer.
- No deleted-entry tracking, so there is no Hide/Show deleted button.

**In this build:** Currently not relevant. *Monster Silhouette* only has one persistent variable — 
`player_endings`. Endings have not been implemented so it should always `= 0`. 
## Feedback 

While playing, please note or comment on:

- Anything that doesn't behave like the **Working looks like** descriptions in this guide
- If anything noted in **Report if** happens 
- Anything that feels like it didn't happen "correctly" even if you can't put your finger on why
- Moments where rollback/rollforward caused odd behavior
- Freezes where a button that should be disabled was clickable, or a hint was unclear
- Times when the hint didn't make sense or didn't update
- Computer UI system and related apps — natural, usable, confusing?
- Any "this should exist but doesn't" moments — something you expected but didn't see
	- This is where your opinion matters more than whether any mechanics are working correctly.
	- Feedback here is more important than whether it's actually feasible. 
	- Whether these things can be implemented into the game at all is a separate matter. 
	- Some may not be added to the demo but could potentially be added later on in the game development. 

You don't need to test every path. One full playthrough is more valuable than reaching three different endings via only shortcuts.

## Bug Report Template

Copy and fill out this template for any bugs you find: 

```markdown
**Build:** 0.1.0-beta

**Platform:**
**Browser (if Web):**

**Player name / flags:**
(Refer to Before You Play — list the choices you made if you're not sure. This section talks about the flags and special inputs.)

**Where in the story:**
(Include the Interactive Director file + line number if you can — press D to see it.)

**What happened:**

**What you expected to happen:**

**Steps to reproduce:**
1.
2.
3.

**Rollback unsuccessful? What's not working correctly (optional):**

**Screenshot / video / console error (optional but encouraged):**

**Approx. time played (optional — highly encouraged if you finished a full playthrough):**
(Please mention whether it was an uninterrupted playthrough or not.)
```

Send bug reports through the same channel you received this build through.
## Beta Rules 

- **Do not share the build without permission.** This closed beta is for invited testers only.
- **Do not stream playing the beta-build.**
- **Recordings should be kept in a closed circle** — not shared publicly.
- Once the official demo comes out, you will have first access to it a few hours before it's publicly released. Once it's officially released, you can post recordings and stream playing the official demo.

Thank you for helping test. 

Every bug you find, every "wait, was that supposed to happen?" question, and every bit of feedback goes directly toward making the final demo the best it can be.

— Mel (SkumMell)