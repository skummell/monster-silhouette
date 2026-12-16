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

# The script of the game goes in this file.

# Imports
init python: 
    import datetime

# Internal States 

# Hidden Flags 
default ms.true_name = False # Affects Player Character POV narration, Dialogue options and more
default ms.early_day = False # Affects time you arrive in Victor's lounge
default ms.suck_up = False # Unlocks and locks dialogue options in chat with Theo
default ms.theo_chat_volume = False # Affects how often Theo sends you messages without being prompted
default ms.wallet_on_person = False # Affects some scenes and narration in the lounge
default ms.semiformal_top = False # Extra Character Dialogue
default ms.contour_top = False # Extra Character Dialogue
default ms.many_pockets = False # Extra scenes
default ms.heavy_pants = False # Button Selection only (For now)

# Stats
default ms.rapport = None # Affects Mephisto's attitude towards you 
default ms.suspicion = None # Affects Player's attitude towards Mephisto 
default ms.deadline = 7 # Progresses to next game day 

# Visible Flags 
default ms.player_name = ""
default ms.abyss_date = datetime.date(2025, 9, 26) # (Fri) Sep 26
default ms.abyss_time = "3:00 AM"
default ms.abyss_day = 1
define clock = { # Default Scheduled Times of Day
    # Default
    "wake_up": "11:00 AM",
    "work": "11:15 AM",
    "break": "5:00 PM",
    "lounge_arrival": "5:20 PM",
    "mephisto_arrival": "5:30 PM",
    "mephisto_leaves": "8:30 PM",
    "lounge_closes": "9:00 PM",

    # Early Day
    "early": { 
        "wake_up": "10:00 AM",
        "work": "10:15 AM",
        "break": "4:00 PM",
        "lounge_arrival": "4:20 PM"
    },

    # Special Occasion
    "special": { 
        "lounge_closes": "8:00 PM",
    }
}

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define m = Character("Mephisto", color=mephisto_color, image="mephisto_sprite")
define t = Character("Theo", color=theo_color)
define v = Character("Victor", color=victor_color, image="victor_sprite")
define c = Character("[ms.player_name]", color=player_color)

define chat_t = nvl_char("And")
define chat_c = nvl_char("The Abyss Stares Back")
define chat_l = nvl_char("Golden Manager")

define fourth_wall = Character("", screen="fourth_wall", what_style="fourth_wall_text")

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    # Loading Screen 

    # Warning Screen 

    # Black Screen 
    scene black

    # Disable All Buttons 
    disable_all
    # Enable All App Exit Buttons
    enable_all_type "app_exit"

    pause

    # Day 1 (Demo) Start

    call demo_intro # script/demo/demo_intro.rpy

    pause 
    
    "W.I.P" #DELETE LATER

    # This ends the game.

    return
