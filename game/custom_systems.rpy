## Monster Silhouette — Core Systems © 2026 SkumMell
##
## This program is free software: you can redistribute it and/or modify
## it under the terms of the GNU General Public License as published by
## the Free Software Foundation, either version 3 of the License, or
## (at your option) any later version.
##
## This program is distributed in the hope that it will be useful,
## but WITHOUT ANY WARRANTY; without even the implied warranty of
## MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
## GNU General Public License for more details.

## This file contains Custom Statements and related functions for Game Systems used in this project
## Mainly to interact with different systems through easy to use statements inside of script
## and easy to use functions  inside of screens, other parts of code, and dev console

################################################################################
## Initialization
################################################################################

init offset = -1 

## Variable Categorization Teminology 
##
##     Records (Accumulator) - Append-only log (values added, never removed)
##     State (Register)      - Temporary state (values get replaced)
##     Flags                 - Boolean (toggles between true / false)
##     Mapping               - Key -> Value Pairs
##     Set                   - A list of elements 
##
##     Sub Categories
##       Enum          - values constrained to a valid set
##       Nullable      - None / empty is a valid value
##       Costant       - values never change after init 
##

## List of Game Systems currently handled: 
##      Chat System 
##          record, show, and use nvl lines on script as chat instances
##          Chat App feature & functionality 
## 
##          nvl screen has been repurposed for this system
##              nvl lines now display on chat_box screen through this system &
##              nvl screen is transparent to the player
##
##          Chat Variables 
##              Records
##                  ms.chat_ranges                  - Recorded history ranges for chat blocks and buffers 
##                  ms.chat_timestamps              - Recorded timestamps to match chat_ranges 
##              State
##                Nullable 
##                  ms._chat_start_index            - History index at start of chat block or buffer
##                Nullable Enum
##                  ms._chat_contact                - Current contact for chat block 
##                Enum Set
##                 Nullable Set
##                  ms._freeze_waiting_contacts     - Contacts waiting to be answered (for contact freeze stash)
##              Flags 
##                  ms._in_chat_block               - Chat Block flag 
##                  ms._chat_time_change            - Time changed since last chat block or buffer flag 
##                  ms._chat_date_change            - Date changed since last chat block or buffer flag
##              Mapping
##                Constant
##                  ms.contact_online_schedule      - Online time windows for contacts
##
##      Draft System 
##          record draft variations, log book transcript, and export book transcript
##          Draft App feature & functionality
##
##          Draft Variables 
##              Records
##                  ms.transcript_log               - Recorded Draft Number and Version for transcript 
##                  ms._book_transcript             - Records correct content of book transcript (similar to _history_list)
##
##      Button Disabler System 
##          disable button functionality
##              Valid Button IDs includes all buttons that can be disabled
##
##          Three disabler levels
##              Global  - all buttons of all types 
##              Type    - all buttons of a specific type 
##              ID      - a specific button
##
##              Disabler level variables in conditionals
##                  Disabling overrides lower level conditions
##                  Enabling  only clears level, other level conditions still apply                  
##
##          Button Disabler Variables 
##              Flags 
##                  ms.disable_buttons              - Global Disabler
##              Mapping
##                Flags
##                  ms.disabled_button_types        - Button Type Disablers
##                Enum Set
##                 Nullable Set
##                  ms.disabled_button_ids          - Button ID Disablers
##                Constant 
##                  valid_button_ids                - All Valid Button IDs Mapped to their Button Types for Disabling
##                  app_to_exit                     - Maps App Buttons to App Exit Buttons
##                  exit_to_app                     - Reverse Mapping : App Exit to App Buttons
##
##          For Valid Button Types & IDs refer to 'valid_button_ids' Dictionary Variable
##              usage of invalid button types and ids cause statements and functions to fail,
##               causing a error message to be printed to console and the function to return without doing anything
##
##      Scene System
##          make use of screens as scenes
##          route button actions through click handlers for free-order interactive scenes 
##
##          Scene Variables 
##              Set
##                Constant 
##                  valid_notif_screens             - All Valid App Notification Screens
##                  all_panel_screens               - All Panel Type Screens (screens that will be open with show_app)
##              Mapping  
##                Nullable
##                  ms.notif_counts                 - Notification Counter mapped to screen
##              State  
##                Enum Set
##                 Nullable Set
##                  ms._open_panel_screens          - Panel Screens that are open
##
##      Sprite System 
##          manange screen embedded sprites through conditionals and variations 
##          and automize character sprite show functionality
##
##          Sprite Variables 
##              Mapping
##               Flags
##                  ms.sprite_status                - Visiblity flag for sprites 
##               Constant 
##                  sprite_variants                 - All valid sprite variants 
##                  sprite_pos_xpos                 - Position to xpos value 
##               Nullable 
##                  ms.sprite_character             - Persistent Character Sprites to carry over to next scene
##              Sets 
##               Constant 
##                  sprite_pos_order                - Ordered list of positions 
##              State 
##               Enum 
##                  ms.bedroom_bookshelf_drawers    - Current Bedroom Bookshelf Drawer Sprite Variant
##                  ms.lounge_sit_chime_door        - Current Lounge Sit Chime Door Sprite Variant 
##              Tranforms 
##                  _sprite_transform(pos)          - Transform for Character Sprite Positioning
##                  _sprite_centered                - Transform for Prop Sprite Positioning 
##          
##          Show/Hide Sprites 
##              Toggle visibility of sprites 
##              Refer to 'ms.sprite_status' dict for valid sprites and visibility values
##
##          Variant Sprites 
##              Change sprite from one variation to another 
##              Refer to 'sprite_variants' dict for valid sprites
##              Each sprite has a variable for current variant (matches keys of dict)
##
##          Character Sprites
##              Auto Position Character Sprites in master layer
##              Store Sprite information for persistent show through scene transitions (gets stored to 'ms.sprite_character')
##
##      Freeze System
##          freeze script progression until conditions are met
##          
##          Freeze Variables 
##            Constant
##             Mapping 
##              freeze_conditions                   - Freeze Conditions per flag_name 
##              freeze_hint                         - Freeze Hints per flag_name 
##            State 
##             Nullable Enum 
##              ms._current_hint                    - Current Freeze Hint
##              ms._freeze_stash_met                - Last flag_name for condition met in last freeze_stash call
##            Enum Set
##             Nullable Set
##              ms._freeze_stash                    - Remaning conditions for next freeze_stash call 
##
##      Game Mode System
##          change from regular script progression to a specific game mode with its own rules and conditions
##          
##          Game Modes
##              Prep Phase      - A game mode for the start of every day, before entering the main part of the day's script 
##              Lounge Arrival  - A game mode that transitions the player's arrival at the tea lounge to the main lounge narrative
##              Lounge Event    - A game mode for narrative events that occur once seated in the tea lounge
##
##          Game Mode Variables 
##            States
##              Enum 
##                ms.script_label_prefix                 - Prefix for script labels 
##            Prep Phase Mode Variables
##              Mapping
##                Constant 
##                  clothing_sprites                    - Category to Flag to Variable for clothing sprites 
##              Flags 
##                  ms._in_prep_phase                   - Prep Phase Flag 
##                  ms.ready_to_leave                   - Prep Phase Exit Flag 
##                  ms.key_attempted                    - Prep Phase Dynamic Hint Gater Flag
##                  ms.closet_clicked                   - Prep Phase Gating Flag for Exit (Completed closet click)
##                  ms.laptop_clicked                   - Prep Phase Gating Flag for Exit (Completed laptop click)
##                  ms.top_selected                     - Top Selected Flag 
##                  ms.bottom_selected                  - Bottom Selected Flag 
##            Lounge Arrival Variables
##              Flags 
##                  ms.seated_in_lounge                 - Lounge Arrival Exit Flag 
##            Wrap Phase Variables 
##              Flags
##                  ms._in_wrap_phase                   - Wrap Phase Flag 
##                  ms.ready_for_bed                    - Wrap Phase Exit Flag 
##                  ms.sleep_attempted                  - Wrap Phase Dynamic Hint Gater Flag
##                  ms.table_clicked                    - Wrap Phase Gating Flag for Exit (Completed table click)
##                  ms.monitor_clicked                  - Wrap Phase Gating Flag for Exit (Completed monitor click)
##              State
##                Enum
##                  ms.table_click_stage                - Track Table Click stage (key/wallet/laptop/done)
##
##
## (Note: Statements are intended for usage in script files.)
##
## List of Game System Statements currently registered: 
##  Chat System Statements
##      chat_start       "contact"      - begin recording chat range 
##      chat_end         "contact"      - end recording chat range
##      buffer_chat      nvl_who "text" - buffer message for chat 
##  Draft System Statements 
##      write_draft     "ver"           - record draft version suffix
##                                        supports the ch kwarg (ch="epilogue" by default)
##                                          write_draft "ver" ch "chapter"
##      transcript_line "text"          - record paragraph for transcript draft
##                                        supports the ch kwarg (ch="epilogue" by default)
##                                          transcript_line "text" ch "chapter"
##  Button Disabler System Statements
##      disable_global                  - disable ALL buttons (that can be disabled) with global disabler override 
##      enable_global                   - disable global disabler (button status now dependent on button type and id disablers)
##      disable_all                     - disable ALL buttons (that can be disabled) at all disabler levels
##      enable_all                      - enable ALL buttons (that can be disabled) at all disabler levels 
##      disable_type     "button_type"  - disable ALL buttons of button_type with button type disabler override
##      enable_type      "button_type"  - disable button type disabler for button_type (button status now dependent on id disablers)
##      disable_all_type "button_type"  - disable ALL buttons of button_type at all disabler levels
##      enable_all_type  "button_type"  - enable ALL buttons of button_type at all disabler levels 
##      disable_id       "button_id"    - disable buton with button_id at all disabler levels 
##      enable_id        "button_id"    - enable buton with button_id at all disabler levels 
##  Scene System Statements
##      show_scene       "screen"       - shows a screen on the scene layer (acts exactly like scene "picture.png")
##                                        character sprite persistence support with Sprite System
##      show_app         "app_screen"   - show a app screen on the scene layer (above current scene or show_scene)
##                                        handles app exit disabling
##      hide_app         "app_screen"   - hide app screen on scene layer
##                                        handles app exit enabling
##      show_panel       "panel_screen" - show a panel screen on the scene layer (above current scene or show_scene) 
##      hide_panel       "panel_screen" - hide panel screen on scene layer
##      show_notif       "notif_screen" - show a notification screen on the scene layer (above current scene or show_scene)
##                                        supports kwargs 
##                                           show_notif "notif_screen" kwarg "value"
##  Sprite System Statements 
##      show_sprite     "sprite_name"   - show a show/hide sprite 
##      hide_sprite     "sprite_name"   - hide a show/hide sprite
##      set_sprite      "sprite_name"   - set a variant sprite's image 
##                                        variant defaults to "default"
##                                        match a variant from sprite_variants for successful swap
##                                           set_sprite "sprite_name" "variant"
##      show_char       "tag" "attrs"   - show a character sprite 
##                                        supports persistent and pos kwargs 
##                                         (persistent=True, pos=None by default)
##                                           show_char "tag" "attrs" persistent Bool (True/False) 
##                                           show_char "tag" "attrs" pos "pos" (left/right/middle)
##                                        uses default image when no attrs are provided
##                                           show_char "tag"
##      hide_char       "tag"           - hides a character sprite 
##                                        removes from persistent character sprite list 
##  Freeze System Statements 
##      freeze_until     "flag_name"    - freeze script progression until flag_name condition is achieved
##  Game Mode System Statements
##      prep_phase        ""            - activates Prep Phase Game Mode and feeds click scripts to bedroom scene
##                                        should be called with a minimum number of click_scripts that fulfills prep_done
##                                           prep_phase "click_script_1" ... "click_script_n"
##      lounge_arrival    ""            - activates Lounge Arrival Game Mode and feeds click scripts to lounge_look scene
##                                        supports click_scripts but does not require them 
##      lounge_event      ""            - activates Lounge Event Game Mode and feeds click scripts to lounge_sit scene 
##                                        supports click_scripts but does not require them 
##      wrap_phase        ""            - activates Wrap Phase Game Mode and feed click scripts to bedroom scene 
##                                        automatically finds all fixed click_scripts or wrap_phase, 
##                                        feed any additional scripts or one to overwrite the automatically found one
##                                           wrap_phase "optional_click_script_1" ... "click_script_for_override_n"
##
##
## Game System Functions: 
##
## (Note: More detailed Documentation on usage of specific Functions are located above their own respective function blocks.)
##
## (Note: Not all functions are included in the comment block below!)
## (Any functions made directly into statements will not be included.)
## (Only functions useful to various parts of code are in the Utility Functions list.)
## (Only functions useful to the debugging of code are in the Debugger Functions list.)
## (Certain functions can be considered both Utility and Debugger Functions.)
##
## (Note: Utility Functions are primarily intended for usage in screens or as helpers.)
## (But may find themselves useful in other parts of code at some point.)
##
## List of Game System Utility Functions:
##  Chat System Utility Functions
##      get_chat_entries           (contact)                   - read chat entries / history linked to contact 
##      _contact_scheduled_online  (contact)                   - check if a contact is scheduled to be online 
##      is_contact_online          (contact)                   - check if a contact is online 
##  Draft System Utility Functions 
##      print_transcript           (ch="epilogue")             - read book transcript for chapter ch
##  Button Disabler System Utility Functions 
##      button_disabled            (button=None, report=False) - returns a boolean on whether buttons are globally disabled, 
##                                                               a specific button type is disabled or 
##                                                               a specific button id is disabled depending on input
##                                                               (optionally use report=True to receive console printed report 
##                                                                on global disabler, or button id / button type requested.)
##  Scene System Utility Functions
##      show_scene                 (screen_name, **kwargs)     - show a screen on scene (master) layer 
##                                                               handles reshowing persistent character sprites 
##      show_app                   (screen_name, **kwargs)     - show a app screen on scene (master) layer on top of current scene,
##                                                               used for show_panel statement as well
##      hide_app                   (screen_name)               - hide a app screen on scene (master layer) + used in hide_panel too
##      show_notif                 (screen_name, **kwargs)     - show a notif screen on scene (master layer) on top of current scene 
##                                                               input validation with valid_notif_screens 
##                                                               if notif_screen is already showing hides it first 
##      open_app_exclusive         (app_screen)                - shows an app and explicitly hides all other apps 
##                                                               forces up keep for _open_panel_screens 
##      call_scene                 (screen_name, **kwargs)     - calls a screen on scene (master) layer
##                                                               handles reshowing persistent character sprites 
##      call_panel                 (screen_name, **kwargs)     - calls a panel screen on scene (master) layer on top of current scene
##  Sprite System Utility Functions 
##      _snapshot_persistent       ()                          - takes a snapshot of character sprite
##                                                               information, saving tag to attr and pos
##      _next_sprite_position      ()                          - determines next unoccupied position for sprite
##                                                               based on sprite_pos_order
##      _sprite_tag                (tag)                       - makes sure tag has the "_sprite" suffix, 
##                                                               if not, attach it to the end of the tag
##  Freeze System Utility Functions 
##      flag_check                 (flag_name)                 - returns a boolean on whether the flag_name condition is True or False
##      app_open                   (app_screen)                - returns a boolean on whether the app_screen is currently open on the master layer
##      contact_open               (contact_name)              - returns a boolean on whether the contact_name is the current ms.active_contact or not
##      computer_ui_mini_open      ()                          - returns a boolean on whether the computer_ui_mini screen is currently open on the master layer
##      prep_done_condition        ()                          - returns a boolean on whether the prep phase complete conditions are met or not
##      lounge_seated_condition    ()                          - returns a boolean on whether the lounge arrival complete conditions are met or not
##      apps_closed                ()                          - returns a boolean on whether all app screens are currently closed
##      is_computer_ui             ()                          - returns a boolean on whether any variation of the Computer UI is currently open
##      wrap_done_condition        ()                          - returns a boolean on whether the wrap phase complete conditions are met or not 
##      prep_hint_set              ()                          - sets up Prep Phase Hint 
##      wrap_hint_set              ()                          - sets up Wrap Phase Hint 
##      refresh_phase_hint         ()                          - automatically refresh the appropriate Phase's hint, or reset hint if not in any phase
##  Game Mode System Utility Functions
##      open_wardrobe              (click_map)                 - shows wardrobe panel on scene (master layer) and sets Bedroom Button Disabler =True
##      close_wardrobe             ()                          - hides wardrobe panel on scene (master layer) and sets Bedroom Button Disabler =False 
##      call_prep_script_before    ()                          - Does set up to call a prep phase script 
##      call_prep_script_after     ()                          - Does clean up after calling a prep phase script
##      call_closet_script_before  ()                          - Does set up to call a closet script 
##      call_closet_script_after   ()                          - Does clean up after calling a closet script
##      call_wrap_script_before    ()                          - Does set up to call a wrap phase script 
##      call_wrap_script_after     ()                          - Does clean up after calling a wrap phase script
##      call_ui_script_before      ()                          - Does set up to call a ui script 
##      call_ui_script_after       ()                          - Does clean up after calling a ui script
##      get_clothing_info          (sprite_name)               - returns category and flag as clothing info for sprite_name
##      get_same_category_flags    (sprite_name)               - returns flags for all sprite_names in the same category as sprite_name except sprite_name itself
##      
##
## (Note: Debugger Functions are intended for usage in console.)
##
## List of Debugger Functions:
##  Button Disabler System Debugger Functions 
##      button_disabled        (button=None, report=False)
##          - Check whether a button, button type or the global disabler is disabled or not 
##          - (boolean return)
##          - (report=True adds:)
##              (report on inner flags, 
##                         including where disabled status is coming from 
##                         if the button or button type given is disabled
##               printed to console)
##      button_disabler_status (global_btn=True, btn_type=True, btn_id=True, disabled=True, enabled=True, inline=False)
##          - Check button disabler status 
##          - (prints organized list of status of disablers to console)
##
##
## Game System Labels: 
##
## (Note: More detailed Documentation on usage of specific Labels are located above their own respective label blocks.)
##
## (Note: Not all systems will have labels.)
## (System labels take care of setting up phases or handling actions/clicks through calls.)
## (Label workflows are generally creted for the purpose of rollback and roll forward compatibility.)
##
## List of Game System Labels:
##  Scene System Labels
##      bedroom_click_handler        - Uses call screen on bedroom_live and bedroom and routes click functionality
##                                     through Return actions in buttons attached to bedroom scene 
##      closet_click_handler         - Uses call screen on wardrobe_panel_live and wardrobe_panel and routes click 
##                                     functionality through Return actions in buttons attached to wardrobe panel 
##  Game Mode System Labels
##      prep_phase                   - Sets up Prep Phase, calls bedroom_click_handler for interactive part of scene
##                                     then cleans up afterward before turning to the label it was called from
##      wrap_phase                   - Sets up Wrap Phase, calls bedroom_click_handler for interactive part of scene
##                                     then cleans up afterward before turning to the label it was called from
##

## Parsing 
python early: 

    # Standard Parsing (Single Argument - String)
    def parse_std(lex): 
        arg = lex.string()
        lex.eol()
        return arg 

    ## Parse no parameters
    def parse_no(lex): 
        return None 

    # Parse Clicks
    # Parses strings until end of line
    def parse_clicks(lex): 
        clicks = []

        ## Parse all clicks until end of line
        while not lex.eol(): 
            clicks.append(lex.string())

        return clicks

################################################################################
## Chat System #################################################################
##
## Tracks chat conversation ranges in script so Chat App can render 
## per-conversation history and stay accurate across save / load. 
##
## Usage format: 
##
##      buffer_chat nvl_who "message buffer 1" (records) # Use when Chat is not open. 
##                                                        # Helps trigger render for buffered messages 
##                                                        # outside of a chat block
##                                                        # Recorded as an individual chat range entry 
##      "narration 1"
##      "narration 2"
##
##      show_scene "computer_ui"
##      show_app "chap_app"
##
##      chat_start "contact" 
##      nvl_character "message 1" (records)
##      nvl_character "message 2" (records)
##      "narration 3"
##      nvl_character "message 3" (records)
##      "narration 4"
##      chat_end "contact"

## Chat System Variables 

## Chat Range Storage 
## ms.chat_ranges = { "And": [(0, 5), (12, 18)], "Golden Manager": [(6, 11)], ...}
## (start_index, end_index)
default ms.chat_ranges = {}

# Chat Timestamps Storage
## ms.chat_timestamps = { "And": [(0, "Fri Sep 26", " 3:00 AM"), (12, "", " 5:00 PM")]}
## (start_index, ms.abyss_date if changed from last date saved otherwise blank, ms.abyss_time)
default ms.chat_timestamps = {}

## Temporary state between chat_start and chat_end
default ms._chat_start_index = None 
default ms._chat_contact = None

## In Chat Flag 
default ms._in_chat_block = False

## Chat Timestamp flags
default ms._chat_time_change = True
default ms._chat_date_change = True

## Online Status Schedule 
## For later feature implementation - Scaffolding
## Maps contact to list of time windows when they're online 
##   contact_online_schedule["And"] = [("9:00 AM", "11:00 PM")]
define contact_online_schedule = {}

## When in a contact freeze add contact to set 
default ms._freeze_waiting_contacts = set()

## Chat System Statements 
python early: 

    # Parse a Python expression (Character) followed by a string
    def parse_buffer_chat(lex): 
        who = lex.simple_expression()
        what = lex.string() 
        lex.eol()
        return (who, what)

    ## chat_start "contact"
    def execute_chat_start(contact): 
        chat_start(contact)

    renpy.register_statement(
        name = "chat_start",
        parse = parse_std, 
        execute = execute_chat_start,
    )

    ## chat_end "contact"
    def execute_chat_end(contact):
        chat_end(contact)

    renpy.register_statement(
        name = "chat_end",
        parse = parse_std,
        execute = execute_chat_end,
    )

    ## buffer_chat nvl_who "text"
    def execute_buffer_chat(info): 
        who, what = info
        who = eval(who)

        buffer_chat(who, what)
    
    renpy.register_statement(
        name="buffer_chat", 
        parse = parse_buffer_chat, 
        execute = execute_buffer_chat
    )

## Chat System Functions
init python: 

    # Start a Chat Block 
    def chat_start(contact): 

        contact = renpy.substitute(contact) # Makes "chat_start [variable]" possible

        store.ms._chat_start_index = len(_history_list)
        store.ms._chat_contact = contact 
        store.ms._in_chat_block = True

        # Disable all Contact Buttons
        disable_all_type("contact_button")

        # Enable Contact Button
        enable_id(ms._chat_contact)

        ## Timestamps
        existing = store.ms.chat_timestamps.get(contact, [])
        last_date = next((e[1] for e in reversed(existing) if e[1]), None) # Last non empty date
        last_time = next((e[2] for e in reversed(existing) if e[2]), None) # Last non empty time

        today = store.ms.abyss_date.strftime("%a, %b %d")
        now = store.ms.abyss_time

        store.ms._chat_date_change = (last_date != today)
        store.ms._chat_time_change = True
        # store.ms_chat_time_change = (last_time != now) 
        # Change to this after mapping and changing last clock times on script 

    # End a Chat Block 
    def chat_end(contact): 

        contact = renpy.substitute(contact) # Makes "chat_end [variable]" possible

        if contact != store.ms._chat_contact:
            raise Exception(
                "chat_end contact (%r) doesn't match chat_start (%r)"
                % (contact, store.ms._chat_contact)
            )

        store.ms.chat_ranges.setdefault(contact, []).append(
            (store.ms._chat_start_index, len(_history_list))
        )

        if store.ms._chat_date_change:
            date = store.ms.abyss_date.strftime("%a, %b %d")  # "Fri, Sep 26" etc
        else:
            date = ""

        if store.ms._chat_time_change:

            time = store.ms.abyss_time
        else:
            time = ""

        store.ms.chat_timestamps.setdefault(contact, []).append(
            (store.ms._chat_start_index, date, time)
        )

        store.ms._chat_start_index = None
        store.ms._chat_contact = None
        store.ms._in_chat_block = False
        store.ms._chat_date_change = False
        store.ms._chat_time_change = False

        # Restore every contact with chat history 
        for c in store.ms.chat_ranges: 
            enable_id(c)

        # Re-enable Chat Exit Button
        if renpy.get_screen("chat_app", layer="master"): 
            if not store.ms._freeze_stash: 
                # Enable Exit Button
                enable_id("Chat")

    ## Buffer Chat before it's open with messages from other characters
    def buffer_chat(who, what): 

        contact = who.name

        standalone = not store.ms._in_chat_block 

        if standalone: 
            start = len(_history_list)

        who(what, interact=False)

        if standalone: 
            end = len(_history_list)

            ## Evaluate Time Stamps
            existing = store.ms.chat_timestamps.get(contact, [])
            last_date = next((e[1] for e in reversed(existing) if e[1]), None) # Last non empty date
            last_time = next((e[2] for e in reversed(existing) if e[2]), None) # Last non empty time

            today = store.ms.abyss_date.strftime("%a, %b %d")
            date = today if last_date != today else ""

            now = store.ms.abyss_time
            time = now # if last_date != now else ""
            # Change to this after mapping and changing last clock times on script 

            ## Update Ranges & Time Stamps 
            store.ms.chat_ranges.setdefault(contact, []).append((start, end))
            store.ms.chat_timestamps.setdefault(contact, []).append((start, date, time))

    ## Chat History Reader
    def get_chat_entries(contact): 
        """
        Returns a list of HistoryEntry objects belong to `contact`, 
        concatenated from all its recorded ranges in script order, 
        filter to kind == "nvl"
        """

        result = []

        for i, (start, end) in enumerate(ms.chat_ranges.get(contact, [])):
            ## Grab corresponding timestamp
            ts = ms.chat_timestamps.get(contact, [])[i]

            ## If timestamp date not empty append date value
            if ts[1]: 
                result.append({"type": "date", "value": ts[1]})
            
            ## Append time value
            result.append({"type": "time", "value": ts[2]})

            for h in _history_list[start:end]: 
                if h.kind == "nvl": 
                    result.append(h) # Flag type message

        return result

    ## Checks contact online schedule - Scaffolding
    def _contact_scheduled_online(contact): 
        # ms.abyss_time == contact_online_schedule[contact]

        return False 

    ## Check whether contact is online or not
    def is_contact_online(contact): 

        # Online if in contact's Freeze
        if contact in store.ms._freeze_waiting_contacts: 
            return True 

        # Online if Player Character
        if contact == "The Abyss Stares Back": 
            return True 

        return _contact_scheduled_online(contact)

################################################################################
## Draft System ################################################################
##
## Store draft variations of route, print out correct draft variation
##
## Usage format: 
##
##      # Inside a book_draft label 
##      # n is draft_number
##      label book_draftn: 
##          
##          if ms.suspicion <= value: 
##              write_draft "a" # Set up the latest draft version suffix (last character of draft_version)
##                              # Saves ms.transcript_log (n, last_version + "a")
##                              # Calls label book_draft{n}_{last_version + "a"}
##                              # Ensure book_draft labels are called in increasing order 0-9 (n) in script
##
##      # Inside a book_draft variation label 
##      # n is draft_number 
##      # v is draft_version (a series of n letters)
##      label book_draftn_v: 
##
##          transcript_line "paragraph 1"
##      
##          transcript_line "paragraph 2"
##
##          transcript_line "paragraph 3"

## Draft System Variables

## Draft Transcript Log
## (draft_number, draft_version)
## where draft_version is a series of n (draft_number) letters
default ms.transcript_log = {
    "epilogue": [(0, "")]
}

## Draft Book Transcript 
## Content of book transcript so far
default ms._book_transcript = {"epilogue": []}

## Draft System Statements 
python early: 

    # Draft Parsing 
    # A String (text or ver) 
    # Kwarg Support for "ch"
    def parse_draft(lex): 

        string = lex.string()
        ch = None

        # kwarg "ch"
        while not lex.eol(): 
            if lex.keyword("ch"): 
                ch = lex.string()
            else: 
                lex.error("Parse Error: Unknown Keyword. \nAccepted keywords: 'ch'. \nPotential error sources: 'transcript_line', 'write_draft'")

        return (string, ch)

    ## transcript_line "text"
    ## transcript_line "text" ch "chapter"
    def execute_transcript_line(info): 

        text, ch = info
        transcript_line(text, ch)

    renpy.register_statement(
        name = "transcript_line", 
        parse = parse_draft, 
        execute = execute_transcript_line,
    )

    ## write_draft "ver"
    ## write_draft "ver" ch "chapter"
    def execute_write_draft(info): 

        ver, ch = info
        write_draft(ver, ch)

    renpy.register_statement(
        name = "write_draft", 
        parse = parse_draft, 
        execute = execute_write_draft,
    )

## Draft System Functions 
init python: 

    ## Append a script line to book transcript as a paragraph
    def transcript_line(text, ch=None): 

        if ch is None: 
            ch = "epilogue"

        store.ms._book_transcript.setdefault(ch, []).append(renpy.substitute(text))

    ## Write Transcript Log 
    def write_draft(ver, ch=None): 

        if ch is None: 
            ch = "epilogue"

        # Transcript Log 
        log = store.ms.transcript_log.setdefault(ch, [(0, "")])
        
        # Grab last transcript log
        prev_num, prev_ver = log[-1]

        # New transcript log
        n = prev_num + 1
        v = prev_ver + ver 
        log.append((n, v))

        draft_name = "demo_book_draft{}_{}".format(n, v) # DEMO Content 

        renpy.call_in_new_context(draft_name)

    ## "Print" Book Transcript 
    def print_transcript(ch="epilogue"): 

        """
        Returns the flat list of paragraph strings accumulated for chapter 'ch', 
        in the order they were written across all days. 
        Used by draft_app screen to render book transcript content. 
        """

        return store.ms._book_transcript.get(ch, [])

################################################################################
## Button Disabler System ######################################################
##
## Tracks, disables and enables buttons that can be disabled
##
## Usage format: 
##      enable_global
##
##      ## removes global button disabler override
##      ## button disabled status now depends on lower levels (button type disabler & button id disabler)
##      
##      disable_type "button_type"
##
##      ## all buttons of button_type no longer do anything
##      ## does not change lower level disablers (button id disabler)
##      ## does not change global disabler
##      ## disable_id for a button of button_type is redundant while this is on
##      
##
##      disable_id "button_id" 
##
##      ## button with button_id no longer does anything
##      ## does not change button type disabler nor global disabler
##      ## redudant if button type disabler for button type of button_id or global disabler is already on
##
##      enable_type "button_type" 
##
##      ## removes button type disabler override for button_type
##      ## removes global disabler override if it's on
##      ## button disabled status now depends on lower level (button id disabler)
##
##      disable_global
##
##      ## all buttons that can be disabled all no longer do anything
##      ## does not change lower level disablers (button type disablers & button id disabler)
##      ## disable_type and disable_id are redundant when this is on
##
##      enable_id "button_id"
##
##      ## removes button id disabler for button_id
##      ## removes button type disabler override for button type of button_id if it's on
##      ## removes global disabler override if it's on
##      ## button with button_id now works
##
##      disable_all
##
##      ## all buttons that can be disabled no longer do anything
##      ## turns on ALL button disablers at all levels (global, button type, button id)
##
##      enable_all_type "button_type"
##
##      ## removes button type disabler override for button_type
##      ## removes all button id disablers for button ids of button_type
##      ## removes global disabler override if it's on
##      ## all buttons of button_type now work
##
##      enable_all
##      
##      ## removes ALL disablers at all levels (global, button type, button id)
##      ## all buttons now work
##
##      disable_all_type "button_type"
##  
##      ## all buttons of button_type no longer do anything
##      ## turns on all button id disablers for button ids of button_type
##      ## does not change global disabler
##      ## enable_id for a button of button_type is redundant while this is on
 
## Button Disabler System Variables 

# Universally disable all buttons that can be disabled
default ms.disable_buttons = False 

# Universally disable buttons for a specific type
default ms.disabled_button_types = { 
    "app_exit": False,           # App Exit buttons
    "app_button": False,         # App buttons
    "contact_button": False,     # Contact buttons
    "prep_busy": False,          # Bedroom Interactables for Prep Phase 
    "closet_busy": False,        # Wardrobe Interactables
    "lounge_busy": False,        # Lounge - Looking In & Seating Down Interactables 
    "wrap_busy": False,          # Bedroom Interactables for Wrap Phase
    "ui_exit": False,            # UI Exit Button
}

# List of individual disabled buttons
default ms.disabled_button_ids = { 
    "app_exit": set(),          # List of Apps with disabled exit button
    "app_button": set(),        # List of disabled Apps
    "contact_button": set(),    # List of disabled contacts
    "prep_busy": set(),         # List of disabled prep phase interactables
    "closet_busy": set(),       # List of disabled wardrobe interactables
    "lounge_busy": set(),       # List of disabled lounge interactables
    "wrap_busy": set(),         # List of disabled wrap phase interactables
    "ui_exit": set(),           # List of UI Exit buttons (Only 1)
}

init python: 
    # Valid Button IDs Roster
    valid_button_ids = { 

        "app_exit": {
            "Profile", "Chat", "Draft"
        },

        "app_button": {
            "profile_app", "chat_app", "draft_app"
        },

        "contact_button": {
            "And", "At You", "Golden Manager", "The Abyss Stares Back", "Stare Into The Abyss"
        },

        "prep_busy": { },

        "closet_busy": { },

        "lounge_busy": { },

        "wrap_busy": { 
            "Night Table", "Night Monitor", "Night Bed"
        },

        "ui_exit": { }
    }

    # Mapping between App Button and Exit Button 
    app_to_exit = { 
        "profile_app": "Profile",
        "chat_app": "Chat", 
        "draft_app": "Draft"
    }

    # Reverse mapping
    exit_to_app = {v: k for k, v in app_to_exit.items()}

## Button Disabler System Statements
python early: 

    ## disable_global
    def execute_disable_global(x): 
        disable_global()

    renpy.register_statement(
        name = "disable_global",
        parse = parse_no, 
        execute = execute_disable_global,
    )

    ## enable_global
    def execute_enable_global(x): 
        enable_global()

    renpy.register_statement(
        name = "enable_global",
        parse = parse_no, 
        execute = execute_enable_global,
    )

    ## disable_all
    def execute_disable_all(x): 
        disable_all()

    renpy.register_statement(
        name = "disable_all", 
        parse = parse_no,
        execute = execute_disable_all,
    )

    ## enable_all
    def execute_enable_all(x): 
        enable_all()

    renpy.register_statement(
        name = "enable_all",  
        parse = parse_no,
        execute = execute_enable_all, 
    )

    ## disable_type "button_type"
    def execute_disable_type(button_type): 
        disable_type(button_type)

    renpy.register_statement(
        name = "disable_type",
        parse = parse_std, 
        execute = execute_disable_type,
    )

    ## enable_type "button_type"
    def execute_enable_type(button_type): 
        enable_type(button_type)

    renpy.register_statement(
        name = "enable_type",
        parse = parse_std, 
        execute = execute_enable_type,
    )

    ## disable_all_type "button_type"
    def execute_disable_all_type(button_type): 
        disable_all_type(button_type)

    renpy.register_statement(
        name = "disable_all_type",
        parse = parse_std, 
        execute = execute_disable_all_type,
    )

    ## enable_all_type "button_type"
    def execute_enable_all_type(button_type): 
        enable_all_type(button_type)

    renpy.register_statement(
        name = "enable_all_type",
        parse = parse_std, 
        execute = execute_enable_all_type,
    )

    ## disable_id "button_id"
    def execute_disable_id(button_id): 
        disable_id(button_id)

    renpy.register_statement(
        name = "disable_id", 
        parse = parse_std, 
        execute = execute_disable_id, 
    )

    ## enable_id "button_id"
    def execute_enable_id(button_id): 
        enable_id(button_id)

    renpy.register_statement(
        name = "enable_id", 
        parse = parse_std, 
        execute = execute_enable_id, 
    )

## Button Disabler System Functions

## Disable Buttons through the appropriate channels
init python: 

    ## Turn on global disabler
    ## Prevents all valid buttons (for disabling) from working
    ## Does not touch lower levels
    def disable_global(): 

        store.ms.disable_buttons = True

    ## Turn off global disabler
    ## Buttons may still be disabled by lower levels
    def enable_global(): 

        store.ms.disable_buttons = False

    ## Turn on all disablers
    ## Disables all buttons in all levels 
    def disable_all(): 
        ## Turn on global disabler
        store.ms.disable_buttons = True 

        ## Turn on all button type disablers
        for t in ms.disabled_button_types:
            ms.disabled_button_types[t] = True

        ## Turn on all button id disablers
        for t in valid_button_ids:
            ms.disabled_button_ids[t] = set(valid_button_ids[t])
    
    ## Turn off all disablers (global, button type, button ids)
    ## Enables all buttons in all levels
    def enable_all(): 
        ## Turn off global disabler 
        store.ms.disable_buttons = False 

        ## Turn off all button type disablers 
        for t in ms.disabled_button_types:
            ms.disabled_button_types[t] = False

        ## Turn off all button id disablers
        for t in ms.disabled_button_ids:
            ms.disabled_button_ids[t] = set()

    ## Turn on button type disabler
    ## Prevents valid buttons (for disabling) of button type from working
    ## Does not touch other levels
    def disable_type(button_type):

        # Invalid input 
        if button_type not in valid_button_ids:
            print(f"'{button_type}' is not a valid button type.")
            return

        # Turn on button type disabler for 'button_type'
        ms.disabled_button_types[button_type] = True

        renpy.restart_interaction()

    ## Turn off button type disabler
    ## Buttons may still be disabled by lower levels
    def enable_type(button_type): 

        # Invalid input
        if button_type not in valid_button_ids:
            print(f"'{button_type}' is not a valid button type.")
            return

        # Turn off global disabler if it's not already off
        if ms.disable_buttons:
            store.ms.disable_buttons = False

        # Turn off button type disabler for 'button_type'
        ms.disabled_button_types[button_type] = False

        renpy.restart_interaction()

    ## Turn on button id disabler
    ## Prevent button of (valid) button id from working
    ## Does not touch other levels
    def disable_id(id):

        ## Invalid input 
        if not any(id in valid_button_ids[t] for t in valid_button_ids):
            print(f"'{id}' is not a valid button id.")
            return

        ## Grab button type of button id
        button_type = next((t for t in valid_button_ids if id in valid_button_ids[t]), None)

        ## Add button id to set of disabled button ids
        if id not in ms.disabled_button_ids[button_type]:
            ms.disabled_button_ids[button_type].add(id)

    ## Turn on all button disablers for button type
    ## Disables button type in all levels
    def disable_all_type(button_type): 
        # Invalid input 
        if button_type not in valid_button_ids:
            print(f"'{button_type}' is not a valid button type.")
            return
        
        ## Turn on button type disabler for 'button_type'
        ms.disabled_button_types[button_type] = True

        ## Turn on all button id disablers for 'button_type'
        ms.disabled_button_ids[button_type] = set(valid_button_ids[button_type])

    ## Turn off all button disablers for button type
    ## Enables button type in all levels
    def enable_all_type(button_type): 

        ## Invalid input 
        if button_type not in valid_button_ids:
            print(f"'{button_type}' is not a valid button type.")
            return
        
        ## Turn off global disabler
        store.ms.disable_buttons = False

        ## Turn off button type disabler for 'button_type'
        ms.disabled_button_types[button_type] = False

        ## Turn off button id disablers for 'button_type'
        ms.disabled_button_ids[button_type] = set()

    ## Turn off button id disabler
    ## Enables button id in all levels
    def enable_id(id): 

        ## Invalid input 
        if not any(id in valid_button_ids[t] for t in valid_button_ids):
            print(f"'{id}' is not a valid button id.")
            return

        ## Grab button type of button id
        button_type = next((t for t in valid_button_ids if id in valid_button_ids[t]), None)

        ## Remove button id from set of disabled button ids if it's there
        if id in ms.disabled_button_ids[button_type]:
            ms.disabled_button_ids[button_type].discard(id)

        else:
            ## If button_type set is empty and button type disabler is on
            ## add all other valid buttons to button_type set except button id
            if ms.disabled_button_types[button_type] and not ms.disabled_button_ids[button_type]:
                for other_id in valid_button_ids[button_type]:
                    if other_id != id:
                        ms.disabled_button_ids[button_type].add(other_id)

        # Turn off button type disabler if it's not already off
        if ms.disabled_button_types[button_type]:
            ms.disabled_button_types[button_type] = False

        # Turn off global disabler if it's not already off
        if ms.disable_buttons:
            store.ms.disable_buttons = False

## Debugger Functions 
##   button_disabled(button=None, report=False)
##   button_disabler_status(global_btn=True, btn_type=True, btn_id=True, disabled=True, enabled=True, inline=False)
##
## Usage format: 
##      
##      (In console)
##
##      button_disabled: 
##          (Optionally can be used in a if statement since it returns a boolean)
##
##          (Note: if button is not a valid button type or button id it will return 1)
##
##          default parameters : 
##              button=None, report=False
##
##
##          default :
##
##              button_disabled()                        - boolean check if global disabler is on or off
##                                                         report stating whether buttons are globally disabled or not
##          with optional parameters: 
##
##              button_disabled(button=button_type)      - boolean check if button type is disabled or not
##                                                         report stating how button type is disabled
##                                                         through global disabler, button type disabler or both
##                                                         or says it's enabled
##              button_disabled(button=button_id)        - boolean check if button is disabled or not
##                                                         report stating how button id is disabled
##                                                         through global disabler, button type disabler, button id disabler
##                                                         a combination of two or all three 
##                                                         or says it's enabled
##              button_disabled(report=True)             - to enable console report prints
##
##
##      button_disabler_status: 
##          (Console only. It doesn't return anything. It only prints to console)
##
##          (status report is a organized list of all disablers, divided in groups between those who 
##          are disabled and those who aren't)
##
##          default parameters : 
##              global_btn=True, btn_type=True, btn_id=True, disabled=True, enabled=True, inline=False
##
##          default :           
##              button_disabler_status()                 - prints out a full status report of button disablers in all levels
## 
##          with optional parameters: 
##
##              button_disabler_status(global_btn=False) - does not print out report on global button disabler status
##              button_disabler_status(btn_type=False)   - does not print out report on button type   disabler status
##              button_disabler_status(btn_id=False)     - does not print out report on button id     disabler status
##
##              (if global_btn, btn_type, and btn_id all =False it will be treated as if global_btn=True)
##          
##              button_disabler_status(disabled=False)   - does not print out list of disabled button types and ids in report
##              button_disabler_status(enabled=False)    - does not print out list of enabled  button types and ids in report
##
##              (if both disabled and enabled both =False it will be treated as if disabled=True)
##              (no effect if btn_type and btn_id are both set to False)
##
##              button_disabler_status(inline=True)      - make status report for button type and button id disablers
##                  print in a line (per button type for the button id disabler)
##                  to prevent taking up space vertically on console print

init python: 

    ## Boolean check whether a button, button type or global disabler is disabled 
    ## leave button parameter empty if you want to check global disabler
    ## report=False if you don't want the report to print on console 
    def button_disabled(button=None, report=False):

        ## Searching by button type or button id
        if button != None:

            ## 'button' is a button type - Searching by button type
            if button in valid_button_ids:

                ## Disabled through global disabler
                if ms.disable_buttons:
                    msg = f"Buttons of '{button}' type are DISABLED globally.\n\n"

                    msg += "Flags:\n"
                    msg += "  - global button disabler (True)\n"

                    # AND Disabled through button type
                    if ms.disabled_button_types[button]:
                        msg += f"  - {button} type disabler (True)"
                    else:
                        msg += f"  - {button} type disabler (False)"

                    if report:
                        print(msg)

                    return True

                else:

                    ## Disabled through button type
                    if ms.disabled_button_types[button]:
                        msg = f"Buttons of '{button}' type are DISABLED.\n\n"

                        msg += "Flags:\n"
                        msg += "  - global button disabler (False)\n"
                        msg += f"  - {button} type disabler (True)"

                        if report:
                            print(msg)

                        return True

                    else:
                        msg = f"Buttons of '{button}' type are ENABLED.\n\n"

                        msg += "Flags:\n"
                        msg += "  - global button disabler (False)\n"
                        msg += f"  - {button} type disabler (False)"

                        if report:
                            print(msg)

                        return False

            ## 'button' is a button id
            elif any(button in valid_button_ids[t] for t in valid_button_ids):

                ## Grab button type of button id
                button_type = next((t for t in valid_button_ids if button in valid_button_ids[t]), None)

                ## Disabled through global disabler
                if ms.disable_buttons:
                    msg = f"Button '{button}' of '{button_type}' type is DISABLED globally.\n\n"

                    msg += "Flags:\n"
                    msg += "  - global button disabler (True)\n"

                    ## AND Disabled through button type disabler
                    if ms.disabled_button_types[button_type]:
                        msg += f"  - {button_type} type disabler (True)\n"

                        ## AND Disabled through button id disabler
                        if any(button in ms.disabled_button_ids[t] for t in ms.disabled_button_ids):
                            msg += f"  - {button} id disabler (True)"
                        else:
                            msg += f"  - {button} id disabler (False)"

                    else:
                        msg += f"  - {button_type} type disabler (False)\n"

                        if any(button in ms.disabled_button_ids[t] for t in ms.disabled_button_ids):
                            msg += f"  - {button} id disabler (True)"
                        else:
                            msg += f"  - {button} id disabler (False)"

                    if report:
                        print(msg)

                    return True

                else:
                    ## Disabled through button type disabler
                    if ms.disabled_button_types[button_type]:
                        msg = f"Button '{button}' of '{button_type}' type is DISABLED by {button_type} type.\n\n"

                        msg += "Flags:\n"
                        msg += "  - global button disabler (False)\n"
                        msg += f"  - {button_type} type disabler (True)\n"

                        if any(button in ms.disabled_button_ids[t] for t in ms.disabled_button_ids):
                            msg += f"  - {button} id disabler (True)"
                        else:
                            msg += f"  - {button} id disabler (False)"

                        if report:
                            print(msg)

                        return True

                    else:
                        ## Disabled through button id disabler
                        if any(button in ms.disabled_button_ids[t] for t in ms.disabled_button_ids):
                            msg = f"Button '{button}' of '{button_type}' type is individually DISABLED.\n\n"

                            msg += "Flags:\n"
                            msg += "  - global button disabler (False)\n"
                            msg += f"  - {button_type} type disabler (False)\n"
                            msg += f"  - {button} id disabler (True)"

                            if report:
                                print(msg)

                            return True

                        else:
                            msg = f"Button '{button}' of '{button_type}' type is ENABLED.\n\n"
                            msg += "Flags:\n"
                            msg += "  - global button disabler (False)\n"
                            msg += f"  - {button_type} type disabler (False)\n"
                            msg += f"  - {button} id disabler (False)"

                            if report:
                                print(msg)

                            return False
            
            ## Invalid Parameter
            else:
                msg = f"'{button}' is not a valid button type or button id."

                if report:
                    print(msg)

                return 1

        ## Search Global Disabler only
        else:
            if ms.disable_buttons:
                msg = "Buttons are DISABLED globally.\n\n"

                msg += "Flags:\n"
                msg += "  - global button disabler (True)\n"

                if report:
                    print(msg)

                return True

            else:
                msg = "Buttons are NOT disabled globally.\n\n"

                msg += "Flags:\n"
                msg += "  - global button disabler (False)\n"

                if report:
                    print(msg)

                return False

    ## Check for disable status of buttons 
    ## Returns an global button status and a organized list of button types and button ids 
    ## global_btn, btn_type, btn_id = False 
    ##   if you don't the Global, Type, Individual status of buttons respectively
    ##      if you set both of them to False it will be treated as though global_btn is True
    ##
    ## enabled, disabled = False
    ##   if you don't want the enabled or disabled list of button types or button ids 
    ##       if you set both of them to False it will be treated as though disabled is True
    ##   
    def button_disabler_status(global_btn=True, btn_type=True, btn_id=True, disabled=True, enabled=True, inline=False):

        report = ""

        if not global_btn and not btn_type and not btn_id: 
            global_btn = True

        if global_btn:
            if ms.disable_buttons:
                report += "Buttons are Globally DISABLED."
            else:
                report += "Buttons are NOT Globally Disabled."
            
            report += "\n\n"

        if btn_type:

            if not disabled and not enabled:
                disabled = True

            disabled_types = [t for t in ms.disabled_button_types if ms.disabled_button_types[t]]
            enabled_types = [t for t in ms.disabled_button_types if not ms.disabled_button_types[t]]

            if disabled_types and disabled:
                report += "The following button types are DISABLED:\n"

                if inline:
                    report += "    " + ", ".join(f"'{t}'" for t in disabled_types)
                else:
                    report += "\n".join(f"    '{t}'" for t in disabled_types)

                report += "\n\n"

            if enabled_types and enabled:
                report += "The following button types are ENABLED:\n"

                if inline:
                    report += "    " + ", ".join(f"'{t}'" for t in enabled_types)
                else:
                    report += "\n".join(f"    '{t}'" for t in enabled_types)

                report += "\n\n"

        if btn_id:

            if not disabled and not enabled:
                disabled = True

            disabled_btns = [(t, ms.disabled_button_ids[t]) for t in ms.disabled_button_ids if ms.disabled_button_ids[t]]
            enabled_btns = [id for t in valid_button_ids for id in valid_button_ids[t] if id not in ms.disabled_button_ids[t]]

            if disabled_btns and disabled:
                report += "The following button ids are DISABLED:\n\n"

                for t, ids in disabled_btns:
                    if inline:
                        report += f"    '{t}': " + ", ".join(f"'{id}'" for id in ids) + "\n"
                    else:
                        report += f"    '{t}':\n"
                        report += "\n".join(f"        '{id}'" for id in ids)
                        report += "\n"

                report += "\n"

            if enabled_btns and enabled:
                report += "The following button ids are ENABLED:\n\n"

                if inline:
                    report += "    " + ", ".join(f"'{id}'" for id in enabled_btns)
                else:
                    report += "\n".join(f"    '{id}'" for id in enabled_btns)

                report += "\n"

        print(report)

################################################################################
## Scene System ################################################################
##
## Allows Screens to be treated the same way as Scenes by putting them in the 
## Master (Scene) Layer 
##
## Usage format: 
##      show_scene "screen"     # Show screen as scene 
##      character "line 1"
##      "narration 1"
##      character "line 2"
##      "narration 2"
##      "narration 3"
##      show_app "app_screen"   # Shows app_screen on top of scene (below dialogue)
##      "narration 4"
##      "narration 5"
##      hide_app "app_screen"   # Hides app_screen on top of scene
##

## Scene System Variables 

## Valid Notification Screens 
define valid_notif_screens = { 
    "chat_app_notification"
}

## Panel Screens 
define all_panel_screens = set(app_to_exit.keys()) | {"computer_ui_mini", "wardrobe_panel", "medical_paper"} | set(valid_notif_screens)

## Tracks current displayed notif count per screen
default ms.notif_counts = {}

## Track non-scene screens 
default ms._open_panel_screens = set()

## Scene System Statements 
python early: 

    # Kwargs Parsing
    # A String 
    # Any Kwargs (all keys accepted)
    def parse_kwarg(lex):

        screen = lex.string()
        kwargs = {}
        
        while not lex.eol(): 
            key = lex.name()
            val = lex.string() 

            # Convert Intergers 
            try: 
                val = int(val)
            except (ValueError, TypeError):
                pass

            kwargs[key] = val

        return (screen, kwargs)
    
    ## show_scene "screen"
    def execute_show_scene(screen): 
        show_scene(screen)

    renpy.register_statement(
        name = "show_scene",
        parse = parse_std, 
        execute = execute_show_scene,
    )

    ## show_app "app_screen"
    def execute_show_app(app_screen):
        
        # Show app_screen on scene (master) layer
        show_app(app_screen) 

        # Disable corresponding exit button
        app_exit_button = app_to_exit[app_screen]
        disable_id(app_exit_button)
        

    renpy.register_statement(
        name = "show_app", 
        parse = parse_std,
        execute = execute_show_app,
    )

    ## hide_app "app_screen"
    def execute_hide_app(app_screen): 
        
        # Hide app_screen on scene (master) layer
        hide_app(app_screen)

        # Enable corresponding exit button
        app_exit_button = app_to_exit[app_screen]
        enable_id(app_exit_button)

    renpy.register_statement(
        name = "hide_app",
        parse = parse_std, 
        execute = execute_hide_app,
    )

    ## show_panel "panel_screen"
    def execute_show_panel(panel_screen): 
        
        # Show panel_screen on scene (master) layer
        show_app(panel_screen)

    renpy.register_statement(
        name = "show_panel", 
        parse = parse_std,
        execute = execute_show_panel,
    )

    ## hide_panel "panel_screen"
    def execute_hide_panel(panel_screen): 
        
        # Hide app_screen on scene (master) layer
        hide_app(panel_screen)

    renpy.register_statement(
        name = "hide_panel",
        parse = parse_std, 
        execute = execute_hide_panel,
    )

    ## show_notfi "notif_screen"
    ## show_notif "notif_screen" kwarg "value"
    def execute_show_notif(info):

        screen, kwargs = info

        # Show notif_screen on scene (master) layer 
        show_notif(screen, **kwargs)

    renpy.register_statement(
        name = "show_notif", 
        parse = parse_kwarg, 
        execute = execute_show_notif, 
    )

## Scene System Functions
## Call Screens on Master (Scene) Layer
init python: 

    ## Show a screen on scene (master) layer 
    ## Acts like a classic scene and clears master layer to replace 
    ## previous scenes and prevent endless stacking
    def show_scene(screen_name, **kwargs):
        snapshot = _snapshot_persistent()

        renpy.scene(layer="master") # Clear Layer
        renpy.show_screen(screen_name, _layer="master", **kwargs) 

        if not is_computer_ui(): 
            for tag, s in snapshot.items(): 
                renpy.show(
                    " ".join((tag,) + s["attributes"]), 
                    at_list=[_sprite_transform(s["pos"])]
                )

    ## Show a screen above the current scene on the scene (master) layer
    ## and below the dialogue (say screen, which is on a layer above scene)
    ## Intended for modal screens
    def show_app(screen_name, **kwargs): 
        renpy.show_screen(screen_name, _layer="master", **kwargs) 

        # Add to Active Panel Screen list 
        store.ms._open_panel_screens.add(screen_name)

        # Auto hide app's notification screen when showing an app
        if screen_name.endswith("_app"): 
            notif_screen = screen_name + "_notification"

            # Notification screen validation 
            if notif_screen in valid_notif_screens: 

                # Hide notification if shown 
                if renpy.get_screen(notif_screen, layer="master"): 
                    hide_app(notif_screen)

    ## Hide a screen on the scene (master) layer 
    ## Intended for screens shown through show_app
    ## As those shown with show_scene will get replaced by any new scene 
    ## shown automatically
    def hide_app(screen_name): 
        renpy.hide_screen(screen_name, layer="master")

        # Add from Active Panel Screen list 
        store.ms._open_panel_screens.discard(screen_name)

        # Reset notification screen's counts
        if screen_name.endswith("_notification"):

            # Notification screen validation
            if screen_name in valid_notif_screens: 
                store.ms.notif_counts[screen_name] = 0 

    # Show a screen above the current scene on the scene (master) layer 
    ## and below the dialogue (say screen, which is on a layer above scene)
    ## Intended for notification screens 
    ## Refer to valid_notif_screns for valid screen_names
    def show_notif(screen_name, **kwargs): 
        # Invalid input
        if screen_name not in valid_notif_screens: 
            print("Error: Invalid Notification Screen name")
            return 

        if "msg" in kwargs: 
            # Use directly to display number 
            count = kwargs["msg"]
        
        else: 
            # No count - Increment 
            count = store.ms.notif_counts.get(screen_name, 0) + 1

        store.ms.notif_counts[screen_name] = count
        kwargs["msg"] = count 
        
        # Hide notif_screen if already showing 
        if renpy.get_screen(screen_name, "master"): 
            hide_app(screen_name)

        show_app(screen_name, **kwargs)
    
    def open_app_exclusive(app_screen):
        for other in app_to_exit:
            if other != app_screen and app_open(other):
                hide_app(other)

        show_app(app_screen)
    
    def call_scene(screen_name, **kwargs): 

        snapshot = _snapshot_persistent()

        renpy.scene(layer="master") # Clear Layer
        
        result = renpy.call_screen(screen_name, _layer="master", **kwargs)

        for tag, s in snapshot.items(): 
            renpy.show(
                " ".join((tag,) + s["attributes"]), 
                at_list=[_sprite_transform(s["pos"])]
            )
        
        return result

    def call_panel(screen_name, **kwargs): 
        
        result = renpy.call_screen(screen_name, _layer="master", **kwargs)

        return result

## Scene System Labels 

## Bedroom Click Handler 
## Route clicks through Return(()) in button actions and perform the bedroom screen interactions through the label 
label bedroom_click_handler: 

    ## Loop Body 
    label .loop: 
        ## Call the rollback supported bedroom scene 
        $ interact, call_script, script = call_scene("bedroom_live", click_map=store.ms.live_click_map)

        ## Run any interacts 
        if interact: 
            $ renpy.run(interact)
        
        ## Play any scripts
        if script: 
            ## Pull script type before and after functions
            $ before = globals()[call_script + "_before"]
            $ after = globals()[call_script + "_after"]

            ## Re-show bedroom before normal interaction
            $ show_scene("bedroom", click_map=store.ms.live_click_map)

            ## Re-show computer_ui_mini if script type is ui_script 
            if call_script == "call_ui_script": 
                $ show_app("computer_ui_mini")

            ## Re-show wardrobe_panel if script is for closet 
            elif script == store.ms.live_click_map.get("closet"): 
                $ open_wardrobe(click_map=store.ms.live_click_map)

            ## Re-show medical_paper if script is night_medical_paper
            elif script == store.ms.live_click_map.get("night_medical_paper"): 
                $ show_app("medical_paper")

            ## Call script 
            $ before()
            call expression script from _call_expression
            $ after()

            ## Refresh the phase hint 
            $ refresh_phase_hint()

            # Re-show bedroom after normal interaction
            $ show_scene("bedroom", click_map=store.ms.live_click_map)

            ## Jump to closet_click_handler if script is for closet 
            if script == store.ms.live_click_map.get("closet"): 
                jump closet_click_handler

            ## Re-show medical_paper if script is night_medical_paper
            ## This keeps the screen up until it's manually closed by the player
            elif script == store.ms.live_click_map.get("night_medical_paper"): 
                $ show_app("medical_paper")

        ## Exit or Loop 
        if ms._in_prep_phase and ms.ready_to_leave: 
            return # Return to prep_phase label

        elif ms._in_wrap_phase and ms.ready_for_bed: 
            return # Return to wrap_phase label

        elif not ms._in_wrap_phase and not ms._in_prep_phase: 
            return # Return to whatever label you were on 
        
        else: 
            jump .loop # Loop 

## Closet Click Handler 
## Route clicks through Return(()) in button actions and perform the wardrobe screen interactions through the label 
label closet_click_handler: 

    ## Loop Body 
    label .loop: 
        ## Call the rollback supported wardrobe_panel panel 
        $ interact, call_script, script = call_panel("wardrobe_panel_live", click_map=store.ms.live_click_map)

        ## Run any interacts
        if interact: 
            $ renpy.run(interact)
        
        ## Play any scripts
        if script: 
            ## Pull script type before and after functions
            $ before = globals()[call_script + "_before"]
            $ after = globals()[call_script + "_after"]

            ## Re-show wardrobe_panel if script is NOT dressed
            if script != store.ms.live_click_map.get("dressed"):
                $ open_wardrobe(click_map=store.ms.live_click_map)

            ## Call script 
            $ before()
            call expression script from _call_expression_1
            $ after()

            # Jump back to bedroom_click_handler if script is dressed
            if script == store.ms.live_click_map.get("dressed"): 
                jump bedroom_click_handler

            # Re-show wardrobe_panel after normal interaction
            $ open_wardrobe(click_map=store.ms.live_click_map)

        ## Exit or Loop 
        if not ms._in_wrap_phase and not ms._in_prep_phase: 
            jump bedroom_click_handler # Jump back to bedroom_click_handler

        else: 
            jump .loop # Loop 

################################################################################
## Sprite System ###############################################################
## 
## Manage screen imbedded sprites that are only conditionally present or 
## that have visual variations 
## 
## Usage Format: 
##      
##      set_sprite "lounge_sit_chime_door" "animated" # Changes chime_door to animated version
##                                                      in Lounge - Seating Down
##      
##      "narration 1"
##      "narration 2"
##
##      show_sprite "lounge_sit_drink_m" # Shows Mephisto's Drink in Lounge - Seating Down
##
##      "narration 3"
##
##      m "dialogue 1"
##      m "dialogue 2"
##
##      hide_sprite "lounge_sit_drink_m" # Hides Mephisto's Drink
##

## Sprite System Variables 

## Show / Hide Sprite State 
default ms.sprite_status = { 
    "key_on_table": True,
    "wallet_on_table": True,
    "laptop_on_table": True,
    "bedroom_medical_paper": False, 
    "lounge_sit_drink_m": False, 
    "lounge_sit_drink_p": False,
    "lounge_sit_silhouette_by_door": False,
}

## Variant Sprite Variation Mapping 
define sprite_variants = {
    "bedroom_bookshelf_drawers": { 
        "default": bedroom_bookshelf_drawers_def, 
        "open": bedroom_bookshelf_drawers_a, 
    }, 

    "lounge_sit_chime_door": { 
        "default": lounge_sit_chime_door_static, 
        "animated": lounge_sit_chime_door_animated,
    },
}

## Current Variant Sprite 
default ms.bedroom_bookshelf_drawers = sprite_variants["bedroom_bookshelf_drawers"]["default"]
default ms.lounge_sit_chime_door = sprite_variants["lounge_sit_chime_door"]["default"]

## Persistent Character Sprites 
## key: image tag, value: {"attributes": tuple, "pos": str}
default ms.sprite_character = {}

## Position slot order for auto-assignment
define sprite_pos_order = ["left", "right", "middle"]

## Position to xalign mapping 
define sprite_pos_xpos = { 
    "left": 0, 
    "middle": 0.5, 
    "right": 1.0,
}

# Character Sprite Position Transform 
transform _sprite_transform(pos): 
    xalign sprite_pos_xpos[pos]
    yalign 1.0 

# Prop Sprite Position Transform 
transform _sprite_centered(): 
    xalign 0.5 
    yalign 0.5 

## Sprite System Statements 
python early: 

    # Set Sprite Parsing 
    # A String (sprite_name) 
    # A Second String (variant) - Optional
    def parse_set_sprite(lex): 
        sprite_name = lex.string()

        if lex.eol(): 
            return (sprite_name, None)

        variant = lex.string()
        lex.eol()
        return (sprite_name, variant)

    # Character Sprite Parsing
    # A String (tag)
    # Multiple Strings following (attrs) - Optional
    # Kwargs support for "persistent" and "pos"
    def parse_show_char(lex):
        tag = lex.string()
        attrs = []
        persistent = True
        pos = None

        while not lex.eol():

            if lex.keyword("persistent"):
                persistent = lex.name() == "True"

            elif lex.keyword("pos"):
                pos = lex.string()
                
            else: 
                attrs.append(lex.string())

        return (tag, attrs, persistent, pos)

    ## show_sprite "sprite_name"
    def execute_show_sprite(sprite_name): 
        show_sprite(sprite_name) 
    
    renpy.register_statement(
        name="show_sprite",
        parse=parse_std,
        execute=execute_show_sprite,
    )

    ## hide_sprite "sprite_name"
    def execute_hide_sprite(sprite_name): 
        hide_sprite(sprite_name)

    renpy.register_statement(
        name="hide_sprite", 
        parse=parse_std, 
        execute=execute_hide_sprite,
    )

    ## set_sprite "sprite_name" "variant"
    ## set_sprite "sprite_name" ""
    def execute_set_sprite(info): 
        sprite_name, variant = info
        set_sprite(sprite_name, variant)

    renpy.register_statement(
        name="set_sprite",
        parse=parse_set_sprite,
        execute=execute_set_sprite,
    )

    ## show_char "tag" "attr1" "attr2" persistent False position "left"
    def execute_show_char(info): 
        tag, attrs, persistent, pos = info 
        show_char(tag, *attrs, persistent=persistent, pos=pos)

    renpy.register_statement( 
        name="show_char", 
        parse=parse_show_char, 
        execute=execute_show_char
    )

    ## hide_char "tag"
    def execute_hide_char(tag): 
        hide_char(tag)

    renpy.register_statement( 
        name="hide_char", 
        parse=parse_std, 
        execute=execute_hide_char
    )

## Sprite System Functions 
init python: 

    ## Show a conditional (show/hide) sprite 
    def show_sprite(sprite_name): 
        if sprite_name not in ms.sprite_status: 
            print(f"show_sprite: '{sprite_name}' is not a valid show/hide sprite.")
            return 

        ms.sprite_status[sprite_name] = True

    ## Hide a conditional (show/hide) sprite 
    def hide_sprite(sprite_name): 
        if sprite_name not in ms.sprite_status: 
            print(f"hide_sprite: '{sprite_name}' is not a valid show/hide sprite.")
            return 

        ms.sprite_status[sprite_name] = False

    ## Set a variant sprite's image
    ## If variant is None or invalid takes it as "default"
    def set_sprite(sprite_name, variant=None): 
        if sprite_name not in sprite_variants: 
            print(f"set_sprite: '{sprite_name}' is not a valid show/hide sprite.")
            return 

        # Variations of sprite_name
        variations = sprite_variants[sprite_name]

        if variant is None or variant not in variations: 
            variant = "default"
        
        value = variations[variant]
        if callable(value) and not isinstance(value, str):  
            value = value()

        # Set sprite_name current variation sprite 
        setattr(store.ms, sprite_name, value)

    ## Show a character sprite (and register if persistent)
    def show_char(tag, *attrs, persistent=True, pos=None): 

        tag = _sprite_tag(tag)

        if pos is None: 
            if tag in ms.sprite_character: 
                pos = ms.sprite_character[tag]["pos"]

            else: 
                pos = _next_sprite_position()
        
        if not attrs: 
            attrs = ("default",)

        if persistent: 
            ms.sprite_character[tag] = {
                "attributes": tuple(attrs), 
                "pos": pos, 
            }

        else: 
            ms.sprite_character.pop(tag, None)

        renpy.show(
            " ".join((tag,) + attrs), 
            at_list=[_sprite_transform(pos)]
        )

    ## Hide a character sprite and unregister it 
    def hide_char(tag): 
        
        tag = _sprite_tag(tag)

        ms.sprite_character.pop(tag, None)

        if renpy.showing(tag): 
            renpy.hide(tag)

    # Scaffolding for prop toggling and auto centered positioning 
    def toggle_prop(sprite_name): 

        if renpy.showing(sprite_name): 
            renpy.hide(sprite_name)

        else: 

            renpy.show(
                sprite_name,
                at_list=[_sprite_centered]
            )

    ## Snapshot persistent sprites 
    def _snapshot_persistent(): 
        snapshot = {}
        
        for tag, state in ms.sprite_character.items(): 

            if renpy.showing(tag): 
                state["attributes"] = tuple(renpy.get_attributes(tag) or state["attributes"])

            snapshot[tag] = { 
                "attributes": state["attributes"], 
                "pos": state["pos"], 
            }

        return snapshot

    ## Next available position slot 
    def _next_sprite_position(): 
        occupied = {state["pos"] for state in ms.sprite_character.values()}

        for pos in sprite_pos_order: 
            if pos not in occupied: 
                return pos

        return sprite_pos_order[-1]

    ## Put _sprite suffix if missing 
    def _sprite_tag(tag): 
        if not tag.endswith("_sprite"): 
            tag = tag + "_sprite"

        return tag 

################################################################################
## Freeze System ###############################################################
##
## Freeze script progression to open different game modes
## 
## Usage format: 
##
##      "narration 1"
##      "narration 2"
##
##      freeze_until "flag_name" # Pauses script until flag_name condition = True
##
##      "narration 3" # Fact: flag_name condition = True --> Script continues
##
##      chat_start "The Abyss Stares Back"
##
##      freeze_until "[ms._chat_contact]" # Grabs ms._chat_contact of current chat block ("The Abyss Stares Back") 
##                                     # Freezes until contact button for it is clicked 
##

## Freeze System Variables 

## Freeze Conditions 
## Maps freeze flag name to corresponding condition
init python: 
    freeze_conditions = { }

    ## App Open Conditions
    ## "[app_screen]"
    for app_screen in valid_button_ids["app_button"]:
        freeze_conditions[f"{app_screen}"] = f'app_open("{app_screen}")'

    ## App Close Conditions 
    ## "[app_name]"
    for app_exit in valid_button_ids["app_exit"]: 

        # Get corresponding app 
        app_screen = exit_to_app[app_exit]
        
        freeze_conditions[f"{app_exit}"] = f'not app_open("{app_screen}")'

    ## Contact Open Conditions
    ## "[contact]"
    ## ms._chat_contact - for the chat block's assigned contact 
    for contact in valid_button_ids["contact_button"]: 
        freeze_conditions[f"{contact}"] = f'contact_open("{contact}")'

    ## Prep Phase Condition
    freeze_conditions["prep_done"] = f'prep_done_condition()'

    ## Lounge Arrival Condition 
    freeze_conditions["lounge_seated"] = f'lounge_seated_condition()'

    ## Lounge Event Conditions 
    freeze_conditions["open_ui"] = f'computer_ui_mini_open()'
    freeze_conditions["laptop_unfocus"] = f'not computer_ui_mini_open()'

    ## Wrap Phase Condition 
    freeze_conditions["wrap_done"] = f'wrap_done_condition()'
    
    freeze_hint = {}

    ## App Open Freeze Hints
    ## "[app_screen]"
    ## Hint Format: "Click on the [app_name] Icon to open [app_name] App."
    for app_screen, app_name in app_to_exit.items(): 
        freeze_hint[f"{app_screen}"] = f"Click on the {app_name} Icon or Notification to open {app_name} App."

    ## App Close Freeze Hints 
    ## "[app_name]"
    for app_name in valid_button_ids["app_exit"]: 
        freeze_hint[f"{app_name}"] = f"Click on the {app_name} Exit button to close {app_name} App."

    ## Contact Open Freeze Hints 
    ## "[contact]"
    ## Hint Format: "Click [contact]'s Contact to open [contact]'s Chat Box."
    for contact in valid_button_ids["contact_button"]: 
        freeze_hint[f"{contact}"] = f"Click {contact}'s Contact to open {contact}'s Chat Box."

    ## Generic Scene Interact Hint
    def generic_interact_hint(scene): 

        hint = "Click to interact with elements in the " + scene + "."
        hint += "\n Elements with hover text are interactable."

        return hint

    bedroom_interact_hint = generic_interact_hint("bedroom")
    lounge_interact_hint = generic_interact_hint("lounge")

    ## Prep Phase Freeze Hints
    def prep_done_hint(): # Dynamic Hints 

        if store.ms.closet_clicked and store.ms.laptop_clicked: 
            return "Click the key to move the story forward."

        if not store.ms.key_attempted: 
            return bedroom_interact_hint
        
        if not store.ms.closet_clicked: 
            return "Click on the wardrobe to change before going out."

        if not store.ms.laptop_clicked: 
            return "Click on the laptop to carry it with you."

    freeze_hint["prep_done"] = prep_done_hint

    ## Lounge Arrival Hints
    freeze_hint["lounge_seated"] = "Click on table or chairs to sit down."

    ## Lounge Event Hints 
    freeze_hint["open_ui"] = "Click on the laptop to open the Computer UI."

    freeze_hint["laptop_unfocus"] = "Click on the time to look up from the Computer UI."

    ## Wrap Phase Freeze Hints 
    def wrap_done_hint(): # Dynamic Hints 

        if store.ms.table_clicked and store.ms.monitor_clicked: 
            return "Click the bed to end the day."

        if not store.ms.sleep_attempted: 
            return bedroom_interact_hint

        if not store.ms.table_clicked: 
            return "Click on the table to put your things away."

        if not store.ms.monitor_clicked: 
            return "Click on the monitor to check your computer."

        return 

    freeze_hint["wrap_done"] = wrap_done_hint

    ## Freeze Stash Hints
    ## Combined hint text for all currently stashed conditions, one per line
    def _freeze_stash_hint(flag_names): 

        lines = []

        for flag_name in flag_names: 
            hint_source = freeze_hint.get(flag_name)
            hint = hint_source() if callable(hint_source) else hint_source

            if hint: 
                lines.append(hint)

        return "\n".join(lines)

## Freeze Hint Flag
default ms._current_hint = None

## Freeze Stash Variables 
default ms._freeze_stash = []        # Remaining (unmet) conditions saved for next freeze_stash "" call
default ms._freeze_stash_met = None  # Flag name of whichever condition fired last

## Freeze System Statements 
python early: 
    
    ## freeze_until "flag_name"
    def execute_freeze_until(flag_name):
        flag_name = renpy.substitute(flag_name) # Makes "flag_until [variable]" possible

        freeze_until(flag_name)

    renpy.register_statement(
        name = "freeze_until",
        parse = parse_std,
        execute = execute_freeze_until,
    )

    ## freeze_stash ""
    ## freeze_stash "cond1" "cond2" ...
    def execute_freeze_stash(flags):  
        flags = [renpy.substitute(c) for c in flags if c]

        freeze_stash(flags)
    
    renpy.register_statement(
        name = "freeze_stash", 
        parse = parse_clicks, 
        execute = execute_freeze_stash,
    )


## Freeze System Functions 
## Rollback restored through state snapshotting for freezes 
init python: 

    ## Freeze / Paused script until flag_name condition is met
    def freeze_until(flag_name): 

        # Set up with foreign flags (to resolve any disabling or enabling needed)
        if not _freeze_setup(flag_name): 
            return

        rv = renpy.roll_forward_info()

        if rv is not None: 
            met_flag, snapshot = rv
            snapshot.restore()
            ui.interact(roll_forward=rv)
        else: 
            _freeze_wait(flag_name)
            met_flag = flag_name
            snapshot = StateSnapshot()

        renpy.checkpoint((met_flag, snapshot))

        # End with any foreign flags that need to be restored or disabled
        _freeze_teardown(flag_name)

    # Freeze / Paused script until one of the flag conditions is met
    def freeze_stash(flags):  

        # No args - rerun stash
        if not flags: 

            if not store.ms._freeze_stash: 
                print("freeze_stash: stash is empty. Nothing to freeze on.")
                return

            freeze_stash_until(store.ms._freeze_stash)

        # Single arg - warn, point to freeze_until
        elif len(flags) == 1: 
            print(f"freeze_stash: only one condition given ('{flags[0]}'). Use freeze_until instead.")

        # Multiple args - overwrite stash and freeze
        else: 
            store.ms._freeze_stash = list(flags)
            freeze_stash_until(store.ms._freeze_stash)

    ## Freeze until ANY of flag_names is met (OR)
    ## Tracks which fired, stashes the rest for a later no-arg freeze_stash call
    def freeze_stash_until(flag_names): 

        if ms._freeze_stash_met in valid_button_ids["contact_button"]: 
            store.ms._freeze_waiting_contacts.discard(ms._freeze_stash_met)

        for flag_name in flag_names: 
            if flag_name not in store.freeze_conditions: 
                print(f"freeze_stash: '{flag_name}' is not a valid freeze flag.")
                return

        _window_hide()

        # App Open conditions - disable their exit button while frozen
        for flag_name in flag_names: 
            if flag_name.endswith("_app"): 
                app_exit_button = app_to_exit[flag_name]
                disable_id(app_exit_button)

            # Contact Open conditions - enable Contact Button & disable Chat Exit
            if flag_name in valid_button_ids["contact_button"]: 
                enable_id(flag_name)
                # Add to waiting contacts 
                store.ms._freeze_waiting_contacts.add(flag_name)

        # Set Current Hint 
        store.ms._current_hint = _freeze_stash_hint(flag_names)

        # Skip user input if rolling back
        rv = renpy.roll_forward_info()

        # Rolling forward through an already-resolved freeze
        if rv is not None: 
            met, snapshot = rv

            snapshot.restore()
            ui.interact(roll_forward=rv)
        else: 
            met = None
            while met is None: 
                for flag_name in flag_names: 
                    if flag_check(flag_name): 

                        met = flag_name
                        break

                if met is None: 
                    store.ms._current_hint = _freeze_stash_hint(flag_names)
                    renpy.pause(0.05)
            
            snapshot = StateSnapshot()

        # Record resolved freeze
        renpy.checkpoint((met, snapshot))

        store.ms._current_hint = None
        store.ms._freeze_stash_met = met
        store.ms._freeze_stash = [f for f in flag_names if f != met]

    ## Multiple Freezes until ALL of flag_names are met (AND)
    ## Tracks which fired, stashes the rest for a later no-arg freeze_stash call
    def freeze_on(flag_names): 
        """AND version of freeze_stash - wait for each flag in order, 
        cached as a single unit so this never spans more than one checkpoint."""

        for flag_name in flag_names: 
            if flag_name not in store.freeze_conditions: 
                print(f"freeze_on: '{flag_name}' is not a valid freeze flag.")
                return

        # Single arg - warn, point to freeze_until
        if len(flag_names) == 1: 
            print(f"freeze_stash: only one condition given ('{flag_names[0]}'). Use freeze_until instead.")

        rv = renpy.roll_forward_info()

        if rv is not None: 
            met_flags, snapshot = rv

            for flag_name in flag_names: 
                _freeze_setup(flag_name)
                _freeze_teardown(flag_name)

            snapshot.restore()
            ui.interact(roll_forward=rv)
        else: 
            met_flags = []
            for flag_name in flag_names: 
                _freeze_setup(flag_name)
                _freeze_wait(flag_name)
                _freeze_teardown(flag_name)
                met_flags.append(flag_name)

            snapshot = StateSnapshot()

        renpy.checkpoint((met_flags, snapshot))

    ## Setup for freeze
    def _freeze_setup(flag_name): 
        """Per-flag setup - runs every time (live wait or forward replay)."""

        if flag_name not in store.freeze_conditions: 
            print(f"freeze: '{flag_name}' is not a valid freeze flag.")
            return False

        _window_hide()

        if flag_name.endswith("_app"): 
            app_exit_button = app_to_exit[flag_name]
            disable_id(app_exit_button)
        elif flag_name in app_to_exit.values(): 
            enable_id(flag_name)
            # Early enable UI Exit (prevent rollback trap)
            if renpy.get_screen("computer_ui_mini", layer="master"): # Assumes Chat Exit is last action before exiting computer_ui_mini
                enable_type("ui_exit") 
            if flag_name == "Chat": 
                store.ms._freeze_waiting_contacts.discard(store.ms.active_contact)

        if flag_name in valid_button_ids["contact_button"]: 
            enable_id(flag_name)
            store.ms._freeze_waiting_contacts.add(flag_name)

        if flag_name == "laptop_unfocus": 
            enable_type("ui_exit")

        return True

    ## Freeze loop
    def _freeze_wait(flag_name): 
        """The actual blocking wait for one flag - only ever run on the live path."""

        hint_source = freeze_hint.get(flag_name)
        store.ms._current_hint = hint_source() if callable(hint_source) else hint_source

        while not flag_check(flag_name):
            if callable(hint_source): 
                store.ms._current_hint = hint_source()
            renpy.pause(0.05)

        store.ms._current_hint = None

    ## Freeze afterword
    def _freeze_teardown(flag_name): 

        if flag_name == "laptop_unfocus": 
            disable_type("ui_exit")

    ## Check flag condition 
    def flag_check(flag_name): 
        return eval(store.freeze_conditions[flag_name])

    ## Returns a boolean based on whether an app is open inside of the master layer
    def app_open(app_screen): 
        return renpy.get_screen(app_screen, layer="master") is not None

    ## Returns a boolean based on whether a contact is the current ms.active_contact or not 
    def contact_open(contact_name): 
        return ms.active_contact == contact_name

    # Returns a boolean based on whether Computer UI is open inside master layer 
    def computer_ui_mini_open(): 
        return renpy.get_screen("computer_ui_mini", layer="master") is not None 

    ## Prep Done Condition Check 
    def prep_done_condition(): 
        return store.ms.ready_to_leave

    # Lounge Seated Condition Check 
    def lounge_seated_condition(): 
        return store.ms.seated_in_lounge

    # Check if all App Screens are closed
    def apps_closed(): 

        for app_screen in valid_button_ids["app_button"]:

            if app_open(app_screen): 
                return False
        
        return True

    # Check whether its any variation of Computer UI 
    def is_computer_ui(): 
        
        if renpy.get_screen("computer_ui") or renpy.get_screen("computer_ui_menu") or renpy.get_screen("computer_ui", "master") or renpy.get_screen("computer_ui_mini", "master"): 
            return True 

        return False 

    # Wrap Done Condition Check 
    def wrap_done_condition(): 
        return store.ms.ready_for_bed

    ## Set up Prep Phase Hint 
    def prep_hint_set(): 

        hint_source = freeze_hint.get("prep_done")
        store.ms._current_hint = hint_source() if callable(hint_source) else hint_source

    ## Set up Wrap Phase Hint 
    def wrap_hint_set(): 

        hint_source = freeze_hint.get("wrap_done")
        store.ms._current_hint = hint_source() if callable(hint_source) else hint_source

    ## Refresh Phase Hint
    def refresh_phase_hint(): 
        if ms._in_wrap_phase:
            wrap_hint_set()
        elif ms._in_prep_phase:
            prep_hint_set()
        else:
            store.ms._current_hint = None

################################################################################
## Game Mode System ############################################################
##
## Change from normal script progression to a different game mode 
## Generally makes usage of the freeze system to pause script progression 
## until a game mode is completed
## 
## Usage format: 
##
##      "narration 1"
##      "narration 2"
##      "narration 3" 
##      "narration 4"
##
##      prep_phase "click_script_1" ... "click_script_n" # Begins prep phase
##                                                       # Feed click scripts (labels)
##                                                       # Only ends at prep_done_condition 
##                                                       # = True
##
##      "narration 5" # Only plays after prep phase is completed (prep_done condition = True)
##      "narration 6"
##
##      show_scene "lounge_look" # Lounge interactability off
##
##      "narration 1b"
##      "narration 2b"
##
##
##      lounge_arrival ""   # Begins lounge arrival transition 
##                          # Feed click scripts (labels) - optional 
##                          # Only ends at lounge_seated_condition
##                          # = True 
##                          # Switches to lounge_sit scene 
##      
##      "narration 1c"
##      "narration 2c"
##      "narration 3c"
##      
##      char "dialogue 1"
##      char "dialogue 2"
##      
##      lounge_event ""     # Triggers lounge event based on current script conditions
##                          # Feed click scripts (labels) - optional
##                          # Only ends at the triggered event's last freeze condition 
##

## Game Mode System Variables 

## Script Label Prefix
default ms.script_label_prefix = "demo_"  # Official Game Release : "day" + str(day) + "_"

## Current Click Map 
default ms.live_click_map = ""

## Prep Phase Flags 
default ms._in_prep_phase = False # Flags being in Prep Phase 
default ms.ready_to_leave = False # Gate to leave Prep Phase Mode   
default ms.key_attempted = False  # Affects Prep Phase Hint
default ms.closet_clicked = False # Prevents Freeze from ending until player clicks on closet sprite in bedroom scene 
default ms.laptop_clicked = False # Prevents Freeze from ending until player clicks on laptop sprite in bedroom scene
## Closet Click Flags 
default ms.top_selected = False    # Track if a Top has already been selected
default ms.bottom_selected = False # Track if a Bottom has already been selected
## Clothing Selection Name to Flag Mapping 
define clothing_sprites = {
    "top": {
        "dress_shirt": "ms.semiformal_top",
        "thin_turtle_neck": "ms.contour_top",
    },

    "bottom": {
        "lightweight_cargo_pants": "ms.many_pockets",
        "dress_jeans": "ms.heavy_pants",
    }
}

## Lounge Arrival Flags 
default ms.seated_in_lounge = False # Gate to leave Lounge Arrival Mode 

## Wrap Phase Flags 
default ms._in_wrap_phase = False       # Flags being in Wrap Phase 
default ms.ready_for_bed = False        # Gate to leave Wrap Phase Mode
default ms.sleep_attempted = False      # Affects Wrap Phase Hint
default ms.table_clicked = False        # Required before Bed - Table Click completed
default ms.monitor_clicked = False      # Required before Bed - Monitor Click completed
default ms.table_click_stage = "key"    # Track table interact stage : "key" -> "wallet" -> "laptop" -> "done"

## Game Mode System Statements
python early: 
    
    ## prep_phase "click_script_1" "click_script_2" "click_script_3" ... "click_script_n"
    def execute_prep_phase(info): 
        renpy.call("prep_phase", info)

    renpy.register_statement(
        name="prep_phase", 
        parse=parse_clicks,
        execute=execute_prep_phase
    )

    ## lounge_arrival "" 
    ## lounge_arrival "click_script_1" "click_script_2" "click_script_3" ... "click_script_n"
    def execute_lounge_arrival(info): 
        lounge_arrival(info)

    renpy.register_statement(
        name="lounge_arrival", 
        parse=parse_clicks, 
        execute=execute_lounge_arrival
    )

    ## lounge_event "" 
    ## lounge_event "click_script_1" "click_script_2" "click_script_3" ... "click_script_n"
    def execute_lounge_event(info): 
        lounge_event(info)

    renpy.register_statement(
        name="lounge_event", 
        parse=parse_clicks,
        execute=execute_lounge_event
    )

    ## wrap_phase "click_script_1" "click_script_2" "click_script_3" ... "click_script_n"
    def execute_wrap_phase(info): 
        renpy.call("wrap_phase", info)

    renpy.register_statement(
        name="wrap_phase", 
        parse=parse_clicks,
        execute=execute_wrap_phase
    )


## Game Mode System Functions
init python:

    ## Prep Phase initiation and freeze until prep_done condition is met
    def prep_phase_clicks(clicks):

        click_map = {}

        # Map click labels to their corresponding click types
        for label in clicks: 
            if label.endswith("bed_click"): 
                click_map["bed"] = label
            elif label.endswith("closet_click"):
                click_map["closet"] = label
            elif label.endswith("wallet_click"):
                click_map["wallet"] = label
            elif label.endswith("laptop_click"):
                click_map["laptop"] = label
            elif label.endswith("key_click"):
                click_map["key"] = label
            elif label.endswith("post_closet"): 
                click_map["dressed"] = label
            elif label.endswith("dress_shirt_selected"): 
                click_map["dress_shirt"] = label
            elif label.endswith("turtle_neck_selected"): 
                click_map["turtle_neck"] = label
            elif label.endswith("cargo_pants_selected"): 
                click_map["cargo_pants"] = label
            elif label.endswith("dress_jeans_selected"): 
                click_map["dress_jeans"] = label

        return click_map 

    def prep_phase_setup(clicks): 

        # Map click scripts
        click_map = prep_phase_clicks(clicks)
        store.ms.live_click_map = click_map 

        store.ms._in_prep_phase = True 
        enable_type("prep_busy")

        # Show mapped scene
        show_scene("bedroom", click_map=click_map)

        _window_hide() 

        # Set up hint 
        prep_hint_set()

    def prep_phase_cleanup(): 

        store.ms._current_hint = None 

        disable_type("prep_busy")

        store.ms._in_prep_phase = False 

    ## Lounge Arrival Mode initiation and freeze until lounge_seated condition is met
    def lounge_arrival(clicks): 

        click_map = {}

        enable_type("lounge_busy")

        show_scene("lounge_look", click_map=click_map)

        freeze_until("lounge_seated")

        disable_type("lounge_busy")

        show_scene("lounge_sit")
    
    ## Lounge Event Mode initiation and freeze until event condition is met
    def lounge_event(clicks): 

        click_map = {}

        enable_type ("lounge_busy")

        # Show Lounge - Seating Down Scene again with click_map
        show_scene("lounge_sit", click_map=click_map)

        # Chat Event
        if ms._in_chat_block: 

            # Freeze until Computer UI is open
            # Freeze until Chat is open
            # Freeze until Chat Box is open
            freeze_on(["open_ui", "chat_app", ms._chat_contact])

        disable_type("lounge_busy")

    ## Wrap Phase initiation and freeze until wrap_done condition is met
    def wrap_phase_clicks(clicks): 

        prefix = ms.script_label_prefix

        n = "night_"
        c = "_click"

        # Table Click Label
        t = n + "table"
        tc = t + c

        # Monitor Click Label
        m = n + "monitor"
        mc = m + c

        # Bed Click Label
        b = n + "bed"
        bc = b + c

        # Medical Paper Click Label
        mp = n + "medical_paper"
        mpc = mp + c

        click_map = {}

        # Auto-detected fixed labels (consistent across every wrap phase)
        if renpy.has_label(prefix + tc): # Table Click
            click_map[t] = prefix + tc

        if renpy.has_label(prefix + mc): # Monitor Click
            click_map[m] = prefix + mc

        if renpy.has_label(prefix + bc): # Bed Click
            click_map[b] = prefix + bc

        # Fed labels (override auto-detected ones, and cover non-fixed clicks)
        for label in clicks: 
            if label.endswith(tc): # Table Click
                click_map[t]  = label
            elif label.endswith(mc): # Monitor Click
                click_map[m] = label
            elif label.endswith(bc): # Bed Click
                click_map[b] = label
            elif label.endswith(mpc): # Medical Paper Click
                click_map[mp] = label

        return click_map

    def wrap_phase_setup(clicks): 

        # Map click scripts
        click_map = wrap_phase_clicks(clicks)
        store.ms.live_click_map = click_map 

        store.ms._in_wrap_phase = True  
        enable_all_type("wrap_busy")
        disable_id("Night Monitor")

        # Show mapped scene
        show_scene("bedroom", click_map=click_map)

        _window_hide() 

        # Set up hint 
        wrap_hint_set()

    def wrap_phase_cleanup(): 

        store.ms._current_hint = None 

        disable_type("wrap_busy")

        store.ms._in_wrap_phase = False 
        
    ## Open Wardrobe Panel
    ## Toggle on Bedroom Prep button disabler
    def open_wardrobe(click_map=None):

        disable_type("prep_busy")

        show_app("wardrobe_panel", click_map=click_map)

    ## Close Wardrobe Panel 
    ## Toggle off Bedroom Prep button disabler
    def close_wardrobe(): 
        hide_app("wardrobe_panel")
        enable_type("prep_busy")

    ## Call Script in new context 
    ## Toggle child context flags 
    ## Set current new context label 
    def call_new_context_script(label): 
        
        store.ms._in_child_context = True 
        store.ms._current_child_label = label 

        renpy.call_in_new_context(label)

        store.ms._in_child_context = False
        store.ms._current_child_label = None 

    ## Call Script in new context
    ## Toggle Bedroom Prep button disabler 
    def call_prep_script_before():
        
        disable_type("prep_busy")
        
    def call_prep_script_after():
        
        enable_type("prep_busy")

    ## Call Script in new context
    ## Toggle Wardrobe button disabler
    def call_closet_script_before():

        disable_type("closet_busy")

    def call_closet_script_after():

        enable_type("closet_busy")

    ## Call Script in new context 
    ## Toggle Bedroom Wrap button disabler
    def call_wrap_script_before(): 

        disable_type("wrap_busy")

    def call_wrap_script_after(): 

        enable_type("wrap_busy")

    ## Call Script in new context 
    ## Toggle Bedroom Prep OR Wrap button disabler
    ## Hide Computer UI Mini in parent context
    def call_ui_script_before():
        
        if ms._in_wrap_phase:
            call_wrap_script_before()
        else: 
            call_prep_script_before()

    def call_ui_script_after():
        
        if ms._in_wrap_phase:
            call_wrap_script_after()
        else: 
            call_prep_script_after()

        if renpy.get_screen("computer_ui_mini", layer="master"):
            hide_app("computer_ui_mini")

    
    ## Clothing Sprite Flag & Category Fetch Functions
    def get_clothing_info(sprite_name):

        """Return (category, flag) for a sprite, or (None, None) if not found."""

        for category, sprites in clothing_sprites.items():
            
            if sprite_name in sprites:
                return category, sprites[sprite_name]

        return None, None

    ## Clothing Sprite Flags of sprites in same category as sprite_name
    def get_same_category_flags(sprite_name):
    
        category, flag = get_clothing_info(sprite_name)

        if category is None:
            return []
        
        return [f for f in clothing_sprites[category].values() if f != flag]

label prep_phase(clicks):

    # Set up
    $ prep_phase_setup(clicks)

    # Prep Phase Loop on Click Handler
    call bedroom_click_handler from _call_bedroom_click_handler

    # Clean up
    $ prep_phase_cleanup()

    return

label wrap_phase(clicks): 

    # Set up 
    $ wrap_phase_setup(clicks)

    # Wrap Phase Loop on Click handler 
    call bedroom_click_handler from _call_bedroom_click_handler_1 

    # Clean
    $ wrap_phase_cleanup()

    return 