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

## This file contains options that can be changed to customize your game.
##
## Lines beginning with two '#' marks are comments, and you shouldn't uncomment
## them. Lines beginning with a single '#' mark are commented-out code, and you
## may want to uncomment them when appropriate.


## Basics ######################################################################

## A human-readable name of the game. This is used to set the default window
## title, and shows up in the interface and error reports.
##
## The _() surrounding the string marks it as eligible for translation.

define config.name = _("Monster Silhouette")

## Determines if the title given above is shown on the main menu screen. Set
## this to False to hide the title.

define gui.show_name = True


## The version of the game.

define config.version = "0.1.0-beta"

define gui.version_title = "Demo Closed Beta"

## Developer / Testing 

# define config.log = "debuglog.txt"

# For beta testing build distributions
define config.developer = True # Comment out for official release 

## Text that is placed on the game's about screen. Place the text between the
## triple-quotes, and leave a blank line between paragraphs.

define gui.about = _p(""" 
You are a successful mystery horror writer whose newest book sequel deadline is approaching.
You've already written everything up to the last chapter and the only thing missing is the epilogue.
Unfortunately you didn't originally have the book planned when you wrote the prequel and now you're stuck on the culprit's identity. 
Perhaps a source inspiration will come along to help you out. 

{size=22}{b}Writing • UI Design • Art • Coding{/b}{/size} by Mel (SkumMell)

{size=22}{b}Official Channels{/b}{/size}

{a=https://github.com/skummell/monster-silhouette}Project Source Code{/a}

{a=https://skummell.github.io/monster-silhouette}Project Source Code Documentation{/a}

{b}Thanks for playing!{/b}

""") # Changed


## ESC Key Configuration #######################################################
##
## Overwrite Escape Key to prevent going to old broken Save Menu. 

define config.game_menu_action = ShowHome("computer_ui_menu")

## Web Input 

define config.web_input = False

## Save Delete Key Configuration ###############################################
##
## Delete a Save Slot select by hovering. 

init python: 
    config.keymap['save_delete'] = ['K_d']

## A short name for the game used for executables and directories in the built
## distribution. This must be ASCII-only, and must not contain spaces, colons,
## or semicolons.

define build.name = "MonsterSilhouette"


## Sounds and music ############################################################

## These three variables control, among other things, which mixers are shown
## to the player by default. Setting one of these to False will hide the
## appropriate mixer.

define config.has_sound = True
define config.has_music = True
define config.has_voice = False # Changed


## To allow the user to play a test sound on the sound or voice channel,
## uncomment a line below and use it to set a sample sound to play.

# define config.sample_sound = "sample-sound.ogg"
# define config.sample_voice = "sample-voice.ogg"


## Uncomment the following line to set an audio file that will be played while
## the player is at the main menu. This file will continue playing into the
## game, until it is stopped or another file is played.

# define config.main_menu_music = "main-menu-theme.ogg"

## Rollback config #############################################################
##
## (Added for this project. Which needs config outside of the default)
## These variables control, rollback length and other settings

define config.rollback_length = 1024 
## default : 128 (Don't go below)
## Safe values above default (research) : 256-1024

define config.hard_rollback_limit = 1000
## default : 100 
## Averaging at 1000 - Decent rollback ability 
## (Confirmed to rollback the entire length of day 1)
## (Tweak to (most likely) less or more for public release later to optimize)

## Save file sizes 
##  Normal : ~50 KB - ~300 KB 
##  Check bloating : ~500 KB-1 MB

## Persistent file sizes
##  Fresh : ~2 KB
##  Average : ~500 KB
##  Check bloating : 1-2 MB

##  UploadSync Limit : 10 MB (Saves + Persistent)

## Transitions #################################################################
##
## These variables set transitions that are used when certain events occur.
## Each variable should be set to a transition, or None to indicate that no
## transition should be used.

## Entering or exiting the game menu.

define config.enter_transition = dissolve
define config.exit_transition = dissolve


## Between screens of the game menu.

define config.intra_transition = dissolve


## A transition that is used after a game has been loaded.

define config.after_load_transition = None


## Used when entering the main menu after the game has ended.

define config.end_game_transition = None


## A variable to set the transition used when the game starts does not exist.
## Instead, use a with statement after showing the initial scene.


## Window management ###########################################################
##
## This controls when the dialogue window is displayed. If "show", it is always
## displayed. If "hide", it is only displayed when dialogue is present. If
## "auto", the window is hidden before scene statements and shown again once
## dialogue is displayed.
##
## After the game has started, this can be changed with the "window show",
## "window hide", and "window auto" statements.

define config.window = "auto"


## Transitions used to show and hide the dialogue window

define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)


## Preference defaults #########################################################

## Controls the default text speed. The default, 0, is infinite, while any other
## number is the number of characters per second to type out.

default preferences.text_cps = 0


## The default auto-forward delay. Larger numbers lead to longer waits, with 0
## to 30 being the valid range.

default preferences.afm_time = 30


## Save directory ##############################################################
##
## Controls the platform-specific place Ren'Py will place the save files for
## this game. The save files will be placed in:
##
## Windows: %APPDATA\RenPy\<config.save_directory>
##
## Macintosh: $HOME/Library/RenPy/<config.save_directory>
##
## Linux: $HOME/.renpy/<config.save_directory>
##
## This generally should not be changed, and if it is, should always be a
## literal string, not an expression.

define config.save_directory = "MonsterSilhouette-1787791605"


## Icon ########################################################################
##
## The icon displayed on the taskbar or dock.

define config.window_icon = "gui/window_icon.png"


## Build configuration #########################################################
##
## This section controls how Ren'Py turns your project into distribution files.

init python:

    ## The following functions take file patterns. File patterns are case-
    ## insensitive, and matched against the path relative to the base directory,
    ## with and without a leading /. If multiple patterns match, the first is
    ## used.
    ##
    ## In a pattern:
    ##
    ## / is the directory separator.
    ##
    ## * matches all characters, except the directory separator.
    ##
    ## ** matches all characters, including the directory separator.
    ##
    ## For example, "*.txt" matches txt files in the base directory, "game/
    ## **.ogg" matches ogg files in the game directory or any of its
    ## subdirectories, and "**.psd" matches psd files anywhere in the project.

    ## Classify files as None to exclude them from the built distributions.

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    build.classify('shelved.rpy', None)
    build.classify('**.sh', None) 
    build.classify('**.toml', None)
    build.classify('site/**', None)
    build.classify('docs/**', None)
    build.classify('doc-includes/**', None)

    ## To archive files, classify them as 'archive'.

    # build.classify('game/**.png', 'archive')
    # build.classify('game/**.jpg', 'archive')

    ## Files matching documentation patterns are duplicated in a mac app build,
    ## so they appear in both the app and the zip file.

    # build.documentation('*.html')
    # build.documentation('*.txt')
    build.documentation('README.md')
    build.documentation('LOG.md')
    build.documentation('LICENSE')


## A Google Play license key is required to perform in-app purchases. It can be
## found in the Google Play developer console, under "Monetize" > "Monetization
## Setup" > "Licensing".

# define build.google_play_key = "..."


## The username and project name associated with an itch.io project, separated
## by a slash.

define build.itch_project = "skummell/monster-silhouette"

## Sync Disabled for Demo 
define config.has_sync = False