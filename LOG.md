# Build Log 

## Overview

This file is an extensive Build Log and Change Log for Monster Silhouette as a project. 

Includes changes to repo tracked project files, untracked project files & other game development progress. 

Logs are divided by date ranges, then specific dates. 
<br>
If something is under a date range rather than a specific date it means it was worked on multiple days within that date range rather than a specific day corresponding to a single date.

A heading 3 (usually a date range, sometimes a specific date) is considered a log entry. 
<br>A heading 4 underneath it is considered a log sub-entry.

Refer to repo **[commits](https://github.com/skummell/monster-silhouette/commits/main/)** for specific dates, times and changes on finalized code edits, fixes & etc on tracked project files mentioned in the logs. 


Not every commit is made as soon as every change is completed.
<br>
(**Note:** Repo commits only start as of Sep 21, 2026.)

For an overview of the Project itself or any major latest updates on it, refer to **[`README.md`](README.md)** instead.

For a detailed Documentation on the project's source code, refer to **[Monster Silhouette - Source Code Docs](https://skummell.github.io/monster-silhouette/)** instead.

## Log relevant files

(Includes folders & files not provided in Git Repo)

(**Note:** Not all folders nor all files inside folders are named in trees. This is a log relevant ONLY overview of file trees.)

### Project Files

  ```
  monster_silhouette/
  ├── docs/
  ├── game/
  │   ├── audio/
  │   ├── gui/
  │   │   ├── computer_ui_assets/
  │   │   │   ├── home_screen/
  │   │   │   ├── meta_screen/
  │   │   │   ├── scrollbars/
  │   │   │   └── scrollbars/
  │   │   └── placeholders/
  │   ├── images/
  │   │   ├── background_assets/ 
  │   │   │   ├── bedroom/
  │   │   │   ├── lounge_looking_in/
  │   │   │   └── lounge_seating_down/
  │   │   └── placeholders/
  │   ├── script/
  │   │   └── demo/
  │   │       ├── demo_book_drafts/
  │   │       │   ├── demo_book_draft0.rpy
  │   │       │   └── demo_book_draft1.rpy
  │   │       ├── demo_choices/
  │   │       │   ├── demo_chat_volume_only_choice.rpy
  │   │       │   ├── demo_choice1.rpy
  │   │       │   ├── demo_choice2.rpy
  │   │       │   ├── demo_choice4.rpy
  │   │       │   └── demo_early_day_only_choice.rpy
  │   │       ├── demo_interludes/
  │   │       │   ├── demo_interlude1.rpy
  │   │       │   ├── demo_interlude2.rpy
  │   │       │   └── demo_interlude3.rpy
  │   │       ├── demo_prep/
  │   │       │   ├── demo_bed_click.rpy
  │   │       │   ├── demo_closet_click.rpy
  │   │       │   ├── demo_key_click.rpy
  │   │       │   ├── demo_laptop_click.rpy
  │   │       │   └── demo_wallet_click.rpy
  │   │       └── demo_intro.rpy
  │   ├── custom_systems.rpy
  │   ├── gui.rpy
  │   ├── images_def.rpy
  │   ├── options.rpy 
  │   ├── screens.rpy 
  │   └── script.rpy
  ├── LOG.md (CURRENT FILE!)
  └── README.md 

  ```

### Engine Files

  ```
  renpy-8.6.2-sdk/
  └── renpy/
      └── common/
          ├── 00gamemenu.rpy
          └── 00action_menu.rpy

  ```

### Game Design Document (GDD) Files 
  
  ```
  Monster Silhouette/
  ├── Art Assets/
  │   ├── Concept Art/
  │   ├── Final Assets/
  │   └── Placeholder Art/
  ├── Characters/
  ├── Game Mechanics/
  ├── Locations/
  ├── Releases/
  └── Script/
  ```

## Logs 

### Aug 25-30, 2026

- Brainstorming & Premise 
- Full Demo Script
- Game Warning Categorization 

### Sep 01-04, 2026

- Concept Art 
    - UI Design 
    - Backgrounds (2 Locations, 3 Backgrounds)
    - Prop Sprites
        - Laptop Sprites
        - Wallet Sprite
        - Drink Sprite I
- Minor Script Modifications

#### Sep 03, 2026 

- Custom Unified Save & Load Screen 

#### Sep 04, 2026 

- Custom Game Screen (In-Game Computer UI)
    - Layout 
        - Using Placeholder UI Elements
    - Functional Meta Buttons 
- New Concept Art 
      - More Background Props
      - Clothing Sprites
      - Profile Pics

### Sep 05-06, 2026

- Meta Screen Bugs & Fixes
    - Content Area Padding & Positioning Fix
    - Scrollbar Formatting Fix
    - Game Menu Key Binding to Custom Game Screen 
    - Game Menu Key Menu Navigation Fixes

- Engine Files Modification (For Full Bug Fix)
    - Files Modified : 
        - `00gamemenu.rpy`
        - `00action_menu.rpy`
    - Custom Show Callable for Menu version of Computer UI 
        - `ShowHome()` - Creates a new context between game and meta menus
        - When you ESC inside Meta Menu you opened from the Computer UI menu you correctly return to the Computer UI menu instead of skipping it and returning to the game directly 
    - Screenshot Timing Tweak 
        - Computer UI Menu no longer shows up in the Save Screenshot

### Sep 07, 2026 

- New & Updated Concept Art 
    - UI Design  
        - Player Name Enter Screen
        - Chat Notifications
    - Bedroom Background Update 
        - Sticky Notes Prop 

- Player Name Input
- Script Files Separation / Organization 
- Suppress Overlay Fix for Home Menu Screens (00gamemenu.rpy)

### Sep 08-13, 2026 

- Last New Concept Arts for Demo
    - Background Art
        - Computer UI  
            - Lock Screen 
            - Home Screen
        - Starting Screen
        - Loading Screen
    - Drink Sprite II
    - Character Designs 
        - Victor 
        - Mephisto
        - Sketch Ups (Special Features Conceptualization)
            - Theo 
            - Manager (Larissa)

- Save Delete Key Mapping 

### Sep 14-21, 2026 

- Internal States Initialization

- New Custom Screen(s)
    - App Screen 
        - Template Screen 
        - Sets: 
            - App Window Background
            - App Header 
              - App Title
              - Functional Exit Button
            - App Main Content Area
            - Optional Toolbars
    - Layout for 3 Other Screens (Using Placeholder UI Elements)
        - Profile App Screen 
        - Chat App Screen 
        - Draft App Screen

- Formatting Bugs Fix 
    - Transform & Style Dynamic Implementation for Meta Screens & App Screens

- Project Proposal Presentation Slides

### Sep 22-28, 2026

- Update Meta Screens 
    - Ending Gallery Screen 
      - Locked End`ings Version

- New Custom Screen(s)
    - Computer UI Lock Screen (computer_ui_locked)

- Bugs & Fixes 
    - Status Bar Elements & Navigation Dock - Hide & Show Fix
    - Show screens on scene layer during script (show_scene)
    - Show app screens (modal) on scene layer during script (show_app)
    - Intermidant Save_Load Screenshot when called through Computer UI Menu - Prevented
        - Engine File Modified: 00gamemenu.rpy
    - Fix ESC shortcut when App called in Master Scene 
        - Prevent it from hiding App 
        - Let it function like a normal Game Menu Action

- Narrative Script Progression
    - Day 1 - Introduction 
        - In Progress (Just Before First Chat Interaction)

- Usable Bedroom Background Progression 
    - 1 Point Perspective
    - Completed: 
        - Desk Set Up 
    - In Progress: 
        - Bookshelf

- Technical Additions 
    - Tooltips Added 
    - Player Name Validation Added 
    - Key Binding for QuickSave and QuickLoad

- Project Proposal Report 

#### Sep 22, 2026

- Status Bar Update 
    - Inner Layout
    - Display Date & Time
        - Time Display functions as textbutton to return to game when inside computer_ui_menu
    - Set as Overlay Screen
- Dynamic Scaling of Window & Elements
    - Stretches Elements
    - Needs modifications when certain elements are added

#### Sep 23, 2026

- Layout of Computer UI Locked 
    - Using Placeholder UI Elements
    - Display Date & Time 
    - Display Player Name

### Sep 29-30, 2026 

- New File: `custom_systems.rpy`
    - Custom Statements & Utility Functions to work with Game Systems 
    - Current Statements: 
        - Utility Functions Transfered into Statements
            - `show_scene "screen"`
            - `show_app "screen"` - App Exit Button Functionality Blocked By Default 
                - `show_app_e "screen"` - New! (Enabled App Exit Button Functionality)
            - `hide_app "screen"`
        - New Statements:
            - `chat_start "contact"`
            - `chat_end "contact"`
    - Current Functions: 
        - `show_scene(screen)`
        - `show_app(screen, disable=False)`
        - `hide_app(screen)`
        - `get_chat_entries(contact)`

- Chat App Functionality 
    - Contact Panel
        - Scrollable
        - Contact Item Buttons
            - Set Active Contact 
    - Active Chat Box 
        - Scrollable
        - Activates Chat Box linked to Active Contact 
        - Chat Log 
            - Chat System
                - Store Script lines that correspond to Chat conversation 
                    - Custom Statements: `chat_start "contact_name"` & `chat_end "contact_name"` 
                        - Track Beginning and End of Chat Conversation inside of Script through Rollback History point ranges (length at start & end)
                        - Store History Ranges inside of a List of Chat Ranges linked to a Contact (contact_name)
                - Read Chat History: `get_chat_entries(contact_name)` 
                    - Pull from Roll History 
                    - Filter by recorded ranges & NVL
            - Display NVL Lines in Chat Box 
        - Chat Bubbles 
            - Display NVL Lines in Chat Bubbles
                - Chat History
                - Live Chat 
            - Chat Bubble Background: 
                - Sent Chat Bubbles for Player Character (Right Aligned)
                - Receive Chat Bubbles for other characters (Left Aligned)

#### Sep 30, 2026 

- Project Proposal Presentation

- Chat App Bugs & Fixes
    - Bubble Padding & Text Container
    - Scrollable Fixes
        - Auto Scrolls with Script Progression
        - Opens scrolled to the end
    - Seamless switch between Live Script & Updated Chat History Rendering
        - Render Live Chat if NVL Script not Empty 
        - Clear NVL Script 
            - When: 
                - Chat Box is activated again 
                - Or on Chat App Hide 
            - If: 
                - No longer in Chat Block

### Oct 1, 2026

- Narrative Script Progression
    - Script Files (not included in Repo) - `script/demo/`
        - `demo_intro.rpy`
        - `demo_choices/demo_intro.rpy` - New File!
        - `demo_interludes/demo_interlude1.rpy` - New File!
    - Completed Script Dialogue Implementation
        - Day 1 - Introduction
        - Day 1 - First Choice 
    - Not Completed: 
        - Game System Implementations Within Script
        - Day 1 - First Interlude 
            - Stopped Before Prep Phase

### Oct 2-7, 2026 

- Default Scheduled Times of Day Dictionary Variable
    - `clock` variable
    - Format:
        - `occasion`: 
            - default: wake_up, break, lounge_arrival, lounge_closes
            - early time: wake_up, break, lounge_arrival
            - special event: lounge_closes
        - `clock[occasion]` - for default time for `occasion` 
        - `clock["early"][occasion]` - for early time for `occasion`
        - `clock["special"][occasion]` - for special event time for `occasions`
    - Implemented clock variable usage to change time during set periods on script instead of manual assignment

- Bugs & Fixes
    - Window Hiding Bug on a transparent transformed window (`nvl_window`) 
        - Get rid of transform 
        - Overide nvl_window style to be fully transparent & Dialogue + Name text to be transparent
            - No Background 
            - Transparent Text Color (#000000)
    - Accidental use of `||` in if conditions 
        - Changed to `or`
    - New Fix for Date Pushed Left or Right Based on Whether Time is 3 or 4 digits long
        - Text Container with correct sizing and right align on time
    - Return Bug on `demo_intro.rpy` after swapping label orders
        - Add explicit `return` at the end of `demo_intro` label
    - Chat Contact Panel @ Scrollable Error Formatting Content Style Bug
        - Viewpoint Height & Width Setting Parameter Implementation
        - Fix Padding with Test & Try for Height / Width Assignment
    - Chat Auto Scroll Bugs
        - Issues: 
            - Not scrolling past time stamp
            - Lag after first interactable nvl line
        - Fixes: 
            - Assign id to scrollable viewport & let yinitial=1.0 handle the auto scrolling 
            - Fix lag with `ranged` `ui.adjustement` assigned to `adj`

- Major File Update: `custom_systems.rpy`
    - Tweaks to existing functions and statements 
      - `show_app_e` - No longer exists! 
      - `show_app(app_screen)` - No longer takes a `disable` parameter!
          - Button disabling will be handled with the Button Disabler System from now on!
    - New Functions!
        - `button_disabled(button=None, report=True)`
        - `button_disabler_status(global_btn=True, btn_type=True, btn_id=True, disabled=True, enabled=True, inline=False)`
        - `disable_global()`
        - `enable_global()`
        - `disable_all()`
        - `enable_all()`
        - `disable_type(button_type)`
        - `enable_type(button_type)`
        - `disable_all_type(button_type)`
        - `enable_all_type(button_type)`
        - `disable_id(id)`
        - `enable_id(id)`
    - New Statements!
        - All Button Disabler System Custom Statements (Check below ↓)

- Button Disabler System
    - Variables: 
        - `disable_buttons` - Universal (boolean) disabler for all buttons that can be disabled
        - `disabled_button_types` - Universal (boolean) disablers per button type
        - `disabled_button_ids` - List of individual disabled buttons
        - `valid_button_ids` - List of all valid button ids, linked to their button types that can be disabled
    - Custom Statements: 
        - Disable or enable all Buttons
            - `disable_global`, `enable_global`, `disable_all`, `enable_all`
        - Disable or enable all Buttons of button_type
            - `disable_type "button_type"`, `enable_type "button_type"`, `disable_all_type "button_type"`, `enable_all_type "button_type"`
        - Disable or enable Button with button_id
            - `enable_id "button_id"`, `disable_id "button_id"`
    - Debugger Functions:
        - `button_disabled()` - boolean check whether global disabler, button type or button name is currently disabled or not, receive a report in console about where the status is originating from and any inner flag details behind the status, by default
        - `button_disabler_status()` - console function that prints an organized list of button disablers' status
        - Extensive documentation on comments above functions for their usage and optional parameters!

- Usable Bedroom Background Progression 
    - Concept Art 2.0 Completed!
        - Closed: 
            - Position of all elements
            - All props / elements included in background
        - For next Concept Art: 
            - Perspective Fix
            - Settle on a Color Palette

#### Oct 4, 2026 

- Player Character Mascot Concept Design

#### Oct 5, 2026 

- Chat App Polishes 
    - Chat App Timestamps 
    - Chat App Online Status

#### Oct 6, 2026 

- Template Screens for all button types that can be disabled
    - `app_button` - New Template Screen!
    - `app_exit` - New Template Screen!
    - `contact_button` - Name changed! (From contact_item to contact_button)

- Clock Dictionary (`clock`) Variable Update
    - New Occasions added!
        - default: work, mephisto_arrival, mephisto_leaves
        - early time: work

#### Oct 7, 2026 

- Partial implementation of Button Disabler System
    - Button sensitivity blocked: 
        - if condition testing button disabled status

### Oct 8, 2026 

- New Button Disabler Variable!
    - `app_to_exit` - Dictionary List Mapping App Buttons IDs to their correspondent App Exit Buttons IDs

- Button Disabler System Implementation
    - In other Game Systems' Statements (`custom_systems.rpy`) d
        - `show_app` - auto-disables corresponding exit button 
        - `hide_app` - auto-enables corresponding exit button
        - `chat_start` - disables all contact buttons then enables corresponding contact button
        - `chat_end` - auto-enables chat exit button
    - In Script Files (`script.rpy` & `script/*.rpy`)
        - Comments updated on disabling actions from other statements called
        - Disable Buttons are all levels then enable app exit buttons at `start` of script 
        - Enable Profile App Button after first time Profile App is shown and hidden in script (`demo_intro`)
        - Enable Chat App Button when Chat Icon is meant to be clickable (`demo_intro`)
        - Disable Chat App Exit Button after Chat Box Activates (`demo_intro`)
            - In preparation for Click Implementations 
        - Enable Draft App Button when Draft App is meant to be clickable (`demo_interlude1`)

- Styled Exit Disabled Warning for Computer UI Menu when you open an app whose exit buton is disabled

- Bugs & Fixes: 
    - `_game_menu_screen` with wrong screen name 
        - Fix: 
            - Switched to `computer_ui_menu`
    - Hover events prevented by `sensitive False`
        - Fix: 
            - Swapped `sensitive False` with `NullAction` for hover events to still work but button do nothing when disabled
    - Stuck in `computer_ui_menu` when exiting with ESC after opening a app
        - Fix: 
            - `game_menu` key on computer_ui_menu now fully exit back to game/scene 
            - `[Return(), Return()]` action instead of a single `Return()`
    - `active_contact` cleared when returning to game during chat block if Chat App opened & exited at least once from computer_ui_menu
        - Fix: 
            - Wrap on hide action in a if for in_chat_block
            - Clears active_contact only if False (not on chat block)
    - Profile App Exit Button disabled by enable Chat exit button inside of hide_app "chat_app" statement 
        - Due to triggering empty set conditional 
            - Which adds all buttons of button type to disabled id except enabled id
        - Fix: 
            - Added additinal if condition
            - Conditional only triggers if button type disabler is on

### Oct 9-13, 2026 

- Moved button disabler variables from `screen.rpy` to `custom_systems.rpy`

- Major File Update: `custom_systems.rpy`
    - Variable Tweaks 
        - Change assignment from default to init python
            - `valid_button_ids`, `app_to_exit`
    - New Functions!
        - `freeze_until(flag_name)`
        - `flag_check(flag_name)`
        - `app_open(app_screen)`
        - `contact_open(contact_name)`
    - New Statements!
        - All Freeze System Custom Statements (Check below ↓)

- Freeze System 
    - Overlay Screen for Freeze Hint (`freeze_hint_display`)
    - Variables: 
        - `flag_conditions` - Dictionary conditions mapped to flag names
        - `freeze_hint` - Dictionary of freeze hints mapped to flag names
        - `_current_hint` - Hint for current Freeze Block
    - Custom Statements: 
        - `freeze_until "flag_name"` - Pause script until condition assigned to flag_name is met

- Add Freeze Conditions dynamically 
    - Based on already logged app screens and contact names (`valid_button_ids`)
        - Use `app_button` and `contact_button` keys' values to dynamically add `[app]` and `[contact]` conditions
- Add Freeze Hints dynamically 
    - Based on already logged app screens, app names, and contact names
        - Use `valid_button_ids`, `contact_button` key values to dynamically add `[contact]` hints
        - use `app_to_exit` keys and values to dynamically add `[app]` hints

- Freeze System Implementation: 
    - Script Implementation: 
        - `demo_intro.rpy`
            - Freeze until Chat is opened 
            - Freeze until And contact is open 
        - `demo_interlude1.rpy`
            - Freeze until Chat is closed 
            - Freeze until Draft is opened
            - Freeze until Draft is closed

### Oct 14-21, 2026 

- Usable Bedroom Background Completed 
    - 1 Point Perspective
    - Elements: 
        - Desk Set Up 
            - Wallet, Key, Laptop Sprites detachable
        - Wardrobe / Closet 
        - Bookshelf 
        - Bed

- Interactable Bedroom Scene
    - `bedroom` - New screen!
    - `wardrobe_panel` - New screen!

- Narrative Script Progression
    - Script Files (not included in Repo) - `script/demo/`
        - `demo_intro.rpy`
        - `demo_choices/demo_intro.rpy` 
        - `demo_interludes/demo_interlude1.rpy`
        - `demo_prep/` - New Folder!
          - `demo_bed_click.rpy` - New File!
          - `demo_closet_click.rpy` - New File!
          - `demo_key_click.rpy` - New File!
          - `demo_laptop_click.rpy` - New File!
          - `demo_wallet_click.rpy` - New File!
    - Completed Script Dialogue Implementation
        - Day 1 - Introduction
        - Day 1 - First Choice 
        - Day 1 - Bed Click 
        - Day 1 - Wallet Click 
        - Day 1 - Laptop Click 
        - Day 1 - Key Click
        - Game System Partial Implementations Within Script
            - Single Condition Freeze Implemented
            - Expanding Freeze System
    - Not Completed: 
        - Game System Implementations Within Script
            - Prep Phase Freeze 
            - Prep Phase Click System 
            - Closet Click System       
        - Day 1 - First Interlude 
            - Stopped in the middle of Prep Phase
            - Day 1 - Closet Click (Incomplete)
        - Remaining Demo Script 
        - Polishes

- Freeze System Update!
    - Integrate Prep Phase into Freeze System 
    - Freeze System now supports dynamic hints 

#### Oct 21, 2026 

- Game Mode System 
    - Switch from script progression to other game modes
        - Makes use of the Freeze System
    - Custom Statements: 
        - `prep_phase` - Turns on Prep Phase Game Mode
    - Game Modes: 
        - Prep Phase Game Mode 
            - Variables: 
                - `key_attempted` - Prep Phase Hint gater (Track whether key has been clicked at least once)
                - `closet_clicked` - Freeze sub condition (Track whether closet click has been successfully completed)
                - `laptop_clicked` - Freeze sub condition (Track whether laptop has been clicked)
                - `top_selected` - Gates `closet_clicked`
                - `bottom_selected` - Gates `closet_clicked`

- Scene System Update! 
    - Support for modal screens without correspondant app exit buttons
        - `show_panel` - New Statement!
        - `hide_panel` - New Statement!

### Oct 22-24, 2026 

- Debugging Prep Phase Game Mode
    - Bugs & Fixes
        - Freeze Breaks 
            - Call Scripts in new context 
            - New issue : Closing off `wardrobe_panel` early
                - Open `wardrobe_panel` from button directly instead of calling in script
        - Interaction Overlaps & Incosistencies + Script Loops & Overlaps
            - Fix all variable settings in `bedroom` screen
            - Implement Button Disabler to `bedroom` interactables
            - Implement Button Disabler to `wardrobe_panel` interactables
    - Polishing (`bedroom` and `wardrobe_panel` screens)
        - Add Tooltips 
        - Fix up formatting and styling
    - Additional Prep Phase Testing
    - Working out kinks
        - Closet Script updates with select lines
        - Full integration with Button Disabler System
            - Matching button type disablers for `bedroom` and `wardrobe_panel` buttons
            - Toggle them with `disable_type` and `enable_type`
            - Check status with `button_disabled` for disabler in screen functionality

- Button Disabler System Update!
    - `prep_busy` - New button type disabler!
    - `close_busy` - New button type disabler!

- Game Mode System Update!
    - `prep_phase(clicks)` function minor adjustments 
    - Prep Phase Game Mode Functions
        - `open_wardrobe(click_map)` - Toggle on Bedroom Buttons Disabler & open Wardrobe with closet scripts if any 
        - `close_wardrobe()` - Close Wardrobe & toggle off Bedroom Buttons disabler
        - `call_prep_script(label)` - Call Script (label) in new context & toggle Bedroom Buttons Disabler
        - `call_prep_closet_script(label)` - Call Script (label) in new context & toggle Closet Buttons Disabler

- Scene System Update! 
    - New Variables! 
        - `valid_notif_screen` - Dictionary for valid screen names to be used for `show_notif`
    - New statements!
        - `show_notif "notif_screen" kwarg "value"` - Show a notification screen, supports kwargs

- Notification Screens 
    - `notif_button` - New template screen!
    - `chat_app_notification` - New screen! 
    - Implemented into script using `show_notif` statement 

- Draft System 
    - Record Draft Variations & write into Book Transcript
        - Variables: 
          - `transcript_log` - logs tuples of (draft_number, draft_version) incrementing number and version string 
          - `_book_transcript` - Store book transcript up to current point in story 
      - Custom Statements: `write_draft "ver"` & `transcript_line "text"`
          - Store new draft number version inside of a List of Transcript Logs linked to a Chapter (ch="epilogue")
          - Call corresponding label for draft version linked to a Chapter (ch="epilogue)
          - Store lines as paragraphs linked to a Chapter (ch="epilogue) so they can be used for Draft App content 
    - Read Book Transcript: `print_transcript(ch="epilogue)`
      - pulls from `_book_transcript[ch]`
    - Draft App Screen Update 
        - Prints book_transcript into main content area 
        - `draft_file` - New screen!
        - Toolbar Layout 
        - Auto Scroll
            - Top of file 
            - Bottom of file
        - Toolbar tooltips

- Narrative Script Progression
    - Script Files (not included in Repo) - `script/demo/`
        - `demo_intro.rpy`
        - `demo_book_drafts/` - New Folder!
            - `demo_book_draft0.rpy` - New File!
            - `demo_book_draft1.rpy` - New File!
        - `demo_choices/demo_intro.rpy` 
        - `demo_interludes/demo_interlude1.rpy`
        - `demo_prep/` 
            - `demo_bed_click.rpy`
            - `demo_closet_click.rpy` 
            - `demo_key_click.rpy` 
            - `demo_laptop_click.rpy` 
            - `demo_wallet_click.rpy` 
    - Completed Script Dialogue Implementation
        - Day 1 - Introduction
        - Day 1 - First Choice 
        - Day 1 - First Interlude
            - Day 1 - Bed Click 
            - Day 1 - Wallet Click 
            - Day 1 - Closet Click 
            - Day 1 - Laptop Click 
            - Day 1 - Key Click
        - Day 1 - Book Draft 0
        - Day 1 - Book Draft 1 
    - Game System Implementations Within Script
        - For Scripts with Dialogue Implementation Completed
            - Scene System Implemented
            - Button Disabler System Implemented 
            - Single Condition Freezes Implemented
            - Prep Phase Mode Implemented 
            - Draft System Implementated
    - Not Completed: 
        - Remaining Demo Script 
            - Choices 2-7 + Unique Choices
            - Interludes 2-4
            - Wrap Phase 
            - Closing 
        - Polishes

### Oct 25-31, 2026 

- Extensive Source Code Documentation in `docs/`
    - Source Code Documentation ready to launch
    - Covers all of source code so far

### Nov 1-4, 2026 

- Project Mid-Term Progress Report 

- Cleaning up screen styles 
    - Standardize stylization for screens
        - Set numbers as `define` variables if they are relavant in using for multiple places
        - Make use of `config.screen_width` when relevant
        - Use aligns and percentages when possible 
        - Make use of style's `is` for repeating styles like `clipping True`
    - Additional screen styling tweaks
        - Button sizes 
        - Container positioning 
        - Etc
    - Screens touched: 
        - All Computer UI Screens 
        - All App Templates 
        - Meta Screen Template
        - All Meta Screens
        - All App Screens
        - All Overlay Screens
        - Notif Screens 
        - Game Mode Screens

- `gui.rpy` updates 
    - Meta Screen Styling variables

- `ending_gallery` screen update 
    - activate endings ending grid layout 

- `about` screen update 
    - Added content
    - `options.rpy` : `gui.about`

- `help` screen update
    - New help guide "MS-Controls"
    - New screen `controls_help` !
        - Monster Silhouette controls help guide 
        - Added keybindings 
        - Added how to work with hints

- `profile_app` screen update 
    - Deadline Widget Content Layout & Hook up 
    - Wallet Tracker Content Layout & Hook up 
    - Stat Tracker Content Layout & Hook up

#### Nov 1, 2026 

- Documentation First Launch (v1.0.0)

- Documentation Patch Release (v1.0.1)

### Nov 5-8, 2026 

- Usable Lounge - Looking In Background Completed 
    - 1 Point Perspective
    - Elements: 
        - Counter
        - Table & Chairs
        - Kitchen Door
        - Background Props (Tea Pot, Tea Bags, Tea Cups, Bonsai)

- Tooltip Hover Debugging & Update
    - Debugging: 
        - Remove Tooltip from App Grid
        - Move into its own screen 
        - Use in `computer_ui_menu` and `app_screen` for rendering inside of game menu which has suppress overlay
    - New screen `tooltip_hover`!
        - Overlay Screen 
        - Styles : 
            - prefixes: 
                - `tooltip` (default)
                - `profile_preview` (Chat Contact Button profile tag lines)
                - `wardrobe_select` (Hover on clothing sprites)
                - `bedroom_tooltip`
            - suffixes: 
                - `_frame`
                - `_text`
        - Bugs & Fixes
            - Tooltip Style Delay from Game to Game Menu 
                - Extra checks 
                    - Check for `computer_ui_menu` in style checks
                    - Separate by `screen` check if `computer_ui_menu` and `master` otherwise
            - Tooltip Focus picking up Game in Game Menu 
                - Set `computer_ui_menu` to `modal True`
    - New variable `tooltip_content`
        - Dictionary 
        - For long tooltips (Profile Previews & Wardrobe Selections)
        - Call in buttons instead of a long tooltip line right inside button 

- New screen : `dock_button`
    - Template Screen 
    - For Navigation Dock - Meta Screen Access Buttons 

- New screen : `bedroom_interactable`
    - Template Screen 
    - For Interactable Bedroom Sprites 
    - Bugs & Fixes: 
        - Clicks not Disabled : overlapping interactions 
            - Interact should go before script call 

- New screen : `clothing_sprite`
    - Template Screen 
    - For Clothing Sprites inside of Wardrobe Panel 

- Minor File Update: `custom_systems.rpy`
    - New Prep Phase Variable!
        - `clothing_sprites` - Dictionary mapping clothing sprite names to clothing sprite flags 
    - New Prep Phase Functions
        - `get_clothing_info(sprite_name)` - Fetch sprite_name flag and category
        - `get_same_category_flags(sprite_name)` - Fetch the Flags for sprites of the same category as sprite_name except sprite_name flag itself

- Source Code Documentation Update in `docs/`
    - Added documentation covering all relevant logs and changes since last update

#### Nov 8, 2026 

- Documentation Minor Release (v1.1.0) 

- Minor File Update: `options.rpy`
    - Build configuration updated

### Nov 9-10, 2026 

- `bedroom` screen update 
    - Give loose images containers 
    - Give containers styles to control size and position neatly
        - Put widths and heights in `gui.rpy` to reuse

- Interactable Lounge - Looking In Scene
    - `lounge_look` - New screen!
    - `lounge_click` - New screen! 

- Game Mode System Update!
    - `lounge_arrival` - New Statement!
    - Lounge Arrival Game Mode - New Game Mode!
        - Variables: 
            - `seated_in_lounge` - Gates Lounge Arrival End

- Button Disabler System Update!
    - `lounge_look_busy` - New button type disabler!

- Freeze System Update!
    - `lounge_seated` - New Condition & Hint!

- Starting Screen Background Sketch 

- Narrative Script Progression
    - Script Files Updates (not included in Repo) - `script/demo/`
        - `demo_interludes/`
            - `demo_interlude1.rpy` - Calls Second Interlude at the end now
            - `demo_interlude2.rpy` - New File!
    - Dialogue Implementation in Progress
        - Day 1 - Second Interlude
    - New Game System Implementations Within Script !
        - Lounge Arrival Mode Implemented

- Usable Lounge - Seating Down Background Progression 
    - 1 Point Perspective
    - Completed: 
        - Table & Chairs 
    - In Progress: 
        - Door 
        - Props
        - Background

- Organizing Concept Art to clean up for Placeholder & Final Asset Development

#### Nov 9, 2026 

- Documentation Patch Release (v1.1.1)

#### Nov 10, 2026  

- Documentation Patch Release (v1.1.2)

### Nov 11-12, 2026

- Usable Lounge - Seating Down Background Completed 
    - 1 Point Perspective
    - Elements: 
        - Table & Chairs 
        - Door & Wind Chime 
        - Windows 
        - Laptop Sprite

- Interactable Lounge - Seating Down Scene
    - `lounge_sit` - New screen!
        - Uses `lounge_click`

- Button Disabler System Update!
    - `lounge_look_busy` type disabler renamed to `lounge_busy`

- Narrative Script Progression
    - Script Files Updates (not included in Repo) - `script/demo/`
        - `demo_interludes/`
            - `demo_interlude2.rpy` - Updated & Completed 
            - `demo_interlude3.rpy` - New File!
        - `demo_choices/`
            - `demo_early_day_only_choice.rpy` - New File!
    - Newly Completed Dialogue Implementation 
        - Day 1 - Second Interlude
        - Day 1 - Early Day Only Choice 
    - Dialogue Implementation in Progress
        - Day 1 - Third Interlude
    - New Game System Implementations Within Script !
        - Lounge Arrival Mode Implemented & Updated 

### Nov 13-14, 2026 

- `custom_systemr.py` Update!
    - Freeze System Update! 
        - `open_ui` - New Condition & Hint!
        - `prep_done_condition()` - Function added back with `prep_phase`
        - `lounge_seated_condition()` - Function added back with `lounge_arrival`
        - `computer_ui_open()` - New Function!
    - Game Mode System Update!
        - `lounge_event` - New Statement!
        - Loung Arrival Game Mode Updated 
            - `click_map` support
            - Now shows `lounge_sit` after freeze ends
        - Lounge Event Game Mode - New Game Mode!
            - 1. Enable Lounge Clicks 
            - 2. Open `lounge_sit` scene with optional `click_map`
            - 3. Detect Lounge Event & perform related freezes 
            - 4. Disable Lounge Clicks 

- `lounge_look` now accepts a `click_map`

- Narrative Script Progression
    - Script Files Updates (not included in Repo) - `script/demo/`
        - `demo_interludes/`
            - `demo_interlude3.rpy` - Updated & Completed 
        - `demo_choices/`
            - `demo_choice2.rpy` - New File!
            - `demo_choice3.rpy` - New File!
            - `demo_choice4.rpy` - New File!
            - `demo_chat_volume_only_choice.rpy` - New File!
    - Newly Completed Dialogue Implementation 
        - Day 1 - Second Choice 
        - Day 1 - Third Choice 
        - Day 1 - Fourth Choice 
        - Day 1 - Chat Volume Only Choice
        - Day 1 - Third Interlude
    - New Game System Implementations Within Script !
        - Lounge Event Mode Implemented 

### Nov 15-18, 2026 

- Victor's Design Finalized 

- `custom_systems.rpy` Update!
    - Freeze System Update!
        - `laptop_unfocus` New Hint & Condition
        - `open_ui` condition change from checking `computer_ui` to checking `computer_ui_mini`
    - Game Mode System Update!
        - `lounge_event` update 
            - Use `excute_show_menu` on `chat_app` after the App Open Freeze to ensure exit button is disabled

- `computer_ui_mini` New Screen!
    - `computer_ui` variant 
    - `lounge_sit` updated to open it instead of `computer_ui`

- `status_bar` Screen update 
    - Time is conditionally a button that shows `lounge_sit`:
        - When in `computer_ui_mini` variant and all apps are closed

- Narrative Script Progression
    - Script Files Updates (not included in Repo) - `script/demo/`
        - `demo_interludes/`
            - `demo_interlude3.rpy` - Updated for smoother narrative transitions after Theo Chat 

#### Nov 15, 2026 

- Source Code Documentation Update in `docs/`
    - Added documentation covering all relevant logs and changes since last update

- Documentation Minor Release (v1.2.0) 

#### Nov 17, 2026 

- Documentation Patch Release (v1.2.1) 

### Nov 18-30, 2026 

- Concept Art & Placeholder Clean Up
    - Lounge - Looking In
    - Lounge - Seating Down
    - Bedroom 

- Final Asset Progression 
    - Lounge - Seating Down (Completed)
        - Backdrop
        - Windows
        - Wind Chime & Door (Static & Animated - Variations)
        - Table Assembly (Three Chairs + Table + Laptop Sprite)
    - Lounge - Looking In (Completed)
        - Backdrop
        - Kitchen Door 
        - Counter Assemble (Counter + Bonsai + Paper4Menu)
        - Top Shelf (Tea Bag Row)
        - Bottom Shelf (Tea Cups + Tea Kettle)
        - Table Set 
    - Bedroom (Completed)
        - Backdrop 
        - Wardrobe
        - Table (Table + Keyboard + Mouse + Stickies + Pencil)
        - Clickables (Wallet Sprite + Key Sprite + Laptop Sprite + Monitor Sprite)
        - Wall Shelf 
        - Bookshelf 
            - Top Shelf (Row of Books)
            - Bottom Shelf (Stack of Books, Globe, Camera, Plush, Medical Paper)
            - Drawers (Closed & Top Drawer Open - Variations)

- New File: `images_def.rpy`
    - Image Definitions (`define` for paths and `image` for displayables)
    - Organized inside image folder & pull correct path through definitions 
    - Easy to change 

- Final Assets replacement in code
    - `lounge_look`, `lounge_sit` & `bedroom` screens
        - Updated to use Final Assets 
        - Corrected Dimensions & Positioning to match final assets

- `bedroom` Screen Update 
    - `bedroom_bookshelf` - New Screen! 
    - `bedroom_desk` - New Screen!

- Mephisto's Silhouette Design Finalized 

- Final Background Asset Adjustments for Bedroom
    - Fixed colors to stick out again each other more cleanly
        - Brightness Adjustments
        - Saturation Adjustments
        - New Colors for Key, Mattress
    - Added missing Wall Shelf to `bedroom` screen 

### Dec 1-4, 2026

- Final Asset Progression 
    - Computer UI (NOT Completed)
        - Icons (Logo, Battery, Wifi, Spotlight)
        - Grid Button Icons (Profile, Chat, Draft, Empty)
        - Dock Button Icons (History, Save & Load, Preferences, Endings, About, Help)
        - Power Off Button Icon
        - Missing: 
            - Computer UI - Home Screen Background 
    - Scrollbars & Sliders (Rounded Corners)
        - Vertical & Horizontal 
        - Match GUI colors 
    - Meta Screen (Completed?)
        - Header
        - Exit Button (Idle & Hover)
        - Background 
            - Simple 
            - Flat Color & Spiral 
            - Might try patterns later
        - Content Area Background 
            - Currently flat color 
            - Might make a light sketch and replace it 
    - Main Menu (Completed)
        - Main Menu Background (Animated)
        - Monster Silhouette Logo 
        - Main Menu Text Button Backgrounds 
        - Main Menu Icon Buttons 
    - App Screen (Completed)
        - Header
        - Exit Button (Idle & Hover)
        - Background 
            - Simple Flat Color 
        - Content Area Background
            - Simple Flat Color 
    - Profile App (Completed)
        - Section Backgrounds (Info, Widget, Trackers, Map)
        - Icons (Calendar, Suspicion, Rapport, Spotter)
    - Icons 
        - Lock Icon
        - Profile Pics 
            - The Abyss Stares Back
            - And 
            - At You 
            - Golden Manager 
            - Stare Into The Abyss
    - All subject to changes 

- Final Assets replacement in code
    - Updated to use Final Assets 
    - Corrected Dimensions & Positioning to match final assets
    - Screens affected: 
        - `status_bar`, `app_grid`, `navigation_dock`, `app_button`, `dock_button`
        - `chat_notif`
        - `meta_screen`
        - `app_screen`, `app_exit`, `profile_app` 

- `app_button` Screen Update
    - Change `action NullAction()` to `sensitive False` on button disabled status

- Freeze System Update!
    - `is_computer_ui` New Function!

- `status_bar` Screen Update 
    - Now uses `is_computer_ui` for icons conditionals

- Ren'Py Engine Updated: `8.5.3` -> `8.6.2`
    - Migrated engine-level Custom Actions ✔︎
    - Beta test: Working as intended ✔︎
    - No imcompatibility issues ✔︎

- New File: `helpers.rpy`
    - Helper Functions 
    - Functions: 
        - Script Routine Functions: `format_player_name`, `nvl_char` and `send_chat`
            - Migrated from `script.rpy`
        - By Frame Animation: `scan_folder` and `frame_anim`

- Bugs & Fixes 
    - Change `player_endings` to `persistent.` variable
    - Status Bar icons show condition added to show right-hand icons for `computer_ui_mini` too 
    - Changed Scrollbar & Sliders from `.svg` to `.png` to prevent `Frame()` clipping
    - Changed animated background for Main Menu from APNG to `image` with helper functions for by frame animation

### Dec 5, 2026 

- Final Asset Progression (Continuation)
    - Chat App (Completed)
        - Profile Pics (Icons)
        - Section Backdrops (Contact Panel, Contact Button, Chat Box, Chat Box Header)
            - Simple Flat Color
        - Elements (Bubbles: Sent, Receive, Keyboard)
            - Simple Flat Color
    - Draft App (Completed)
        - Section Backdrops (Toolbar, Settings Bar)
            - Simple Flat Color 
        - Tool Icons 
            - Edit, Read, Starred (Idle & Selected)
            - Copy & Paste, Cut, Mic, Print, Share, More, File, Gear (Idle)
            - File Icon Background, Save Status Icon Background
            - Save Status (Three Modes)
    - More Reusable Icons  
        - Lock Icon (Black Version)
        - Auto Scroll Icons
            - Idle & Hover versions
            - Up & Down Icons
        - Hint Icon 
    - Computer UI - Lock Screen
        - Added reusable icons (Lock Icon & Profile Icon)
        - Missing: 
            - Computer UI - Lock Screen Background
    - Endings Gallery 
        - Added Lock Icon 
    - Freeze Hint Display & Controls Help 
        - Added Hint Icon
    - Dialogues & Quick Menu 
        - Dialogue & Name Box 
        - Dialogue Options (Default & Chat)
        - Quick Menu Icons (Idle & Hover + Insensitive for Back and Skip buttons)

- Final Assets replacement in code (Continuation)
    - Updated to use Final Assets 
    - Corrected Dimensions & Positioning to match final assets
    - Screens affected: 
        - `chat_app`, `chat_box`, `chat_bubble`
        - `draft_file`, `draft_tools`
        - `computer_ui_locked`
        - `ending_gallery`
        - `say`, `choice`, `quick_menu`

- Bugs & Fixes
    - Tooltip Style for exit button inconsistent due to special style for `profile_preview`
        - Tooltip Style Override (`_tooltip_style_override`)
        - Get rid of check for `chat_app` in `tooltip_hover` for style 
        - Use `hovered` and `unhovered` inside button to override style
    - SVG pixeling issue with exports on Affinity 

- `tooltip_hover` Screen Update
    - Bugs & Fixes (mentioned above ^)
    - New style prefixes: 
        - `draft_tooltip_icon`
        - `hint_tooltip`

- `draft_app` Screen Update 
    - `draft_tools_icon` - New screen!

- `freeze_hint_display` Screen Update 
    - Toggle Hint 
    - Retractable hint 

- `quick_menu` Screen Update 
    - `qm_button` - New Screen!

### Dec 6-8, 2026 

- Final Asset Progression (Continuation)
    - Props 
        - Drink Sprites 
            - Player Character Drink 1
            - Mephisto Drink 1
        - Medical Paper Close Up (Page 1-2)
        - Dog Wooden Carving 
    - Lounge - Seating Down Additions 
        - Silhouette By Door 
    - Character Sprites
        - Mephisto (5 Expressions)
            - Default / Neutral 
            - Grin (Amused / Interested)
            - Subdued (Serious / Measured)
            - Curious (Surprised / Intrigued)
            - Eerie Smile
        - Victor (5 Expressions)
            - Default / Calm 
            - Warm Smile (Pleased)
            - Confused / Doubtful 
            - Happy / Laughing
            - Worried / Concerned 
    - Clothing Sprites 
        - Dress Shirt
        - Thin Turtle Neck  
        - Lightweight Cargo Pants
        - Dress Pants
    - Dialogue Additions 
        - Input Title Backdrop
        - Input Box Backdrop
    - Quick Menu Additions 
        - Insensitive Variation for Auto 
        - Selected Varitaions for Auto & Skip
    - App Screen Addition 
        - Insensitive Variation for Exit Button

- Missing Asset replacements added to code 
    - Screens affected: 
        - `chat_box` 
        - `chat_bubble` 
    - Assets added:
        - `chat_box_header_backdrop`
        - `keyboard_bubble`, `chat_bubble_sent`, `chat_bubble_received`

- Final Assets replacement in code (Continuation)
    - Updated to use Final Assets 
    - Corrected Dimensions & Positioning to match final assets
    - Screens affected: 
        - `lounge_sit`, `wardrobe_panel`
        - `app_exit`, `quick_menu` 

- Final Asset Fixes: 
    - Starting Screen Background 
        - Missing tail added

- `app_exit` Screen Update 
    - Change `action NullAction()` to `sensitive False` on button disabled status

- `wardrobe_panel` Screen Update
    - Change content area into grid 

- Bugs & Fixes
    - Tooltip hover style delay from Quick Menu to Screen (?)
        - Occurs due to button turning `insensitive` 
            - Thus failing to trigger `unhovered` event
        - Buttons that turn `insensitive` while hovering them all use default style
        - Fix: 
            - `tooltip_hover` Screen Update 
                - No longer detects screens to determine style 
                - `_tooltip_style_override` or default style only 
            - All interactables that use hover styles: 
                - Added `hovered` and `unhovered` events
                - Style set through `_tooltip_style_override` on `hovered`
                - Reset in `unhovered`

- Final Asset Initial Haul Completed!
    - May still get updates & variations for assets before Public Demo Release
    - If there's times will update with backgrounds for: 
        - Home Screen 
        - Lock Screen 
        - Loading Screen 

### Dec 9, 2026 

- Bugs & Fixes
    - Changed animated sprite for Chime Door variation from APNG to `image` with by frame animation
    - `say` screen persists on ShowHome call before first show_scene
        - Fixes: 
            - Engine File Modification (`00gamemenu.rpy`)
            - Hide window (primary `say` render hide and show method)
                - Add `_window = False` to `_home_menu` label pre-steps
                - On `context_dynamic("_window")`
        - Considered `ui.clear()` - Not needed
            - Only clears layers set by `ui.layer()`
            - `renpy.call_in_new_context()` clears layers automatically
    - Animation jumps to last frame with `set_sprite` 
        - `st` driven Animation fails to reset across displayable swaps
        - Fresh instances inherit accumulated `st` from render node
        - Affected: 
            - `helpers.rpy`
                - `frame_anim` - Updated function 
                - `_FrameAnimator` - New Class!
            - Sprite System
                - `set_sprite` - Updated function
        - Fixes: 
            - `Animation` → `Transform` - bypasses `st`
            - Track time via `time.time()` with `birth` on the instance
            - Factory refresh to create fresh animation per `set_sprite`
                - `lounge_sit_chime_door_animated`: 
                    - `image` → function that returns `frame_anim`
            - `set_sprite` invokes callable variants
            - Guarded `prediction`
            - New Bug: Pickling Error
                - Fixes: 
                    - Make `frame_anim` return global `class` on `Transform`
                        - Class instance is picklable
                        - Preserves state in class instance

- Fourth Wall Implementation
    - Dialogue Implementation
    - `script.rpy` minor update
        - `fourth_wall` - New character!
    - `fourth_wall` - New Screen!
        - Visuals 
        - Handles rendering of dialogue 

- `wardrobe_panel` screen update 
    - Fixed up style to fit and adapt to sprites better 
    - `wardrobe_item` - New Screen! 

- Major File Update: `custom_systems.rpy`
    - Comment Docs updated
    - New Functions! 
        - `show_sprite(sprite_name)`
        - `hide_sprite(sprite_name)`
        - `set_sprite(sprite_name, variant=None)`
    - New Statements!
        - All Sprite System Custom Statements (Check below ↓)

- Sprite System 
    - Sprite Management for sprites embedded in interactable scenes 
    - Handle Visibility and Sprite Variants
    - Variables: 
        - `sprite_status` - Dictionary for elegible sprites with visibility boolean
        - `sprite_variants` - Dictionary for elegible sprites mapped variant names to their image definitions
        - `bedroom_bookshelf_drawers` - Current variant for Bookshelf Drawers sprite in Bedroom
        - `lounge_sit_chime_door` - Current variant for Chime Door sprite in Lounge Sit
    - Custom Statements:
        - `show_sprite "sprite_name`
        - `hide_sprite "sprite_name`
        - `set_sprite "sprite_name" "variant"`

- Updated Final Assets
    - Thin Turtle Neck sprite replacement 
        - Sprite didn't match script description 
        - Old sprite saved for future wardrobe expansion

- Final Assets replacement in code (Continuation) 
    - Updated to use Final Assets 
    - Corrected Dimensions & Positioning to match final assets
    - Implemented Sprite System
    - Screens affected: 
        - `input`
        - `bedroom_bookshelf`, `lounge_sit` 

- Narrative Script Progression 
    - Script Files Updates (not included in Repo) - `script/demo/`
        - `demo_intro.rpy` - Now uses Fourth Wall character for input loop feedback
        - `demo_interludes/`
            - `demo_interlude1.rpy` - Updated logical freeze order
    - Game System Implementations Within Script
        - New Game System Implementations Within Script !
            - Fourth Wall Character Implemented!
            - Sprite System Implemented!

### Dec 10, 2026 

- Narrative Script Progression 
    - Script Files Updates (not included in Repo) - `script/demo/`
        - `demo_interludes/`
            - `demo_interlude2.rpy` - Updated
            - `demo_interlude3.rpy` - Updated
            - `demo_interlude4.rpy` - New File!
        - `demo_choices/`
            - `demo_early_day_only_choice.rpy` - Updated
            - `demo_choice4.rpy` - Updated
            - `demo_choice5.rpy` - New File!
            - `demo_high_suspicion_only_choice.rpy` - New File!
            - `demo_choice6.rpy` - New File! 
            - `demo_choice7.rpy` - New File!
    - Newly Completed Dialogue Implementation
        - Day 1 - Fifth Choice
        - Day 1 - High Suspicion Only Choice
        - Day 1 - Sixth Choice 
        - Day 1 - Seventh Choice 
    - Dialogue Implementation in Progress
        - Day 1 - Fourth Interlude 
            - Stopped right before no wallet chat
    - Game System Implementations Within Script
        - For Scripts with Dialogue Implementation Completed
            - All systems so far implemented
            - Sprite System Implemented & Updated
    - Not Completed: 
        - Remaining Demo Script 
            - No Wallet Only Choice
            - Interlude 4 Completion
            - Wrap Phase 
            - Closing 
        - Polishes

- Sprite System Update!
    - Updated Comment Docs to be more accurate to usage intent
    - Character Sprite Handling
        - Sprite image name convention: 
            - Character tagging: character_name + "_sprite"
            - Emotion tagging: 
                - Emotional descriptor : char_tag descriptor
                - Default sprite : char_tag default
            - Example: 
                - `image victor_sprite default` - Default
                - `image mephisto_sprite grin` - Grin as descriptor
        - If no descriptor specified or invalid uses: `char_tag default`
        - Automatic positioning
        - Persistence storage
    - New Variables! 
        - `sprite_character` - Dictionary for persistent character sprites
        - `sprite_pos_order` - Dictionary mapping positioning order for auto positioning
        - `sprite_pos_xpos` - Dictionary mapping `pos` values to `xalign`
        - `_sprite_transform` - Transform for sprite positioning
    - New Functions!
        - `_snapshot_persistent` - Stores persistent character sprite info in `sprite_character`
        - `_next_sprite_position` - Determines next available sprite position when `pos` on auto
        - `_sprite_tag` - Attaches `_sprite` suffix to `tag` if it doesn't already have it
    - New Statements!
        - `show_char` - Show character sprites & manage positioning and persistentance
            - Automatic positioning in order if no `pos` specified
            - Registers `persistent=True` sprites in `sprite_character`
            - Shows character sprite at `pos` in `master` layer as normal
        - `hide_char` - Hide character sprites & clear persistence
            - Clears character sprite from persistentance list `sprite_character`
            - Hides character sprite 

- Scene System Update!
    - Integrate Sprite System into Scene System 
    - `show_scene` - Updated function
        - Restores persistent sprites in `sprite_character`
        - Except when on a `is_computer_ui` screen 

- Bugs & Fixes: 
    - App Exit disable timing issues 
        - App Exit Disabling Update
        - Freeze System Update
            - Disable Exit Button on App Open freezes
            - Enable Exit Button on App Close freezes     
        - Game Mode System (Lounge Arrival Mode) Update
            - No more `execute_show_app` to cover for exit disabling

- itch.io Page Live! 

### Dec 11, 2026 

- Narrative Script Progression 
    - Script Files Updates (not included in Repo) - `script/demo/`
        - `demo_interludes/`
            - `demo_interlude4.rpy` - Updated & Completed
        - `demo_choices/`
            - `demo_no_wallet_only_choice.rpy` - New File!
        - `demo_conclusion.rpy` - New File!
    - Newly Completed Dialogue Implementation 
        - Day 1 - Fourth Interlude 
        - Day 1 - No Wallet Only Choice
    - Dialogue Implementation in Progress
        - Day 1 - Conclusion
            - Stopped right before arriving home
    - Not Completed: 
        - Remaining Demo Script 
            - Wrap Phase 
                - Night Clicks 
        - Polishes
    
- Bugs & Fixes: 
    - Launcher / Force Recompile silently hangs ("Not Responding")
        - Bug from new `frame_anim` update parsing out `Transform` instead of `Animation`
        - `main_menu_bg_anim` as `image` — eager `frame_anim` at init
            - `image` statements evaluate their expression immediately at init/compile time
            - Needs lazy evaluation instead (evaluate only when needed)
        - Fixes: 
            - `images_def.rpy` Updates
                - `main_menu_bg_anim` takes `dynamic_animation` for a `DynamicDisplayable`
                - `lounge_sit_chime_door_animated` takes `animated` for a curried `frame_anim`
            - `helpers.rpy` Updates 
                - `animated` - New Function!
                    - Returns curried (`renpy.curry`) of `frame_anim`
                        - Needed for refresh (callable)
                        - `curry` pickles unlike `lambda` and `eval` 
                - `_animation_cache` - New Variable! 
                    - Cache dynamic animations
                - `dynamic_animation` - New Function!
                    - Returns `DynamicDisplayable` wrapped internal `callback` 
                    - Returns `None` when cache is present
                    - Returns `frame_anim` when no cache 
            - New Bug: No animation reset at `Start()` for Main Menu Background 
                - Because `dynamic_animation` follows `frame_anim` which is single shot 
                - Fixes: 
                    - Reset Mechanism for Frame Animation
                    - `helpers.rpy` Updates 
                        - `_FrameAnimator` — New Method! `reset()` (clears `birth`)
                        - `reset_animation` - New Function! 
                            - Reset Dynamic Animations that are saved in `_animation_cache`
                    - `screens.rpy` Updates 
                        - `main_menu` screen `on show` calls `reset_animation` 
    - Kwarg reading failure for `show_char` (`custom_system.rpy`)
        - Mixed arguments cause confusion in whether to peek or consume 
        - Pattern issue: `try` / `except` 
        - Fixes: 
            - Remove `try` and `except` 
            - Switch:
                - `key = lex.name()` and corresponding `if` → `lex.keyword(kwarg)` for the `if` instead.

- Draft System Minor Update 
    - Kwarg reading change
        - Reviewed alongside kwarg reading failure for `show_char` in Bugs & Fixes 
        - Change: 
            - Use `lex.keyword("ch")` for kwarg capture 
            - Use `lex.error` for explicitly error when given incompatible kwarg
        - Clarifies printed error, purely for debugging ease

- Major File Update: `custom_systems.rpy`
    - Parsing functions clean up
        - Remove repeated `parse_` functions that basically all do the same thing 
        - Move most used parsing types into functions to top of file 
            - `parse_std` - Standard Parsing (Singular String)
            - `parse_no` - No Strings or anything to Parse
        - Move parsing types unique to system on the system's top of `python early`
            - Draft Parsing (Draft System): `parse_draft` 
                - `ch` kwarg support 
            - Kwarg Parsing (Scene System): `parse_kwarg`
                - Kwarg support (unlimited keys)
                - Converts integers
            - Set Sprite Parsing (Sprite System): `parse_set_sprite`
                - Two strings (sprite_name & variant)
            - Character Sprite Parsing (Sprite System): `parse_show_char` 
                - One String (tag)
                - (Optionally) followed by multiple strings (attrs)
                - `persistent` and `pos` kwarg support 
    - Freeze System Update! 
        - Integrate Wrap Phase into Freeze System
        - `wrap_done_condition()` - New Function!
    - Button Disabler Update!
        - `wrap_busy` - New Variable!
        - `valid_button_ids` - Updated with Bedroom Wrap Phase Disabler 
    - Game Mode System Update!
        - `wrap_phase` - New Statement!
        - `call_wrap_script(label)` - New Function!
        - Wrap Phase - New Game Mode!
            - Wrap up the day with an a night time interactable phase 
            - Mirrors Prep Phase 
            - Variables: 
                - `sleep_attempted` - Wrap Phase Hint gater (Track whether bed has been clicked at least once)
                - `table_clicked` - Freeze sub condition (Track whether table click has been successfully completed)
                - `monitor_clicked` - Freeze sub condition (Track whether monitor click has been successfully completed)
                - `ready_for_bed` - Wrap Phase End Gate 

### Dec 12, 2026 

- Bugs & Fixes: 
    - Auto Scroll failing on `write_draft` while `draft_app` is open
        - Fixes: 
            - Get rid of `draft_adj`
            - Reuse `adj` which range refreshed through `ranged=_on_adj_ranged`
        - Auto Scroll skeleton moved to `helpers.rpy`
            - Related functions (`_on_adj_ranged`, `scroll_top`, `scroll_bottom`)
            - `adj` at `init_python` 

- `screens.rpy` Major Update 
    - Wrap Phase fully implemented into `bedroom` screen and any and all related screens
    - `medical_paper` - New Screen!
    - `bedroom_interactable` screen updates
        - New Parameters: 
            - `xalign` & `yalign`
            - `ui_script=False`
            - `interact_later=False`
            - `interact_only=False`
        - Works with interact only as long as you have `interact_only=True`
        - Judges between 4 different types of `call_script`
            - `call_prep_closet_script` for `closet_prep` 
            - `call_ui_script` for `ui_script` - New call type!
            - `call_prep_script` - For Prep Phase 
            - `call_wrap_script` - New call type!
        - `sensitive` based on three factors 
            - No `script` (when `interact_only=False`)
            - `button_disabled` at Prep Phase (`prep_busy`) Wrap Phase (`wrap_busy`) button types 
            - `button_disabled` at individual button id (`tooltip`)

- Sprite System Update 
    - New sprite-based visibility flags: `sprite_status` update
        - `key_on_table`, `wallet_on_table`, `laptop_on_table`
        - Defaulted to `True`

- Button Disabler System Update 
    - `ui_exit` - New Button Disabler Type!
    - Added ID disabling for all Disabler Types
        - Even those without any unique IDs
        - Added ID disabling for `wrap_busy` interactions

- Freeze System Update 
    - `generic_interact_hint` - New Function!    
    - Updated freeze hints 
    - New variables 
        - `_freeze_stash`
        - `_freeze_stash_met`
    - `freeze_stash "condition1" "condition2"` - New Statement!
        - Multiple OR freeze conditions together 
        - Freeze until any are met 
        - Stashes away remaining conditions
            - Shaves stash by excluding last condition met
            - Can be rerun on a later   `freeze_stash ""` (no arg)
        - Single arg call: `freeze_stash "condition`
            - Does nothing 
            - Prints console error to use `freeze_until` instead 
        
- Game Mode System Update 
    - `call_ui_script` - New Function!
    - Prep Phase Game Mode Update 
        - `_in_prep_phase` - New Variable!
            - Set to `True` at start of `prep_phase`
            - Resets to `False` at the end
    - Wrap Phase Game Mode Update 
        - Button Disabling Update at beginning
            - `enable_type` changed to `enable_all_type` 
            - `disable_id("Monitor")` added 
        - `_in_wrap_phase` - New Variable! 

- Narrative Script Progression 
    - Script Files Updates (not included in Repo) - `script/demo/`
        - `demo_conclusion.rpy` - Updated
        - `demo_wrap/`
            - `demo_night_bed_click.rpy` 
            - `demo_night_medical_paper_click.rpy`
            - `demo_night_monitor_click.rpy`
            - `demo_night_table_click.rpy`
    - Updated Dialogue Implementation 
        - Day - Conclusion 
    - Newly Completed Dialogue Implementation 
        - Day 1 - Night Bed Click 
        - Day 1 - Night Medical Paper Click 
        - Day 1 - Night Monitor Click 
        - Day 1 - Night Table Click 
    - Not Completed:  
        - Polishes

- Polishing / Cleaning / Organizing Final Semester Submission
    - Final Presentation Slides 
    - Final Report 

### Dec 13, 2026 

- Project Final Semester Report & Presentation Slides completed

- Bugs & Fixes: 
    - Bed disabled on Prep Phase 
        - Same Scene is used 
        - ID names can match between interactables from Prep and Wrap Phase 
        - Fixes: 
            - `bedroom_interactable` screen update
                - Check per ID disabled by phase
                - Not independently 
    - Wrap Phase Endless Loop 
        - Not reaching black fade scene
        - Script Context causes reverting to scene before wrap phase 
        - Fixes: 
            - Set `ready_for_bed` variable (End gate... I forgor to do that before)
            - Scene change outside of Wrap Phase (parent context)
    - Notification screen doesn't hide until clicked
        - Long time bug from lack of auto hide mechanism
        - Fixes: 
            - Auto hide mechanism implemented
                - Added to `show_app` directly (See below ↓)
            - Removed redundant `hide_app` action inside `notif_button` screen

- Scene System Update
    - `notif_counts` - New variable!
    - `show_notif` function update 
        - Track notification count by screen_name with `notif_counts`
        - Increment notication count number when screen is called again while already open
        - If given `msg` use as value as count number directly 
    - `show_app` function update 
        - Check for `valid_notif_screens` when opening an app screens 
        - If correspondent valid `notif_button` screen is showing, hide it
    - `hide_app` function update
        - If hiding a valid `notif_button` screen reset its notif count

- Custom Rollback Proposal Plan (NOT Demo Scope) - Search Notes 
    - For Phases (Prep & Wrap)
    - Due to `call_in_new_context` rollback with `back` button causes you to back all the way to the start of the phase
    - Native Ren'Py Considerations: 
        - `_history_list` only captures dialogue 
        - `Rollback()` and `renpy.game.log`
            - Strictly isolated per context (hence why we need to do customize it at all)
            - `call_in_new_context` wipes log after return 
            - Potential work arounds conflict with `freeze_until` structure
        - `renpy.save()` 
            - Too heavy to use continuously, may cause stuttering in too long a loop
            - Unnecessary information included (i.e. screenshots, etc)
            - Saves to slot 
                - Requires slot management 
                - Requires clean up
    - A minial snapshot for each phase
    - Custom back button available inside phases 
        - Undo one interaction instead of all
        - Keep entirely separate from normal rollback
            - Default Back button just works as usual
    - Custom Rollback 
        - Minimize snapshot 
        - Isolated from native rollback
        - Custom routing 
        - Dynamic Keying
            - By `phase` and `day`
            - Preventing bleeding between different game periods
            - Direct custom back button 
        - States to snapshot
            - Variable State
                - Variable values
                - Skip:
                    - Functions
                    - Ren'Py internals
            - Scene
            - Dialogue History
            - Audio State 
        - Track child or parent context
    - Call Rollback at call_script functions 
        - Reconsidered: 
            - Rollback at `bedroom_interactable` (first action)
            - Context flags switch only within call_script
    - Deep Copy of states
        - Might be heavy on displayables
        - Deep copy plain types only(?)
            - `dict`, `list`, `tuple`, `set`, `frozenset`, 
            - `str`, `int`, `float`, `bool`, `type(None)`
        - Regular (reference) copy others
    - Clear phase Rollback history at the end of every day
        - Light to maintain 
        - Additional bleeding guard between days

### Dec 14-15, 2026 

- Restore Rollback Forward when Back tracking before a freeze 
    - Skip freeze wait if rolling back
    - `custom_systems.rpy` Updates 
        - `freeze_until` function update 
        - `freeze_stash` function update 
        - Rollback Forward Capture workflow
            - Record resolved freeze with `renpy.checkpoint(met_flag)` 
            - Check for rollback with `renpy.roll_forward_info()`
            - Using `ui.interact(roll_forward=rv)`
    - New Issue: Restore doesn't restore screen & states resolved through user input
        - Can be solved by implementing the planned custom rollback snapshot class methods 
        - Ideal implementation results for this will result in not needing custom rollback for phase it will work by itself
        - Fixes: 
            - Scene System Update 
                - `_open_panel_screens` - New variable! 
                    - Store non-scene screens currently on active
                - `show_app` - Function update 
                    - Add to `_open_panel_screens`
                - `hide_app` - Function update
                    - Remove from `_open_panel_screens` 
            - `helpers.rpy` update
                - `StateSnapshot` - New Class!
                    - Snapshot states (Native Rollback excluded)
                    - Mutable user defined states only (`store.ms`)
                        - Filtering through `ms.` store variables - refactoring completed
                    - `StateSnapshot.restore()`
                        - Restore snapshotted states
                        - Restore open panels (tracked with `_open_panel_screens`)
                - New variables!
                    - `_PLAIN_TYPES` - New variable! 
                        - Plain types to deep-copy
                    - `_SKIP` - New variable!
                        - Sentinel value 
                        - `= object()`
            - `app_exit` screen update
                - Conditional action based on `in_scene`
                - Mirror `app_button` 
        - Button Disabler System update
            - `exit_to_app` - New variable!
                - Reverse mapping of `app_to_exit`
                - Defined once to be reused 
    - New Issue: Complaining at save time due to unpicklable variables
        - `try` and `exception` with `pickle.dump()`
        - Restore only pickable variables
    - Custom Rollback no longer a strong contestor 

- Freeze System Update
    - Breaking down `freeze_until` into parts designated to individual functions so they can be reused
    - New functions!
        - `_freeze_setup(flag_name)`
        - `_freeze_wait(flag_name)`
        - `_freeze_teardown(flag_name)`
        - `freeze_on(flag_names)` - AND version of `freeze_stash` 

#### Dec 14, 2026

- Custom Rollback - Brainstorming Continuation
    - For clearing (Slightly more nuanced)
        - Must not clear the last snapshot for each phase at the end of the day 
        - If you back out into a phase from one day to the other: 
            - "Completed" phase snapshot should remain saved (throughout all days)
            - The state just before the exit gate interaction saved for Redo

- Deferred code testing 
    - `shelved.rpy` - New File!
        - Not in repo
        - Not part of build 

- `helper.rpy` Minor Update
    - Re-organized
    - Comments added for each section
    - `_in_child_context` - New variable!
    - `_current_child_label` - New variable!

- `script.rpy` Minor Update
    - Variable rename: `day` → `abyss_day`

- Game Mode System Update 
    - `call_new_context_script` - New Function!
        - For calling in new context 
        - Reused throughout call_script functions (`call_prep_script`, `call_wrap_script`, `call_prep_closet_script`)
        - Sets `_in_child_context` flag and `_current_child_label` value

- Chat System Update
    - `_freeze_waiting_contacts` - New variable!
    - Divide Chat Statements functionality into functions separate from the statements `execute_*`
        - `chat_start` - New Function!
        - `chat_end` - New Function!
    - Online Status Implementation 
        - Check if: 
            - In `contact`'s freeze
            - Player Character contact button
            - Scheduled Online 
        - Online Schedule scaffolding for future time based implementation
            - `contact_online_schedule` - New variable!
            - `_contact_scheduled_online` - New function!
        - `is_contact_online` - New function!

- Freeze System Update 
    - On contact freezes 
        - Add `flag_name` to `_freeze_waiting_contacts` at the beginning of freeze
    - `freeze_until` function update 
        - On Chat App Exit freeze
            - Discard `active_contact` from `_freeze_waiting_contacts`
    - `freeze_stash_until` function update 
        - When `_freeze_stash_met` (previous met condition) is a contact
            - Discard `_freeze_stash_met` from `_freeze_waiting_contacts` 

- `contact_button` screen update
    - Online Status implemented (using `is_contact_online`)
    - Removed Player Character contact check
        - Already covered in `is_contact_online`
    
- Bugs & Fixes: 
    - Chat Contact Disabled after Chat Block with another contact despite being a initially unlocked contact 
        - Enables the contact for the Chat Block at `chat_start` while disabling the contact for all other contacts
        - Nothing is turning the other contacts back on 
        - Fixes:
            - `chat_end` function update
                - Re-enable all contacts with history after exiting Chat Block
    - Date stamp printing on every Chat Block 
        - Fixes: 
            - Added `.strftime` to `_chat_date_change` evaluation 
            - Because `chat_timestamps` already have dates formatted as strings

#### Dec 15, 2026 

- Refactoring all mutable variables to `ms.` store variables
    - Easy filtering in StateSnapshot
    - NOTE TO SELF: Use `ms.` for all mutable variables
    - Full list of variables change from `variable_name` to `ms.variable_name`
        - Organized by file in which they are declared in 
        - Plus section inside file if applicable 
        - 'Other files' will list any other files the variable was used in that was also changed to match 
        - `custom_systems.rpy`: 
            - Chat System
                - `ms.chat_ranges`
                - `ms.chat_timestamps`
                - `ms._chat_start_index`
                - `ms._chat_contact`
                    - Other files: `/script/demo/demo_intro.rpy`
                - `ms._in_chat_block`
                    - Other files: `screens.rpy`
                - `ms._chat_time_change`
                    - Other files: `screens.rpy` 
                - `ms._chat_date_change`
                    - Other files: `screens.rpy`
                - `ms._freeze_waiting_contacts`
            - Draft System 
                - `ms.transcript_log`
                - `ms._book_transcript`
                    - Other files: `screens.rpy`
            - Scene System 
                - `ms.notif_counts`
                - `ms._open_panel_screens`
                    - Other files: `helpers.rpy`
            - Sprite System 
                - `ms.sprite_status`
                    - Other files: 
                        - `/script/demo/demo_wrap/demo_night_table_click.rpy`
                        - `screens.rpy`
                - `ms.bedroom_bookshelf_drawers`
                    - Other files: `screens.rpy`
                - `ms.lounge_sit_chime_door`
                    - Other files: `screens.rpy`
                - `ms.sprite_character`
            - Button Disabler System 
                - `ms.disable_buttons`
                - `ms.disabled_button_types`
                - `ms.disabled_button_ids`
            - Freeze System 
                - `ms._current_hint`
                    - Other files: `screens.rpy`
                - `ms._freeze_stash`
                - `ms._freeze_stash_met`
            - Game Mode System 
                - `ms._in_prep_phase`
                    - Other files: `screens.rpy`
                - `ms.ready_to_leave`
                    - Other files: 
                        - `/script/demo/demo_prep/demo_key_click.rpy` 
                        - `screens.rpy` 
                - `ms.key_attempted`
                    - Other files: `/script/demo/demo_prep/demo_key_click.rpy`
                - `ms.closet_clicked`
                    - Other files: 
                        - `/script/demo/demo_prep/demo_key_click.rpy`
                        - `screens.rpy`
                - `ms.laptop_clicked`
                    - Other files: 
                        - `/script/demo/demo_prep/demo_key_click.rpy`
                        - `screens.rpy` 
                - `ms.top_selected`
                    - Other files: `screens.rpy`
                - `ms.bottom_selected`
                    - Other files: `screens.rpy`
                - `ms.seated_in_lounge`
                    - Other files: `screens.rpy`
                - `ms._in_wrap_phase`
                    - Other files: `screens.rpy`
                - `ms.ready_for_bed`
                    - Other files: `/script/demo/demo_wrap/demo_night_bed_click.rpy`
                - `ms.sleep_attempted`
                    - Other files: `/script/demo/demo_wrap/demo_night_bed_click.rpy`
                - `ms.table_clicked`
                    - Other files: `/script/demo/demo_wrap/demo_night_table_click.rpy`
                - `ms.monitor_clicked`
                    - Other files: 
                        - `/script/demo/demo_wrap/demo_night_table_click.rpy`
                        - `/script/demo/demo_wrap/demo_night_monitor_click.rpy`
        - `helpers.rpy`: 
            - `ms._in_child_context`
                - Other files: `custom_systems.rpy`
            - `ms._current_child_label`
                - Other files: `custom_systems.rpy`
        - `screens.rpy`:
            - `ms.active_contact`
                - Other files: 
                    - `/script/demo/demo_wrap/demo_night_monitor_click.rpy`
                    - `custom_systems.rpy`
            - `ms._tooltip_style_override`
            - `ms._hint_expanded`
        - `script.rpy`:
            - Hidden Flags 
                - `ms.true_name`
                    - Other files: 
                        - `/script/demo/demo_intro.rpy`
                        - `/script/demo/demo_choices/demo_chat_volume_only_choice.rpy`
                        - `/script/demo/demo_choices/demo_choice2.rpy`
                        - `/script/demo/demo_choices/demo_choice4.rpy`
                        - `/script/demo/demo_choices/demo_high_suspicion_only_choice.rpy`
                        - `/script/demo/demo_choices/demo_early_day_only_choice.rpy`
                        - `/script/demo/demo_wrap/demo_night_monitor_click.rpy`
                        - `/script/demo/demo_interludes/demo_interlude4.rpy`
                - `ms.early_day`
                    - Other files: 
                        - `/script/demo/demo_choices/demo_chat_volume_only_choice.rpy`
                        - `/script/demo/demo_choices/demo_no_wallet_only_choice.rpy`
                        - `/script/demo/demo_choices/demo_choice1.rpy`
                        - `/script/demo/demo_choices/demo_early_day_only_choice.rpy`
                        - `/script/demo/demo_interludes/demo_interlude1.rpy`
                        - `/script/demo/demo_interludes/demo_interlude2.rpy`
                        - `/script/demo/demo_prep/demo_bed_click.rpy`
                - `ms.suck_up`
                    - Other files: 
                        - `/script/demo/demo_choices/demo_no_wallet_only_choice.rpy`
                        - `/script/demo/demo_choices/demo_choice1.rpy`
                        - `/script/demo/demo_choices/demo_choice5.rpy`
                - `ms.theo_chat_volume`
                    - Other files: 
                        - `/script/demo/demo_choices/demo_choice1.rpy`
                        - `/script/demo/demo_wrap/demo_night_monitor_click.rpy`
                        - `/script/demo/demo_interludes/demo_interlude3.rpy`
                        - `/script/demo/demo_interludes/demo_interlude4.rpy`
                - `ms.wallet_on_person`
                    - Other files: 
                        - `screens.rpy` 
                        - `/script/demo/demo_choices/demo_choice6.rpy`
                        - `/script/demo/demo_interludes/demo_interlude4.rpy`
                        - `/script/demo/demo_wrap/demo_night_monitor_click.rpy`
                        - `/script/demo/demo_prep/demo_wallet_click.rpy`
                - `ms.semiformal_top`
                    - Other files: 
                        - `custom_systems.rpy`
                        - `/script/demo/demo_interludes/demo_interlude3.rpy`
                - `ms.contour_top`
                    - Other files: 
                        - `custom_systems.rpy`
                        - `/script/demo/demo_interludes/demo_interlude3.rpy`
                - `ms.many_pockets`
                    - Other files: 
                        - `custom_systems.rpy`
                        - `/script/demo/demo_interludes/demo_interlude4.rpy`
                - `ms.heavy_pants`
                    - Other files: `custom_systems.rpy`
            - Stats 
                - `ms.rapport`
                    - Other files:
                        - `screens.rpy`
                        - `/script/demo/demo_choices/demo_choice2.rpy`
                        - `/script/demo/demo_choices/demo_choice3.rpy`
                        - `/script/demo/demo_choices/demo_choice6.rpy`
                        - `/script/demo/demo_choices/demo_choice5.rpy`
                        - `/script/demo/demo_choices/demo_high_suspicion_only_choice.rpy`
                        - `/script/demo/demo_interludes/demo_interlude2.rpy`
                        - `/script/demo/demo_interludes/demo_interlude3.rpy`
                        - `/script/demo/demo_interludes/demo_interlude4.rpy`
                - `ms.suspicion`
                    - Other files:
                        - `screens.rpy`
                        - `/script/demo/demo_choices/demo_chat_volume_only_choice.rpy`
                        - `/script/demo/demo_choices/demo_choice2.rpy`
                        - `/script/demo/demo_choices/demo_choice3.rpy`
                        - `/script/demo/demo_choices/demo_choice4.rpy`
                        - `/script/demo/demo_choices/demo_choice5.rpy`
                        - `/script/demo/demo_choices/demo_choice7.rpy`
                        - `/script/demo/demo_choices/demo_high_suspicion_only_choice.rpy`
                        - `/script/demo/demo_wrap/demo_night_monitor_click.rpy`
                        - `/script/demo/demo_book_drafts/demo_book_draft1.rpy`
                        - `/script/demo/demo_interludes/demo_interlude2.rpy`
                        - `/script/demo/demo_interludes/demo_interlude4.rpy`
                - `ms.deadline` 
                    - Other files: `screens.rpy`
            - Visible Flags 
                - `ms.player_name`
                    - Other files: `screens.rpy`, `/script/demo/demo_intro.rpy`
                - `ms.abyss_date`
                    - Other files: `screens.rpy`, `custom_systems.rpy` 
                - `ms.abyss_time`
                    - Other files: 
                        - `/screens.rpy`
                        - `custom_systems.rpy`
                        - `/script/demo/demo_interludes/demo_interlude1.rpy`
                        - `/script/demo/demo_interludes/demo_interlude2.rpy`
                        - `/script/demo/demo_interludes/demo_interlude4.rpy`
                        - `/script/demo/demo_prep/demo_bed_click.rpy`
                - `ms.abyss_day`

### Dec 16-21, 2026 

- Bugs & Fixes
    - Live Chat eating nvl lines during rendering 
        - Configuration issue (`gui.rpy`)
        - `gui.nvl_list_length` changed to higher 
    - Apps getting hidden at app exit freezes instead of waiting for user input 
        - Consequence of: `hide_app(app_screen)` on `app_exit` action based on `_in_scene`
        - `hide_app(app_screen)` is a plain Python function (i.e. calling it runs the function body immediately)
        - Fix: 
            - Changed to `Function(hide_app, app_screen)`
    - Chat Buffer Rendering Delay 
        - Rendering delay for pre chat block chat messages when chat begins when chat app is already opened
            - `interact=False` gets rid of click interaction necessity for dialogue line 
            - Nothing triggers rendering
            - Fixes: 
                - Check Chat System Update below ↓
                - On Chat Blocks that start upon opening the contact, simply buffer (`buffer_chat`) before Chat App is open to get rid of delay 
    - Draft App showing up in rollback at wrong time 
        - When opening an app from its notification button while another is open: 
            - Open app gets replaces because it has tag `app` too
            - Doesn't get removed from `ms._open_panel_screens`, as no `hide_app` occurs
        - Fix: 
            - Scene System updates
                - `open_app_exclusive(app_screen)` - New Function!
                    - Hides all apps other than `app_screen` explicitly through `hide_app` 
                - `all_panel_screens` - New Variable!
                    - Includes all screens that go through `show_app` and `hide_app`
            - `notif_button` screen update 
                - Changed `show_app` in action to `open_app_exclusive`
            - `StateSnapshot.restore()` update (`helpers.rpy`)
                - Added a clean up to hide panels that shouldn't be open after restore those that should
    - Status Bar & Navigation Dock Inconsistency 
        - When you `h` (hide) while on a computer_ui scene: 
            - Status Bar is gone (because it's an overlay screen)
            - Navigation Dock lets you go through meta screens and quit
        - Fixes: 
            - Status Bar `use` inside of `computer_ui` if its not already there 
            - Remove `use status_bar` from `computer_ui_menu` (it will inherit from `computer_ui`)
            - Set `sensitive False` to Navigation Dock buttons (`dock_button` and power off) when not in `computer_ui_menu` 

- Updated Player Name Formatting (`helpers.rpy`)
    - Strips all non-letters - New! 
        - Previously stripped only whitespace
    - First letter upper case 
    - All following letters lower case 

- Underscore (`ms._`) variable rule dictation: 
    - Internal Bookkeeping
    - Values not determined by player input 
        - E.g. 
            - `ms.active_contact` is player input variable
                - It changes based on what contact was clicked
            - `ms._chat_contact` is not player input variable
                - It changes based on what chat block it is on
                - The player can't initiate a chat block
                - The chat block needs to already be set up and waiting for them 
                - They can trigger one, conditionally (when there's multiple waiting)
                - Dev is the one that 'starts' a chat block and therefore determines who (`ms._chat_contact`) the chat block belongs to
    - Log type recording 
        - i.e. `ms._book_transcript`
            - Logs consequences of player input not the player input itself 
            - The player input itself is in `ms.transcript_log` (not `ms._`)

- Chat System Update 
    - `buffer_chat nvl_who "text"` - New statement! 
    - `buffer_chat(who, what)` - New function!
        - Refactor of `send_chat` function (removed from `helpers.rpy`)
        - Automatically sends a dialogue in `interact=False`
        - When not `ms._in_chat_block` it records the dialogue line onto chat log. 

- Restoring Rollback for Phases 
    - Per click rollback (undo / redo) possible 
    - No longer using `call_in_new_context` for scripts
        - Blocks roll forward support
        - Using `call expression` in labels instead
        - Rollforward supporting screens
        - Bedroom and Wardrobe Buttons now do `Return` only in actions 
            - Tuple format: `Return((interact, call_script, script))`
                - `interact` - Interactions like `SetVariable` or `Function` 
                - `call_script` - The script type (determines the setup and cleanup after script call)
                - `script` - The label for the click_script
            - Pad with `None`
            - Per screen update details below ↓
    - `script/demo/demo_wrap/demo_night_table_click.rpy` update
        - Now enables monitor click alongside disabling table click
        - Uses `ms.table_click_stage` as guider for lines
    - `custom_systems.rpy` updates (per system update details below ↓)
        - Prep and Wrap Phase handling restructure 
        - Click Handler Labels 
        - Handler Labels perform the actions based on returns through `call_screen` returnables
    - Bugs & Fixes:
        - Empty scene due to being closed by end of `call_screen` interaction
            - Fixes: 
                - Divided screens into two versions
                    - Original (show this)
                    - Roll forward supporting (call this)
                - Show visual version of scene before and after normal interactions 
                    - Erases the gap where the frame has no scene 
        - UI Exit disabled at exactly one frame rollback 
            - Becomes trapped in `rollback` because there's no feedback to know when to exit
            - Fixes: 
                - Early enable during Chat Exit freeze (`_freeze_setup`)
                - If in `computer_ui_mini` 
                - Assumption: Chat is the last interaction before exiting it
        - Key is already on table when Wrap Phase begins 
            - Likely cause:
                -  Race between
                    - `ms.ready_to_leave == True`
                    - `ms._in_prep_phase == False` 
                - Causing it to never fullfill `ms._in_prep_phase and ms.ready_to_leave`
            - Fixes: 
                - Condition change to `not ms._in_wrap_phase and ms.ready_to_leave`
                - Gap successfully triggers for `ms.sprite_status` to go `False` before Wrap Phase begins
    - Note: Had to fight tooth and nail. Delayed my first Beta. 

- `screen.rpy` Updates 
    - Button actions changed to `Return(())`
        - Dressed button in `wardrobe_panel` 
        - `clothing_sprite` buttons 
        - `bedroom_interact` buttons 
    - `interact_later` parameter removed for `bedroom_interactable` 
        - To ensure call_script is always last interaction 
        - Tuple remains in correct order this way 
    - `bedroom_desk`'s Table Click `bedroom_interactable` instance update
        - Got rid of `interact_later`
        - Last interact is `None`
        - Assigns `ms.table_click_stage`
    - Roll forward supporting screens
        - `roll_forward True`
        - Screen variants with `_live` suffixes
        - `bedroom_live` - New Screen!
        - `wardrobe_panel_live` - New Screen!
    - Exit warning unavailable
        - Used in `app_screen` directly
        - Removed from `profile_app` `chat_app`, `draft_app` where it was being used individually 

- `custom_systems.rpy` Major Update 
    - Comment Docs updated
    - Scene System Update 
        - New Functions 
            - `call_scene(screen_name, **kwargs)`
            - `call_panel(screen_name, **kwargs)`
        - New Labels 
            - `bedroom_click_handler` 
                - Performs main loop for prep & wrap phases  
                - Runs bedroom scene interactions 
            - `closet_click_handler`
                - Runs wardrobe_panel interactions 
    - Freeze System Update 
        - New Functions 
            - `prep_hint_set()` - Sets Prep Phase hint 
            - `wrap_hint_set()` - Set Wrap Phase hint 
            - `refresh_phase_hint()` - Judges which hint to refresh 
    - Game Mode System Update
        - `ms.live_click_map` - New Variable!
        - `ms.table_click_stage` - New Wrap Phase variable!
        - New Labels!
            - `prep_phase(clicks)`
            - `wrap_phase(clicks)`
        - Removed `prep_phase` and `wrap_phase` functions; Labels replace them 
        - New Functions!
            - Prep Phase Functions (replace `prep_phase` function)
                - `prep_phase_clicks(clicks)` - Map Click Scripts for Prep Phase 
                - `prep_phase_setup(clicks)`  - Set up before Prep Phase begins 
                - `prep_phase_cleanup()`      - Clean up after Prep Phase ends 
            - Wrap Phase Functions (replace `wrap_phase` function)
                - `wrap_phase_clicks(clicks)` - Map Click Scripts for Wrap Phase
                - `wrap_phase_setup(clicks)`  - Set up before Prep Phase begins 
                - `wrap_phase_cleanup()`      - Clean up after Prep Phase ends 
            - Call Script Functions (replaces old ones)
                - Only set up and clean up, no script calls inside anymore
                - Replaces `call_prep_script(label)`
                    - `call_prep_script_before()` & `call_prep_script_after()`
                - Replaces `call_prep_closet_script(label)`
                    - `call_closet_script_before()` & `call_closet_script_after()` 
                - Replaces `call_wrap_script(label)`
                    - `call_wrap_script_before()` & `call_wrap_script_after()`
                - Replaces `call_ui_script(label)`
                    - `call_ui_script_before()` & `call_ui_script_after()` 

### Dec 22, 2026 

- Beta Player Guide (v0.1.0)

- Button Disable ID updated for Wrap Phase ID Disables
    - Before: `tooltip` (Now `prep_phase` ID disabler)
    - Now: `"Night " + tooltip`
    - To differentiate IDs for `wrap_phase` and `prep_phase` 
        - In case `prep_phase` ever needs any ID Disablers
    - Files touched: 
        - `custom_systems.rpy` 
            - `wrap_phase_setup` function on `disable_id` call
            - `valid_button_ids` variable declaration 
        - `screens.rpy`
            - `bedroom_interactable` screen on `insensitive` logic
        - `demo/demo_wrap/demo_night_table_click.rpy` 
            - `disable_id` and `enable_id` calls

- Web & Beta Build Configs 
    - `config.web_input = False` - So custom input screen will appear on web build 
    - `config.developer = True` - For beta-only, giving beta players access to Developer Tools 

- Monster Silhouette - Demo Beta Build (v0.1.0-beta) distributed 
    - For all supported platforms: Windows, Linux, MacOS, & Web
    - Closed Beta (not publically available)

### Dec 23, 2026 

- Beta Player Guide (v0.1.0) Public Copy added to Documentation
    - Can be found through search 
    - Not on default site navigation
    - Disclaimer: Beta Player Guides contain spoilers for game content 

- Monster Silhouette - Closed Beta Launch (v0.1.0-beta)

- MonsterSilhouette - Itch DevLog (**Demo Closed Beta (0.1.0) is Live**)



