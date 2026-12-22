## Monster Silhouette © 2026 SkumMell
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

## This file contains Screen definitions for this project 
## Including heavily modified versions of Ren'Py provided screens 

################################################################################
## Initialization
################################################################################

init offset = -1

define total_endings = 0 # Number Of Endings Currently Available
default persistent.player_endings = 0 # Track How Many Endings Have Been Reached By The Player 

default ms.active_contact = None # Track which Chat Contact is Open / Active

default ms._tooltip_style_override = None # Override default tooltip style 

default ms._hint_expanded = True # Flag Freze Hint text showing 

# Tooltip Content Dictionary for Long Tooltips
define tooltip_content = { 
    # Wardrobe Clothing Tooltips
    "dress_shirt": "{b}Dress Shirt{/b}\n\nA slightly fancy, semi-formal dress shirt you got from Victor a few years ago. You don't know how pricy it was but it was probably pricier than 90% of your closet. Victor never gifted things at a normal price range.",
    "thin_turtle_neck": "{b}Thin Turtle Neck{/b}\n\nA turtle neck of good quality fabric. You're quite fond of it. Traps heat when the sun is strong but is otherwise fine by itself, even in warmer weather.",
    "lightweight_cargo_pants": "{b}Lightweight Cargo Pants{/b}\n\nYour favorite cargo pants. It's got lots of pockets. You could probably fit a surprise or two in them.",
    "dress_jeans": "{b}Dress Jeans{/b}\n\nSlightly formal jeans you've had since college. Somehow it still looks new. A good pair with a more semi-formal top.",

    # Chat Profile Preview Tooltips
    "chat_t": "World Explorer!\nThe great Theo is here!",
    "chat_v": "Owner of Kiri Rêve Tea Lounge.\nLocation: Lucius Ave & Blackwood Rd, Ombra Town.",
    "chat_l": "Head Pub. Manager @ King Yellow.\nEditor of Best-Selling Horror Writer: The Abyss Stares Back.",
    "chat_c": "Mystery Horror Writer.\nAuthor of Into The Depths, To Die To Sleep, and many more.",
    "chat_m": "Horror Connoisseur and #1 Faithful Fan of The Abyss Stares Back's book sagas."
}

## This code ensures that the quick_menu (status_bar & freeze_hint_display & tooltip_hover) screen(s) are 
## displayed in-game, whenever the player has not explicitly hidden the interface.
init python:
    config.overlay_screens.append("quick_menu")
    config.overlay_screens.append("status_bar")
    config.overlay_screens.append("freeze_hint_display")
    config.overlay_screens.append("tooltip_hover")

## Overlay Scren Flags 
default quick_menu = True
default status_bar = False

################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/computer_ui/scrollbars/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/computer_ui/scrollbars/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/computer_ui/scrollbars/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile) 
    thumb Frame("gui/computer_ui/scrollbars/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/computer_ui/sliders/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/computer_ui/sliders/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/computer_ui/sliders/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/computer_ui/sliders/vertical_[prefix_]thumb.png"

style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)

# Set Clipping to True
style clipped: 
    clipping True

# Perfectly centered 
style centered: 
    xalign 0.5 
    yalign 0.5 

# Set Frame with no background, padding nor margin
style zeroed_frame: 
    background None
    padding(0, 0)
    margin(0, 0)

# Set to bold 
style bolded: 
    bold True 

style full_screen: 
    xysize(config.screen_width, config.screen_height)

################################################################################
## In-game screens
################################################################################


## Say screen ##################################################################
##
## The say screen is used to display dialogue to the player. It takes two
## parameters, who and what, which are the name of the speaking character and
## the text to be displayed, respectively. (The who parameter can be None if no
## name is given.)
##
## This screen must create a text displayable with id "what", as Ren'Py uses
## this to manage text display. It can also create displayables with id "who"
## and id "window" to apply style properties.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):

    key "K_F5" action QuickSave()
    key "K_F6" action QuickLoad()

    window:
        id "window"

        if who is not None:
            window:
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what"

    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## Make the namebox available for styling through the Character object.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image(dialogue_box, alpha=0.7, xalign=0.5)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Image(name_box, alpha=0.7, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## Fourth Wall screen ##########################################################
##
## Custom Say Screen for Fourth Wall

screen fourth_wall(who, what): 
    
    frame: 
        style "fourth_wall"
        
        text what id "what"

style fourth_wall: 
    background Frame(input_box, input_box_borders)

    xalign 0.5
    yalign 0.5 
    padding input_box_pad

style fourth_wall_text is default
style fourth_wall_text: 
    xpos 0 
    ypos 0
    color gui.fourth_wall_text

## Input screen ################################################################
##
## This screen is used to display renpy.input. The prompt parameter is used to
## pass a text prompt in.
##
## This screen must create an input displayable with id "input" to accept the
## various input parameters.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    
    style_prefix "input"

    fixed:

        ## Title / Prompt
        frame:

            style "input_title"

            text prompt

        ## Input
        frame:

            style "input_content"

            vbox: 

                spacing 6

                input id "input"

                add Solid("#C8C8C8") xsize input_underline_width ysize 2

    ## window:

    ##    vbox:
    ##        xanchor gui.dialogue_text_xalign
    ##        xpos gui.dialogue_xpos
    ##        xsize gui.dialogue_width
    ##        ypos gui.dialogue_ypos

    ##        text prompt style "input_prompt"
    ##        input id "input"

style input_text is default 

style input_text: 
    xsize input_width
    xalign 0.5 

style input_prompt is input_text
style input_prompt:
    properties gui.text_properties("input_prompt")

style input is input_text
style input:
    color player_color
    adjust_spacing False

style input_container: 
    xsize input_width
    xalign 0.5

style input_title is input_container
style input_title: 
    background Frame(input_title, input_title_borders)
    
    ypos input_title_ypos
    padding input_title_pad

style input_content is input_container
style input_content: 
    background Frame(input_box, input_title_borders)

    ypos input_ypos
    padding input_box_pad

## Choice screen ###############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

## Variable to track the current menu style
default menu_style = "default"

screen choice(items):

    if menu_style == "chat":
        $ prefix = "chat_choice"

    else: 
        $ prefix = "choice"

    frame: 
        style prefix + "_frame"

        vbox:

            style prefix + "_vbox"

            for i in items:
                textbutton i.caption action i.action style prefix + "_button"


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_frame: 
    background None 

    xalign 0.5
    yalign 0.5

style chat_choice_frame is choice_frame: 
    background Image(chat_choices_backdrop, alpha=0.9)
    xysize(chat_choice_frame_width, chat_choice_frame_height)
    ypos 480
    xpos 750

style choice_vbox:
    yalign 0.5
    xalign 0.5 
    spacing gui.choice_spacing

style chat_choice_vbox is choice_vbox: 
    spacing choice_button_spacing
    padding (10, 10)

## Standard Choice Button Style
style choice_button:
    properties gui.button_properties("choice_button")
    xalign 0.5
    yalign 0.5

    xysize (gui.choice_button_width, 100)
    background Frame(dialogue_choice, alpha=0.9)
    hover_background Frame(dialogue_choice_hover, alpha=0.9)

## Chat Choice Button Style
style chat_choice_button:
    xysize (480, 30)
    background Frame(chat_dialogue_choice, alpha=0.9)
    hover_background Frame(chat_dialogue_choice_hover, alpha=0.9)

style choice_button_text is default:

    properties gui.text_properties("choice_button")
    size 18
    text_align 0.5
    yalign 0.5

style chat_choice_button_text is choice_button_text: 
    size 15
    yalign 0.5

## Quick Menu screen ###########################################################
##
## The quick menu is displayed in-game to provide easy access to the out-of-game
## menus.

screen quick_menu():

    ## Ensure this appears on top of other screens.
    zorder 100

    if quick_menu:

        fixed: 
            style_prefix "quick"
            style "quick_menu_right"
            yalign 0.85

            use qm_button(
                idle=ui_icon, hover=ui_icon_hover, 
                action=ShowHome("computer_ui_menu"), tooltip="Menu"
            )

        ## Back, Skip, Auto
        hbox:
            style_prefix "quick"
            style "quick_menu"
            
            use qm_button(
                idle=back_qm_icon, hover=back_qm_icon_hover, 
                insensitive=back_qm_icon_insensitive,
                action=Rollback(), tooltip="Back"
            )
            
            use qm_button(
                idle=skip_qm_icon, hover=skip_qm_icon_hover, 
                insensitive=skip_qm_icon_insensitive, selected=skip_qm_icon_selected,
                action=Skip(), tooltip="Skip", alternate=Skip(fast=True, confirm=True)
            )
                
            use qm_button(
                idle=auto_qm_icon, hover=auto_qm_icon_hover, 
                selected=auto_qm_icon_selected,
                action=Preference("auto-forward", "toggle"), tooltip="Auto"
            )
            
        ## History, Save & Load, Preferences
        hbox:
            style_prefix "quick"
            style "quick_menu_right"
            
            use qm_button(
                idle=history_qm_icon, hover=history_qm_icon_hover, 
                action=ShowMenu('history'), tooltip="History"
            )

            use qm_button(
                idle=save_load_qm_icon, hover=save_load_qm_icon_hover, 
                action=ShowMenu('save_load'), tooltip="Save & Load"
            )
                
            use qm_button(
                idle=preferences_qm_icon, hover=preferences_qm_icon_hover, 
                action=ShowMenu('preferences'), tooltip="Preferences"
            )

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xalign 0.0
    yalign qm_yalign
    spacing qm_button_spacing
    xoffset qm_button_offset

style quick_menu_right is quick_menu: 
    xalign 1.0 
    xoffset -(qm_button_offset)

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.text_properties("quick_button")

## Quick Menu Button Template ##################################################
##
## A template for quick menu buttons 

screen qm_button(idle, hover, action, tooltip=None, insensitive=None, selected=None, alternate=None): 

    imagebutton: 

        idle Image(idle, alpha=0.7)

        hover Image(hover, alpha=0.7)

        if insensitive:
            insensitive insensitive

        if selected: 
            selected_idle selected
        
        if alternate: 
            action action alternate alternate
        else: 
            action action

        if tooltip: 
            tooltip tooltip

################################################################################
## Main and Game Menu Screens
################################################################################

## Status Bar screen ###########################################################
##
## This screen is only included in-game and provides you with the
## In-game Date and Time

screen status_bar(): 

    zorder 100

    # Default Icon Dimensions for Status Bar Icons & Logos
    $ icon_width = 40 
    $ icon_height = 25

    # Computer UI Status Bar Logo Dimensions 
    $ ui_logo_width = icon_width
    $ ui_logo_height = 24

    # Computer UI Status Bar Icon Dimensions  
    # Battery Icon Dimensions
    $ battery_icon_width = icon_width
    $ battery_icon_height = 20
    # Wifi Icon Dimensions
    $ wifi_icon_width = icon_width 
    $ wifi_icon_height = icon_height 
    # Spotlight Icon Dimensions
    $ spotlight_icon_width = 20 
    $ spotlight_icon_height = icon_height 

    if status_bar or renpy.get_screen("computer_ui_menu"):

        # Content
        frame: 
            at fill_width(status_bar_height)
            style "status_bar_frame"

            add status_bar_backdrop: 
                at fill_width(status_bar_height)
            
            if is_computer_ui(): 
                
                # Logo 
                add ui_logo_icon: 
                    xysize(ui_logo_width, ui_logo_height)
                    yalign 0.5
                    xpos ui_logo_left_pad

            # Icons & Details
            hbox: 
                style "status_bar_hbox"

                # Computer UI Icons
                if is_computer_ui(): 

                    # Battery
                    add battery_icon: 
                        xysize(battery_icon_width, battery_icon_height)
                        yalign 0.5 

                    # WiFi 
                    add wifi_icon:
                        xysize(wifi_icon_width, wifi_icon_height)
                        yalign 0.5 

                    # Spotlight
                    add spotlight_icon:
                        xysize(spotlight_icon_width, spotlight_icon_height)
                        yalign 0.5 

                else: # Placeholder space for layout consistency 

                    null width battery_icon_width height battery_icon_height
                    null width wifi_icon_width height wifi_icon_height
                    null width spotlight_icon_width height spotlight_icon_height

                # Date Text 
                fixed: 
                    style "date_text_container"

                    text _(ms.abyss_date.strftime("%a %b %d")): 
                        style "date_text"

                # Time Text Container 
                fixed: 
                    style "time_text_container"

                    textbutton (ms.abyss_time): 

                        style "time_text"
                        text_hover_color gui.hover_color
                        text_size 20

                        if renpy.get_screen("computer_ui_menu"):

                            action Return()
                            tooltip "Return"

                        elif renpy.get_screen("computer_ui_mini", "master") and apps_closed(): 

                            action Function(hide_app, "computer_ui_mini")
                            tooltip "Look up"

                            if button_disabled("ui_exit"):
                                sensitive False

# Status Bar Styles

# Status Bar Content Frame 
style status_bar_frame is clipped
style status_bar_frame: 
    background None
    padding(0, 0)
    margin(0, 0)

# Status Bar Icons & Details Container
style status_bar_hbox is clipped
style status_bar_hbox: 

    # Same pad to the right as the logo has to the left
    xanchor 1.0
    xpos int(config.screen_width - ui_logo_left_pad)
    # Length of one third of Status Bar
    xsize int(config.screen_width / 3)
    # Center Vertically
    yalign 0.5 
    # Spacing between Hbox Elements
    spacing status_bar_details_gap 

# Status Bar Text Containers
style status_bar_text_container: 

    # Text Container Height 
    ysize 25
    # Center Vertically 
    yalign 0.5 

# Status Bar Date Text Container 
style date_text_container is status_bar_text_container
style date_text_container: 

    # Date Text Container Width
    xsize 120

# Status Bar Time Text Container
style time_text_container is status_bar_text_container
style time_text_container: 

    # Time Text Container Width 
    xsize 100

# Status Bar Text
style status_bar_text: 

    # Align to the Left
    xalign 1.0
    # Text Size 
    size 20

# Status Bar Date Text 
style date_text is status_bar_text 

# Status Bar Time Text
style time_text is status_bar_text

# Fill Screen Transform
transform fill_screen: 
    xysize(config.screen_width, config.screen_height)
    fit "fill"

# Fill Width Transform
transform fill_width(height=38): 
    xysize(config.screen_width, height)
    fit "fill"

## Tooltip Hover screen ###############################################################
##
## This screen is used to display tooltips when hovering over buttons and other elements 
## that have tooltips defined.

screen tooltip_hover():

    zorder 200

    # Tooltip
    $ tooltip = GetTooltip()

    # Tooltip Style
    if ms._tooltip_style_override: 
        $ style_prefix = ms._tooltip_style_override

    else: 
        $ style_prefix = "tooltip"
    
    if tooltip: 

        nearrect:
            focus "tooltip"
            prefer_top True

            frame:
                style style_prefix + "_frame"
                    
                text tooltip style style_prefix + "_text"

# Tooltip Hover Styles 

# Default Styles 

# Tooltip Frame (Default Style)
style tooltip_frame: 
    background gui.idle_color
    # Horizontal Padding 
    xpadding 12 
    # Vertical Padding
    ypadding 4
    # Center Horizontally 
    xalign 0.5
    # Height 
    ysize 45
    # Vertical Margin
    ymargin 10

# Tooltip Text (Default Style)
style tooltip_text: 
    size 14 
    color gui.text_color
    bold True
    # Center Horizontally
    xalign 0.5
    textalign 0.5

# Profile Preview Tooltip (Contact Button Hover)
style profile_preview_frame:
    background "#00bfffc0"
    xpadding 8
    ypadding 6
    xsize 200

style profile_preview_text:
    size 10
    color gui.interface_text_color
    xalign 0.0
    textalign 0.0
    layout "tex"

# Bedroom Interactable Tooltip
style bedroom_tooltip_frame is tooltip_frame:
    background gui.muted_color

style bedroom_tooltip_text is tooltip_text

# Wardrobe Selection Tooltip
style wardrobe_select_frame:
    background "#5E5E5E"
    xpadding 12
    ypadding 4
    xalign 0.5
    ymargin 10
    xsize 300

style wardrobe_select_text is tooltip_text:
    xalign 0.0
    yalign 1.0
    textalign 0.0
    bold False
    layout "tex"

# Draft Tooltip 
style draft_tooltip_icon_frame is tooltip_frame:
    background gui.muted_color

style draft_tooltip_icon_text is tooltip_text

# Hint Tooltip 
style hint_tooltip_frame is tooltip_frame: 
    background gui.accent_color

style hint_tooltip_text is tooltip_text: 
    color gui.interface_text_color
    bold False

## Navigation screen ###########################################################
##
## This screen is included in the main and game menus, and provides navigation
## to other menus, and to start the game.

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        ypos gui.navigation_ypos

        spacing gui.navigation_spacing

        add logo

        # Buttons

        vbox: 

            xalign 0.5 
            xoffset -gui.navigation_xpos

            spacing 10

            hbox: 

                spacing 10

                textbutton _("Start"):

                    text_xalign 0.5
                    
                    action [Start(), Hide("computer_ui")]

                imagebutton: 

                    idle save_load_main_menu 

                    action ShowMenu("save_load")

                    tooltip "Load"

                imagebutton: 

                    idle endings_main_menu 

                    action ShowMenu("ending_gallery")

                    tooltip "Ending Gallery"

            hbox: 

                spacing 10

                xsize 300

                if renpy.variant("pc"):

                    ## The quit button is banned on iOS and unnecessary on Android and
                    ## Web.
                    textbutton _("Quit"): 

                        text_xalign 0.5
                        xsize 225

                        action Quit(confirm=True)

                imagebutton: 

                    idle preferences_main_menu 

                    action ShowMenu("preferences")

                    tooltip "Preferences"

    use tooltip_hover

style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    # size_group "navigation"
    properties gui.button_properties("navigation_button")

    ysize 60

    background Frame(text_button_main_menu)

    padding (30, 10, 30, 10)

style navigation_button_text:
    properties gui.text_properties("navigation_button")
    size 30

## Navigation Dock screen ######################################################
## Similar to the Navigation Screen, this screen provides navigation
## to other menus.

screen navigation_dock(): 

    zorder 2

    fixed: 
    
        # Dock Icons (6 icons)
        grid 6 1: 
            style "navigation_dock"

            # History - Icon Button 
            use dock_button("history", "History", history_dock_icon)

            # Save & Load - Icon Button
            use dock_button("save_load", "Save & Load", save_load_dock_icon)

            # Preferences - Icon Button 
            use dock_button("preferences", "Preferences", preferences_dock_icon)

            # Ending Gallery - Icon Button 
            use dock_button("ending_gallery", "Endings", endings_dock_icon)

            # About - Icon Button 
            use dock_button("about", "About", about_dock_icon)

            # Help - Icon Button 
            if renpy.variant("pc") or renpy.variant("web") and not renpy.variant("mobile"): 
                ## Help isn't necessary or relevant to mobile devices. 
                use dock_button("help", "Help", help_dock_icon)
    
    if _in_replay: 
        
        textbutton _("End Replay") action EndReplay(confirm=True)

    # Main Menu Return - Power Off Icon Button
    if not main_menu: 
        imagebutton: 

            style "power_off_button"

            idle power_off_icon

            action MainMenu()

            if not renpy.get_screen("computer_ui_menu"):
                sensitive False

            tooltip "Start Screen"

# Navigation Dock Styles 

# Docks at the bottom of the screen 
style bottom_dock: 
    # Push to the bottom of screen
    yalign 1.0
    # Raise up a little
    yoffset -(dock_bottom_pad)

# Navigation Dock
style navigation_dock is bottom_dock

style navigation_dock: 
    # Center Horizontally 
    xalign 0.5 
    # Navigation Dock Icons Spacing 
    spacing dock_icons_spacing 

# Power Off Button
style power_off_button is bottom_dock 

style power_off_button: 
    # Push to the right corner of the screen
    xalign 0.95

## Dock Button Template ########################################################
##
## Template for Dock Buttons (History, Save & Load, Preferences, Endings, About, Help)

screen dock_button(page_name, tooltip, dock_icon=dock_icon_default):

    imagebutton:

        idle dock_icon

        action ShowMenu(page_name)

        if not renpy.get_screen("computer_ui_menu"):
            sensitive False

        tooltip tooltip

## App Grid screen #############################################################
##
## This screen displays in-game apps inside the Computer UI 

screen app_grid():

    $ in_scene = False

    if not renpy.get_screen("computer_ui_menu") and (renpy.get_screen("computer_ui", layer="master") or renpy.get_screen("computer_ui_mini", layer="master")): 
        $ in_scene = True

    fixed: 
        # Grid Icons (6 columns x 3 rows)  
        grid 6 3: 
            style "app_grid"

            # Row 1 

            # Profile App
            use app_button("profile_app", "Profile", in_scene, profile_grid_icon)
                
            # Chat App 
            use app_button("chat_app", "Chat", in_scene, chat_grid_icon)

            # Draft App 
            use app_button("draft_app", "Draft", in_scene, draft_grid_icon)

            add grid_slot
            add grid_slot
            add grid_slot

            # Row 2
            add grid_slot
            add grid_slot
            add grid_slot
            add grid_slot
            add grid_slot
            add grid_slot

            # Row 3
            add grid_slot
            add grid_slot
            add grid_slot
            add grid_slot
            add grid_slot
            add grid_slot

# App Grid Styles

# App Grid 
style app_grid: 
    # Horizontal centering 
    xalign 0.5 
    # Top Padding
    ypos app_grid_top_pad
    # Grid Spacing
    spacing app_grid_spacing

## App Open Button Template ####################################################
##
## Template for app buttons 
## Shows app screens through appropriate method
## (profile_app, chat_app, draft_app)

screen app_button(app_name, tooltip, in_scene=False, app_icon=grid_slot): 

    imagebutton: 

        id app_name

        idle app_icon

        # Disable Button if disablers are on and screen is not Computer UI Menu
        if button_disabled(app_name):
            
            sensitive False

        else: 
            
            action If(in_scene, Function(show_app, app_name), Show(app_name))

        tooltip tooltip

## App Screen Template #########################################################
##
## Template for app screens
## (Profile App, Chat App, Draft App)
## For Design consistency

screen app_screen(window_width, window_height, content_width, content_height, screen_title, tool_screen=None): 

    if renpy.get_screen("app", "master") and not renpy.get_screen("computer_ui_menu"):

        key "game_menu" action config.game_menu_action

    else: 

        key "game_menu" action Hide()

    # Exit button unavailble warning. 
    # If on computer_ui_menu and Profile App exit button is disabled
    if renpy.get_screen("computer_ui_menu") and button_disabled(screen_title): 
        use exit_disabled_warning(screen_title)

    window id "app": 

        style "app_window"
        xysize (window_width, window_height)

        fixed: 
            style "app_window_content"
            xysize (window_width, window_height)

            add app_screen_backdrop:
                xysize (window_width, window_height)

            # Title Bar 
            use app_header(window_width, screen_title)

            # Main Content Area
            frame: 
                style "app_main_content"
                at app_main_content(content_width, content_height)
                
                add app_content_area: 
                    xysize(content_width, content_height)

                transclude

            if tool_screen != None: 
                use expression tool_screen
    
    if renpy.get_screen("computer_ui_menu"): 
        use tooltip_hover

# App Screen Styles

# App Screen Window
style app_window is clipped: 
    background None
    padding(0, 0)
    margin(0, 0)
    xalign 0.5
    yalign 0.5

# App Screen Window Content 
style app_window_content is clipped

# App Main Content Frame Transform & Style 
transform app_main_content(content_width, content_height): 
    xysize(content_width, content_height)
    xalign 0.5
    ypos app_header_height + app_header_content_gap

style app_main_content is clipped:
    background None
    padding(0, 0)
    margin(0, 0)

## App Header screen ###########################################################
##
## Displays App Header with App Name and the closing button inside of 
## App Screens

screen app_header(window_width, screen_title): 

    frame: 

        style "app_header_frame"

        xysize(window_width, app_header_height)

        add app_header_backdrop: 
            xysize(config.screen_width, app_header_height)

        fixed: 
        
            style "app_header_content"

            xysize(window_width, app_header_height)

            # Exit Button - Hides Screen 
            use app_exit(screen_title)

            # Title Text 
            text screen_title: 

                style "app_header_title"

# App Header Styles

# App Header Frame
style app_header_frame is zeroed_frame 
style app_header_frame is clipped: 
    background None
    padding(0, 0)
    margin(0, 0)

# App Header Content Container
style app_header_content is clipped

style app_header_content: 
    yalign 0.5 

# App Header Title
style app_header_title is bolded

style app_header_title: 
    # Center Title 
    xalign 0.5 
    yalign 0.5 

## App Exit Button #############################################################
##
## App Exit Button Screen for reusable purposes 
## Hides app screens or does nothing if disabled
## (Profile, Chat, Draft)

screen app_exit(id_name): 

    $ in_scene = False

    if not renpy.get_screen("computer_ui_menu") and (renpy.get_screen("computer_ui", layer="master") or renpy.get_screen("computer_ui_mini", layer="master")): 
        $ in_scene = True

    $ app_name = exit_to_app[id_name]

    imagebutton: 

        style "app_exit_button"
        
        id id_name

        idle app_exit_idle

        hover app_exit_hover

        insensitive app_exit_insensitive

        # Disable Button if disablers are on and screen is not Computer UI Menu
        if button_disabled(id_name):

            sensitive False 

        else: 
        
            action If(in_scene, Function(hide_app, app_name), Hide(app_name))

        tooltip "Exit"

# App Exit Styles

# App Exit Button
style app_exit_button: 
    xysize(app_exit_width, app_exit_height)
    xpos 10 # Left padding

## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## This ensures that any other menu screen is replaced.
    tag menu
    zorder 2

    # Trigger Main Menu Animation Reset
    on "show" action Function(reset_animation, main_menu_bg_anim_path)

    add gui.main_menu_background

    ## This empty frame darkens the main menu.
    frame:
        style "main_menu_frame"

    ## The use statement includes another screen inside this one. The actual
    ## contents of the main menu are in the navigation screen.
    use navigation

    if gui.show_name:

        vbox:
            style "main_menu_vbox"

            text "[config.name!t]":
                style "main_menu_title"

            text "[config.version]":
                style "main_menu_version"

style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 280
    yfill True

    # background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 1.0
    xoffset -20
    xmaximum 800
    yalign 1.0
    yoffset -20

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")

## Game Menu screen ############################################################
##
## This lays out the basic common structure of a game menu screen. It's called
## with the screen title, and displays the background, title, and navigation.
##
## The scroll parameter can be None, or one of "viewport" or "vpgrid".
## This screen is intended to be used with one or more children, which are
## transcluded (placed) inside it.

## Computer UI Menu screen #####################################################
##
## A version of Computer UI that can be called on at any time in point as
## the primary game menu

screen computer_ui_menu(): 

    tag menu

    modal True

    key "game_menu" action [Return(), Return()]
    
    use computer_ui
    use tooltip_hover

## Computer UI Mini screen #####################################################
##
##

screen computer_ui_mini(): 

    use computer_ui

## Computer UI screen (Custom Game Screen) #####################################
##
## A screen that serves as a menu center from which the player can access
## meta screens and special gameplay screens

screen computer_ui(): 

    tag game

    fixed: 

        at fill_screen

        style "clipped"

        # Background
        add "gui/placeholders/gray_background.svg": 
            at fill_screen

        use app_grid  

        if not renpy.get_screen("quick_menu"): # Only when Quick Menu is not Available
            use navigation_dock 
        
        if not renpy.get_screen("status_bar"): # Explictly use status_bar when overlay of it is hidden
            use status_bar

## Scrollable Content screen ###################################################
##
## A screen that provides scroll support depending on the scroll type

screen scrollable_content(scroll=None, yinitial=0.0, spacing=0, scrollbars="vertical", left_pad=0, top_pad=0, right_pad=0, bottom_pad=0, yadjustment=None, vp_width=0, vp_height=0): 

    # Content with scroll support
    if scroll == "viewport":
        viewport id "vp_static":
            if vp_width: 
                xsize vp_width
            else: 
                xfill True

            if vp_height: 
                ysize vp_height
            else: 
                yfill True
            yinitial yinitial
            yadjustment yadjustment
            scrollbars scrollbars
            vscrollbar_unscrollable "hide"
            mousewheel True
            draggable True
            pagekeys True

            frame: 
                background None 

                padding (left_pad, top_pad, right_pad, bottom_pad)

                
                vbox:

                    spacing spacing
                    xfill True

                    transclude

    elif scroll == "vpgrid":
        vpgrid:
            if vp_width: 
                xsize vp_width
            else: 
                xfill True
            if vp_height: 
                ysize vp_height
            else: 
                yfill True
            side_xfill True
            cols 1
            yinitial yinitial 
            scrollbars scrollbars
            vscrollbar_unscrollable "hide"
            mousewheel True
            draggable True
            pagekeys True
            side_yfill True
            spacing spacing
            transclude

    else:
        transclude


## Meta Screen Template ########################################################
## 
## Template for all meta screens 
## (About, Save & Load, History, Preferences, Help, Ending Gallery)
## For Design consistency

screen meta_screen(title, scroll=None, yinitial=0.0, spacing=0, **kwargs): 

    tag menu 

    key "game_menu" action Return()

    # Meta Screen Dimensions 
    $ content_width = 1240
    $ content_height = 640

    fixed: 

        style "clipped"

        at fill_screen

        # Background 
        add meta_screen_backdrop

        # Header Bar
        fixed: 

            at fill_width(meta_header_height)

            style "clipped"

            add meta_header_backdrop: 
                at fill_width(meta_header_height)
                
            # Header Title 
            text title: 
                style "meta_header_title"

            # Close Button - Returns to previous screen
            imagebutton: 

                idle meta_exit_idle 
                hover meta_exit_hover

                at meta_close_button
                style "meta_close_button"

                action Return()

        # Main Content Area 
        fixed: 
            
            style "meta_main_content"

            xysize (content_width, content_height)
            
            add meta_content_area: 
                xysize (content_width, content_height)

            frame:

                style "meta_main_content_frame"

                use scrollable_content(scroll, yinitial, spacing, **kwargs): 
                    transclude

# Meta Screen Styles

# Meta Screen Header Title 
style meta_header_title is bolded 

style meta_header_title: 
    # Left Padding 
    xpos 20 
    # Top Padding
    yalign 0.5
    # Text Size
    size 30 

# Meta Screen Exit Button
style meta_close_button: 
    # Left Padding 
    xpos int(config.screen_width - meta_exit_button_width - 12)
    # Center vertically 
    yalign 0.5 

transform meta_close_button: 
    xysize (meta_exit_button_width, meta_exit_button_height)

# Meta Screen Main Content Container 
style meta_main_content is clipped

style meta_main_content: 
    # Center Horizontally
    xalign 0.5 
    # Enforce Lower Padding
    yanchor 1.0 
    ypos (config.screen_height - meta_content_bottom_pad)
    
# Meta Screen Main Content Container Frame 
style meta_main_content_frame is zeroed_frame 

style meta_main_content_frame: 
    padding (20, 20, 20, 20)

## About screen ################################################################
##
## This screen gives credit and copyright information about the game and Ren'Py.
##
## There's nothing special about this screen, and hence it also serves as an
## example of how to make a custom screen.

screen about():

    tag menu
    zorder 2

    ## This use statement includes the game_menu screen inside this one. The
    ## vbox child is then included inside the viewport inside the game_menu
    ## screen.
    use meta_screen(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            # text _("Version [config.version!t]\n")
            text _("by {b}SkumMell{/b}\n")
            

            ## gui.about is usually set in options.rpy.
            if gui.about:
                text "[gui.about!t]\n" style "about_text"

            add Solid("#000000") xysize (config.screen_width, 2)

            text "\nYou are currently playing {b}[config.name!t] — [gui.version_title!t]{/b} {size=16}({i}[config.version!t]{/i}){/size}.\n"

            text _("\nMade with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n[renpy.license!t]")


style about_label is gui_label

style about_label_text is gui_label_text: 
    bold True 
style about_text is gui_text

style about_text: 
    size 20
    line_spacing -5


## Load and Save screen #######################################################
##
## This screen is responsible for letting the player save and load the game
##
## The default Load and Save screen in ren'py are separate screens. 
## https://www.renpy.org/doc/html/screen_special.html#save 
## https://www.renpy.org/doc/html/screen_special.html#load

# Custom Unified Save & Load Menu
screen save_load(): 
    
    tag menu 
    zorder 2

    if main_menu: 
        # In main menu - only load
        use file_slots("load")

        # Game Menu Key
    else: 
        # In-game - save & load 
        use file_slots()

## Save File Slots
screen file_slots(context=None):

    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))

    use meta_screen("Save & Load"):

        fixed:

            style "file_slots_fixed"

            ## This ensures the input will get the enter event before any of the
            ## buttons do.
            order_reverse True

            ## The page name, which can be edited by clicking on a button.
            button:
                style "page_label"

                key_events True
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## Grid of file slots.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                style "slot_grid"

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        # Context dependent actions

                        # Main Menu - Load immediately
                        if context == "load": 
                            action FileLoad(slot, confirm=True)

                        # In-game behavior
                        else: 
                            
                            # Slot Empty - Save immediately 
                            if not FileLoadable(slot):
                                action FileAction(slot)

                            # Slot Occupied - Ask Whether to Save or Load
                            else: 
                                action ShowMenu("save_load_choice", slot)

                        vbox:

                            add FileScreenshot(slot) xalign 0.5

                            text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot")):
                                style "slot_time_text"

                            text FileSaveName(slot):
                                style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## Buttons to access other pages.
            vbox:
                style_prefix "page"

                style "page_vbox"

                hbox:
                    style "page_hbox"

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}A") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}Q") action FilePage("quick")

                    ## range(1, 10) gives the numbers from 1 to 9.
                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()

                if config.has_sync:
                    if CurrentScreenName() == "save_load" and not main_menu:
                        textbutton _("Upload Sync"):
                            action UploadSync()
                            xalign 0.5
                    else:
                        textbutton _("Download Sync"):
                            action DownloadSync()
                            xalign 0.5


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 50
    ypadding 4
    xalign 0.5

style page_label_text:
    size 28
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    size 26
    properties gui.text_properties("page_button")

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.text_properties("slot_button")

style file_slots_fixed: 
    # Center things 
    xfill True
    yfill True

style slot_grid: 
    xalign 0.5
    yalign 0.5
    spacing gui.slot_spacing

style page_vbox:
    xalign 0.5
    yalign 1.0
    yoffset -5

style page_hbox: 
    xalign 0.5
    spacing gui.page_spacing

## Save or Load Choice Screen - Unified Save & Load Screen Handler
screen save_load_choice(slot): 

    modal True
    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame: 
        vbox: 
            style "confirm_save_load_vbox"

            hbox: 
                style "confirm_save_load_hbox"

                textbutton _("Save") action [Hide("save_load_choice"), FileAction(slot)]
                textbutton _("Load") action [Hide("save_load_choice"), FileLoad(slot)]

    key "game_menu" action Hide("save_load_choice")

style confirm_save_load: 
    xalign 0.5 

style confirm_save_load_vbox is confirm_save_load 

style confirm_save_load_vbox: 
    yalign 0.5
    spacing 30 

style confirm_save_load_hbox is confirm_save_load 

style confirm_save_load_hbox: 
    spacing 100

## Preferences screen ##########################################################
##
## The preferences screen allows the player to configure the game to better suit
## themselves.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu
    zorder 2

    use meta_screen(_("Preferences"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("Display")
                        textbutton _("Window") action Preference("display", "window")
                        textbutton _("Fullscreen") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Skip")
                    textbutton _("Unseen Text") action Preference("skip", "toggle")
                    textbutton _("After Choices") action Preference("after choices", "toggle")
                    textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))

                ## Additional vboxes of type "radio_pref" or "check_pref" can be
                ## added here, to add additional creator-defined preferences.

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("Text Speed")

                    bar value Preference("text speed")

                    label _("Auto-Forward Time")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("Music Volume")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Sound Volume")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Test") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("Voice Volume")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Test") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Mute All"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 2

style pref_label_text:
    yalign 1.0
    bold True 

style pref_vbox:
    xsize 225

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.text_properties("radio_button")

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.text_properties("check_button")

style slider_slider:
    xsize 350

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 10

style slider_button_text:
    properties gui.text_properties("slider_button")

style slider_vbox:
    xsize 450


## History screen ##############################################################
##
## This is a screen that displays the dialogue history to the player. While
## there isn't anything special about this screen, it does have to access the
## dialogue history stored in _history_list.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu
    zorder 2

    ## Avoid predicting this screen, as it can be very large.
    predict False

    use meta_screen(_("History"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        for h in _history_list:

            window:

                ## This lays things out properly if history_height is None.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## Take the color of the who text from the Character, if
                        ## set.
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("The dialogue history is empty.")


## This determines what tags are allowed to be displayed on the history screen.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Help screen #################################################################
##
## A screen that gives information about key and mouse bindings. It uses other
## screens (keyboard_help, mouse_help, and gamepad_help) to display the actual
## help.

screen help():

    tag menu
    zorder 2

    default device = "controls"

    use meta_screen(_("Help"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 15

            hbox:

                textbutton _("MS-Controls") action SetScreenVariable("device", "controls")

                textbutton _("Keyboard") action SetScreenVariable("device", "keyboard")
                textbutton _("Mouse") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Gamepad") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help
            elif device == "controls":
                use controls_help


screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Space")
        text _("Advances dialogue without selecting choices.")

    hbox:
        label _("Arrow Keys")
        text _("Navigate the interface.")

    hbox:
        label _("Escape")
        text _("Accesses the game menu.")

    hbox:
        label _("Ctrl")
        text _("Skips dialogue while held down.")

    hbox:
        label _("Tab")
        text _("Toggles dialogue skipping.")

    hbox:
        label _("Page Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Page Down")
        text _("Rolls forward to later dialogue.")

    hbox:
        label "H"
        text _("Hides the user interface.")

    hbox:
        label "S"
        text _("Takes a screenshot.")

    hbox:
        label "V"
        text _("Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}.")

    hbox:
        label "Shift+A"
        text _("Opens the accessibility menu.")


screen mouse_help():

    hbox:
        label _("Left Click")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Middle Click")
        text _("Hides the user interface.")

    hbox:
        label _("Right Click")
        text _("Accesses the game menu.")

    hbox:
        label _("Mouse Wheel Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Mouse Wheel Down")
        text _("Rolls forward to later dialogue.")


screen gamepad_help():

    hbox:
        label _("Right Trigger\nA/Bottom Button")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Left Trigger\nLeft Shoulder")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Right Shoulder")
        text _("Rolls forward to later dialogue.")

    hbox:
        label _("D-Pad, Sticks")
        text _("Navigate the interface.")

    hbox:
        label _("Start, Guide, B/Right Button")
        text _("Accesses the game menu.")

    hbox:
        label _("Y/Top Button")
        text _("Hides the user interface.")

    textbutton _("Calibrate") action GamepadCalibrate()

screen controls_help():

    hbox: 
        label _("F5")
        text _("Quick Save.")
    
    hbox: 
        label _("F6")
        text _("Quick Load.")

    hbox: 
        label _("D")
        text _("Delete save slot on hover.")
    
    hbox: 
        label _("ESC")
        text _("Access Computer UI Menu and exit game menus and apps.")
    
    hbox: 
        
        fixed: 
            style "help_icon"

            add hint_icon_idle xysize(label_icon_width, label_icon_height) yalign 0.5 xalign 1.0

        text _("Click for a hint when available.")

# Help Styles

style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 8

style help_button_text:
    properties gui.text_properties("help_button")

style help_label:
    xsize label_width

style help_hbox: 
    spacing label_right_pad

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0

style help_icon:
    xsize label_width
    ysize label_icon_height

## Ending Gallery screen #######################################################
## 
## This screen serves as a gallery for endings the Player has achieved. 

screen ending_gallery(): 

    tag menu 
    zorder 2

    $ screen_name = "Ending Gallery"

    $ ending_lock_icon_width = 300 
    $ ending_lock_icon_height = 350

    if persistent.player_endings == 0: # Zero Endings Unlocked
        use meta_screen(_(screen_name)): 

            fixed:
                style "ending_gallery"

                vbox: 
                    style "ending_gallery_zero_vbox"

                    add lock_icon_black: 
                        xysize(ending_lock_icon_width, ending_lock_icon_height)
                        xalign 0.5

                    text "Currently no Available Endings": 
                        style "ending_gallery_zero_text"

    else: # At Least One Ending Unlocked 
        
        use meta_screen(_(screen_name), "viewport", scrollbars=None, top_pad=50): 

            fixed: 
                style "ending_gallery_endings"

                # Ending Grid Placeholder 
                grid 2 3: 
                    style "ending_gallery_grid"

                    fixed: 
                        style "ending_gallery_grid_entry"
                        add "#a71f1f": 
                            xysize(ending_grid_entry_width, ending_grid_entry_height)

                    fixed: 
                        style "ending_gallery_grid_entry"
                        add "#000": 
                            xysize(ending_grid_entry_width, ending_grid_entry_height)

                    fixed: 
                        style "ending_gallery_grid_entry"
                        add "#000": 
                            xysize(ending_grid_entry_width, ending_grid_entry_height)
                    
                    fixed: 
                        style "ending_gallery_grid_entry"
                        add "#000": 
                            xysize(ending_grid_entry_width, ending_grid_entry_height)
                    
                    fixed: 
                        style "ending_gallery_grid_entry"
                        add "#000": 
                            xysize(ending_grid_entry_width, ending_grid_entry_height)


# Ending Gallery Styles 

style ending_gallery is clipped

# Ending Gallery Zero Endings Main Content Container 
style ending_gallery_zero_vbox is clipped
style ending_gallery_zero_vbox: 
    xysize(655, 415)
    xalign 0.5
    yalign 0.5
    spacing 40 

style ending_gallery_zero_text is label_text
style ending_gallery_zero_text:
    xalign 0.5
    color "#000"

style ending_gallery_endings: 
    xysize (1200, 430)
    xalign 0.5
    yalign 0.5

style ending_gallery_grid:
    spacing 20
    xalign 0.5
    yalign 0.5

style ending_gallery_grid_entry:
    xysize(ending_grid_entry_width, ending_grid_entry_height)


################################################################################
## Special Gameplay screens
################################################################################

## Exit Disabled Warning Screen ################################################
##
## This screen warns the player that the exit button for the app is currently unavailable.

screen exit_disabled_warning(app):

    zorder 20

    frame: 

        style "exit_disabled_warning_frame"

        text "{b}Note:{/b} [app] App exit button is currently unavailable. Use ESC shortcut to close out of app.":
            style "exit_disabled_warning_text"

# Exit Disabled Warning Styles

# Exit Disabled Warning Frame
style exit_disabled_warning_frame:

    background gui.muted_color
    # Center Horizontally 
    xalign 0.5 
    # Top Padding
    ypos 10

# Exit Disabled Warning Text
style exit_disabled_warning_text:

    size 16 
    color gui.hover_color
    # Center Horizontally 
    xalign 0.5
    textalign 0.5

## Freeze Hint Display Screen ##################################################
##
## This screen displays a hint for the player in order to end a freeze and 
## move on with the story

screen freeze_hint_display():

    zorder 150

    if not renpy.get_screen("computer_ui_menu") and ms._current_hint is not None:

        fixed:
            style "freeze_hint_display_frame"

            # Lightbulb Button
            imagebutton:
                idle hint_icon_idle
                hover hint_icon_hover

                action ToggleVariable("ms._hint_expanded")

                hovered SetVariable("ms._tooltip_style_override", "hint_tooltip")
                unhovered SetVariable("ms._tooltip_style_override", None)

                tooltip "Toggle Hint"

            # Hint Text (only when expanded)
            if ms._hint_expanded:
                frame:
                    style "hint_text_frame"
                    text "{b}Hint:{/b} [ms._current_hint]":
                        style "freeze_hint_display_text"

# Freeze Hint Display Styles 

# Freeze Hint Display Frame
style freeze_hint_display_frame:
    background None
    xpos 70
    ypos 5

# Freeze Hint Display Text
style hint_text_frame:
    background gui.muted_color
    xpos 30  # offset from icon
    ypos 0

## Notif Button Template #######################################################
##
## This is a template for Notification Buttons 

screen notif_button(app_screen, app_prefix, notif_bg="gui/placeholders/light_gray_background.svg", notif_icon=grid_slot): 

    zorder 100

    $ icon_width = 52
    $ icon_height = 50

    if button_disabled(app_screen): 

        $ action = NullAction()
    else: 
        
        # Show App Screen 
        $ action = Function(open_app_exclusive, app_screen) 

    button: 

        style "notif_button"

        action action

        add notif_bg: 
            xysize(notif_button_width, notif_button_height)

        frame: 

            style "notif_button_frame"

            hbox: 
                style "notif_button_hbox"

                add notif_icon: 
                    xysize(icon_width, icon_height)

                vbox: 

                    style "notif_button_vbox"

                    text "[app_prefix] Notification": 
                        style "notif_button_title"
                    
                    transclude 

# Notif Button Styles 

# Notif Button 
style notif_button is clipped
style notif_button: 

    xysize(notif_button_width, notif_button_height)
    xalign 0.98
    ypos 40

# Notif Button Frame 
style notif_button_frame: 

    # Fill to Contents
    xfill True 
    yfill True 
    # Remove Frame Background
    background None
    # Padding 
    padding(15, 10, 15, 10)
    # Center 
    xalign 0.5
    yalign 0.5

# Notif Button Content Container
style notif_button_hbox: 

    # Fill to Contents
    xfill True 
    yfill True 
    # Center Horizontally 
    xalign 0.5

# Notif Button Text Container
style notif_button_vbox: 
    # Center Horizontally 
    xalign 0.5 
    # Gap Between notif button text 
    spacing 10 

# Notif Button Text
style notif_button_text: 
    color "#000"
    size 15
    textalign 0.5
    # Center Horizontally 
    xalign 0.5

# Notif Button Title Text 
style notif_button_title is notif_button_text: 
    size 18
    bold True 

## Chat Notification Screen ####################################################
##
## This screen displays a chat notification pop up that doubles as 
## a button to open chat app

screen chat_app_notification(msg=1): 

    zorder 100

    use notif_button("chat_app", "Chat", notif_icon=chat_grid_icon):

        $ notif_det = ""

        if msg == 1: 

            $ notif_det = "1 New Message"

        else: 

            $ notif_det = "[msg] New Messages"

        text [notif_det] style "notif_button_text"

## Profile App screen ##########################################################
## 
## A screen that gives information about the player's current Player Name, 
## Wallet Location, as well as Rapport & Suspicion Stats

screen profile_app(): 

    tag app
    zorder 10
    modal True

    # App Screen Dimensions 
    $ window_width = 700
    $ window_height = 600
    $ content_width = 650
    $ content_height = 525

    # Profile Pic
    $ profile_pic_width = 100
    $ profile_pic_height = 100
    $ profile_pic_top_pad = 95

    $ app_title = "Profile"
    
    use app_screen(window_width, window_height, content_width, content_height, app_title):
                
        # Profile Info
        fixed: 
            style "profile_info"

            # Info Content Area
            add profile_info_backdrop:
                xysize(profile_section_width, profile_info_height)

            # Profile Pic
            add abyss_stares_profile_pic:
                xysize(profile_pic_width, profile_pic_height)
                xpos profile_content_left_pad
                ypos profile_pic_top_pad

            # Profile ID
            vbox: 
                style "profile_id"

                text "[ms.player_name]": 
                    style "profile_player_name_text"

                text "The Abyss Stares Back": 
                    style "profile_pen_name_text"

            # Deadline Reminder Widget
            fixed: 
                style "deadline_widget"

                add deadline_widget_backdrop:
                    xysize(widget_width, widget_height)

                # Widget Content
                fixed:
                    style "deadline_widget_content"

                    # Calendar Icon Placeholder
                    add calendar_icon:
                        xysize(widget_content_height, widget_content_height)

                    # Text Column
                    fixed: 
                        style "deadline_widget_text"

                        # Label
                        fixed: 
                            style "deadline_widget_label"

                            text "Book Deadline":
                                style "deadline_widget_label_text"

                        # Detail
                        fixed:
                            style "deadline_widget_detail"

                            # In Badge
                            fixed: 
                                style "deadline_widget_in"

                                text "in":
                                    style "deadline_widget_in_text"

                            # Days Badge
                            fixed:
                                style "deadline_widget_days"

                                add "#000"

                                text "[ms.deadline] days":
                                    style "deadline_widget_days_text"

        # Trackers
        fixed: 
            style "profile_trackers"

            # Wallet Tracker 
            fixed: 
                style "wallet_tracker"

                add wallet_tracker_backdrop:
                    xysize(wallet_tracker_width, profile_trackers_height)

                # Wallet Tracker Content
                vbox: 
                    style "wallet_tracker_content"

                    # Title
                    text "Wallet":
                        style "wallet_tracker_title"

                    # Map Sprite
                    fixed: 
                        style "wallet_tracker_map"

                        add wallet_tracker_map:
                            xysize(wallet_tracker_map_width, wallet_tracker_map_height)

                        vbox: 
                            style "wallet_tracker_map_spotter"

                            add wallet_tracker_spotter:
                                xysize(wallet_tracker_spotter_width, wallet_tracker_spotter_height)
                                xalign 0.5

                            text ("Nearby" if ms.wallet_on_person else "Home"):
                                style "wallet_tracker_location_text"

            # Stat Tracker
            fixed: 
                style "stat_tracker"

                add stat_tracker_backdrop:
                    xysize(stat_tracker_width, profile_trackers_height)

                # Stat Tracker Content
                vbox: 
                    style "stat_tracker_content"

                    # Suspicion Row
                    fixed: 
                        style "stat_tracker_row"

                        # Icon + Body
                        hbox:
                            style "stat_tracker_body"

                            add suspicion_icon:
                                xysize(stat_tracker_row_icon_size, stat_tracker_row_icon_size)
                                yalign 1.0

                            vbox:
                                style "stat_tracker_row_body"

                                text "Suspicion":
                                    style "stat_tracker_row_label"

                                if ms.suspicion is not None:
                                    bar:
                                        style "stat_tracker_row_bar"
                                        value StaticValue(ms.suspicion, 10)
                                else:
                                    bar:
                                        style "stat_tracker_row_bar_locked"
                                        value StaticValue(0, 10)

                        # Value / Lock
                        fixed:
                            style "stat_tracker_row_value_container"

                            if ms.suspicion is not None:
                                text "[ms.suspicion]":
                                    style "stat_tracker_row_value"
                            else:
                                add lock_icon:
                                    xysize(stat_tracker_row_lock_width, stat_tracker_row_lock_height)
                                    xalign 1.0
                                    yalign 0.5

                    # Rapport Row
                    fixed: 
                        style "stat_tracker_row"

                        # Icon + Body
                        hbox:
                            style "stat_tracker_body"

                            add rapport_icon:
                                xysize(stat_tracker_row_icon_size, stat_tracker_row_icon_size)
                                yalign 1.0

                            vbox:
                                style "stat_tracker_row_body"

                                text "Rapport":
                                    style "stat_tracker_row_label"

                                if ms.rapport is not None:
                                    bar:
                                        style "stat_tracker_row_bar"
                                        value StaticValue(ms.rapport, 10)
                                else:
                                    bar:
                                        style "stat_tracker_row_bar_locked"
                                        value StaticValue(0, 10)

                        # Value / Lock
                        fixed:
                            style "stat_tracker_row_value_container"

                            if ms.rapport is not None:
                                text "[ms.rapport]":
                                    style "stat_tracker_row_value"
                            else:
                                add lock_icon:
                                    xysize(stat_tracker_row_lock_size, stat_tracker_row_lock_size)
                                    xalign 1.0
                                    yalign 0.5

# Profile App Styles 

# Profile Info Section
style profile_info is clipped

style profile_info: 
    xysize(profile_section_width, profile_info_height)
    xalign 0.5
    ypos profile_info_top_pad

# Profile ID Container
style profile_id is clipped

style profile_id: 
    xpos profile_content_left_pad
    ypos (profile_pic_top_pad + profile_pic_height)
    spacing 10

# Profile ID Texts
style profile_player_name_text is bolded

style profile_player_name_text: 
    size 20

style profile_pen_name_text: 
    size 18

# Deadline Widget
style deadline_widget is clipped

style deadline_widget: 
    xysize(widget_width, widget_height)
    xpos 365
    ypos 30

# Deadline Widget Content
style deadline_widget_content is clipped

style deadline_widget_content: 
    xysize(widget_content_width, widget_content_height)
    xpos 8
    yalign 0.5

# Deadline Widget Text Column
style deadline_widget_text is clipped

style deadline_widget_text: 
    xysize(widget_text_width, widget_content_height)
    xpos (widget_content_height + 10)

# Deadline Widget Label
style deadline_widget_label is clipped

style deadline_widget_label: 
    xysize(widget_text_width, widget_label_height)
    ypos widget_label_top_pad

style deadline_widget_label_text is bolded

style deadline_widget_label_text: 
    size 14
    color "#000000"
    xalign 0.5
    yalign 0.5

# Deadline Widget Detail
style deadline_widget_detail is clipped

style deadline_widget_detail: 
    xysize(widget_text_width, widget_detail_height)
    ypos (widget_label_top_pad + widget_label_height)
    xpos 15

# Deadline Widget In Badge
style deadline_widget_in is clipped

style deadline_widget_in: 
    xysize(widget_in_size, widget_in_size)

style deadline_widget_in_text: 
    size 12
    color "#000000"
    yalign 0.5
    xalign 0.5

# Deadline Widget Days Badge
style deadline_widget_days is clipped

style deadline_widget_days: 
    xysize(60, 20)
    xpos (widget_in_size + 5)

style deadline_widget_days_text: 
    size 12
    color "#C8C8C8"
    yalign 0.5
    xalign 0.5

# Trackers Section
style profile_trackers is clipped

style profile_trackers: 
    xysize(profile_section_width, profile_trackers_height)
    xalign 0.5
    ypos (profile_info_top_pad + profile_info_height + 19)

# Wallet Tracker
style wallet_tracker is clipped

style wallet_tracker: 
    xysize(wallet_tracker_width, profile_trackers_height)

# Wallet Tracker Content
style wallet_tracker_content is clipped

style wallet_tracker_content:
    xysize(wallet_tracker_content_width, wallet_tracker_content_height)
    xalign 0.5
    yalign 0.5
    spacing wallet_tracker_title_gap

# Wallet Tracker Title
style wallet_tracker_title is bolded
style wallet_tracker_title:
    xsize(wallet_tracker_content_width)
    ysize(wallet_tracker_title_height)
    textalign 0.5
    xalign 0.5
    size 20
    color "#C8C8C8"

# Wallet Tracker Map
style wallet_tracker_map is clipped
style wallet_tracker_map:
    xysize(wallet_tracker_map_width, wallet_tracker_map_height)

style wallet_tracker_map_spotter is clipped: 
    # Center Horizontally
    xalign 0.5
    # Push to the right about half way to the corner
    yalign 0.7
    # Spacing between spotter and Text
    spacing 4

# Wallet Tracker Location Text
style wallet_tracker_location_text is bolded
style wallet_tracker_location_text:
    size 14
    color "#C8C8C8"
    textalign 0.5
    xalign 0.5

# Stat Tracker
style stat_tracker is clipped
style stat_tracker: 
    xysize(stat_tracker_width, profile_trackers_height)
    xpos stat_tracker_left_pad

# Stat Tracker Content
style stat_tracker_content is clipped
style stat_tracker_content:
    xysize(stat_tracker_content_width, stat_tracker_content_height)
    xalign 0.5
    yalign 0.5
    spacing stat_tracker_row_gap

# Stat Tracker Row
style stat_tracker_row is clipped
style stat_tracker_row:
    xysize(stat_tracker_content_width, stat_tracker_row_height)

style stat_tracker_body:
    # Push to the right 
    yanchor 1.0
    # Match the bottom padding of icon 
    ypos stat_tracker_icon_bottom
    # Gap between rows
    spacing stat_tracker_row_icon_gap

# Stat Tracker Row Body
style stat_tracker_row_body is clipped
style stat_tracker_row_body:
    xsize(stat_tracker_row_body_width)
    yfit True
    # Spacing between Label and Bar
    spacing 2

# Stat Tracker Row Label
style stat_tracker_row_label is bolded
style stat_tracker_row_label:
    xsize(stat_tracker_row_body_width)
    size 16
    color "#C8C8C8"

# Stat Tracker Row Bar
style stat_tracker_row_bar:
    xsize(stat_tracker_row_body_width)
    ysize(stat_tracker_row_bar_height)
    left_bar gui.accent_color
    right_bar "#C8C8C8"

style stat_tracker_row_bar_locked is stat_tracker_row_bar:
    right_bar "#666"

# Stat Tracker Row Value Container
style stat_tracker_row_value_container is clipped
style stat_tracker_row_value_container:
    xysize(stat_tracker_row_lock_width, stat_tracker_row_lock_height)
    xalign 1.0
    yanchor 1.0
    ypos stat_tracker_icon_bottom

# Stat Tracker Row Value
style stat_tracker_row_value is bolded
style stat_tracker_row_value:
    xalign 1.0
    yalign 0.5
    size 16
    color "#C8C8C8"

## Chat App screen ####################################################################
## 
## A screen that stores away Chats between the Player Character & other 
## Characters which serve as a part of the narrative

screen chat_app(): 

    tag app 
    zorder 10 
    modal True 

    on "hide" action If(ms._in_chat_block, false=SetVariable("ms.active_contact", None)), If(ms._in_chat_block, false=Function(nvl_clear))

    # App Screen Dimensions 
    $ window_width = 900
    $ window_height = 600
    $ content_width = 850
    $ content_height = 525
    $ contact_panel_content_bot_pad = contact_panel_gap
    $ contact_panel_content_top_pad = contact_panel_gap
    $ contact_panel_content_width = contact_button_width
    $ contact_panel_content_height = contact_panel_height - contact_panel_content_bot_pad - contact_panel_content_top_pad

    $ app_title = "Chat"

    use app_screen(window_width, window_height, content_width, content_height, app_title):

        fixed: 

            style "chat_app"

            # Contact Panel 
            fixed: 
                style "contact_panel"
            
                add contact_panel_backdrop:
                    xysize(contact_panel_width, contact_panel_height)

                fixed: 
                    xysize(contact_panel_content_width, contact_panel_content_height)
                    xalign 0.5
                    yalign 0.5

                    # Contact List
                    use scrollable_content("vpgrid", spacing=contact_panel_gap, scrollbars=None, vp_width=contact_panel_content_width, vp_height=contact_panel_content_height): 

                        # And (Theo) - Contact Button 
                        use contact_button("And", avatar=and_profile_pic, tooltip=tooltip_content["chat_t"])

                        # At You (Victor) - Contact Button 
                        use contact_button("At You", avatar=at_you_profile_pic, tooltip=tooltip_content["chat_v"])

                        # Golden Manager - Contact Button 
                        use contact_button("Golden Manager", avatar=golden_manager_profile_pic, tooltip=tooltip_content["chat_l"])

                        # The Abyss Stares Back (Player) - Contact Button 
                        use contact_button("The Abyss Stares Back", avatar=abyss_stares_profile_pic, tooltip=tooltip_content["chat_c"])

                        # Stare Into The Abyss - Contact Button
                        use contact_button("Stare Into The Abyss", avatar=stare_into_profile_pic, tooltip=tooltip_content["chat_m"])

            # Chat Box
            fixed: 
                style "chat_box"

                add chat_box_backdrop:
                    xysize(chat_box_width, chat_box_height)

                if ms.active_contact: 
                    use chat_box(ms.active_contact)

# Chat App Styles 

# Chat App Main Content Container
style chat_app is clipped

style chat_app: 
    xysize(contact_panel_width + chat_box_width + contact_panel_gap, contact_panel_height)
    # Left Padding
    xpos chat_app_pad
    # Top Padding 
    ypos chat_app_pad

# Chat Contact Panel Container 
style contact_panel is clipped

style contact_panel: 
    xysize(contact_panel_width, contact_panel_height)

# Chat Box Container 
style chat_box is clipped 

style chat_box: 
    xysize(chat_box_width, chat_box_height)
    # Left Padding 
    xpos (contact_panel_width + contact_panel_gap)

## Contact Button Template ############################################################
## 
## A template screen for contact buttons, which will activate the chat box for contact

screen contact_button(name, avatar="#808080", tooltip=None): 

    $ online = is_contact_online(name)

    $ contact_profile_width = 60 
    $ contact_profile_height = contact_profile_width
    $ contact_profile_top_pad = 5
    $ online_status_dot_width = 6 
    $ online_status_dot_height = online_status_dot_width

    button: 

        id name

        style "contact_button"

        hovered SetVariable("ms._tooltip_style_override", "profile_preview")
        unhovered SetVariable("ms._tooltip_style_override", None)

        if tooltip: 
            tooltip tooltip

        # Disable Button if disablers are on and screen is not Computer UI Menu
        if button_disabled(name):

            action NullAction()
            
        else: 

            action SetVariable("ms.active_contact", name), If(ms._in_chat_block, false=Function(nvl_clear))

        add contact_item_backdrop: 
            xysize(contact_button_width, contact_button_height)

        # Contact Button Content 
        hbox: 
            style_prefix "chat_contact"
            style "chat_contact_profile_name"

            # Contact Profile
            add avatar: 
                ypos contact_profile_top_pad
                xysize(contact_profile_width, contact_profile_height)

            # Contact Name
            fixed: 

                text name

        if online: 
            $ online_status = "online"
            $ color = gui.accent_color
            $ dot = status_online_dot
        else: 
            $ online_status = "offline"
            $ color = gui.idle_color
            $ dot = status_offline_dot

        # Online Status Text Container 
        fixed: 
            style "chat_online_status"

            add "#000": 
                xysize (contact_status_width, contact_status_height)

            add dot:
                xysize(online_status_dot_width, online_status_dot_height)
                yalign 0.5
                xpos contact_status_xpad

            text online_status: 
                style "chat_online_status_text"
                color color

# Contact Button Styles

style chat_online_status_text is bolded 

style chat_online_status_text: 
    # Push to the right of container 
    xalign 1.0
    # Right Padding 
    xoffset -(contact_status_xpad)
    # Center vertically 
    yalign 0.5 
    # Text size 
    size 10 

# Contact Button Container 
style contact_button is clipped 

style contact_button: 
    xysize(contact_button_width, contact_button_height)
    xalign 0.5 

# Chat Contact Button Container 
style chat_contact is clipped
style chat_contact: 
    # Left Padding 
    xpos 15
    # Center Vertically
    yalign 0.5 
    # Gap Between Contact Avatar & Name
    spacing 15

# Chat Contact Button Text 
style chat_contact_text is bolded 
style chat_contact_text: 
    xalign 0.5
    size 16
    color "#000"
    textalign 0.5

# Chat Contact Contact Name Container 
style chat_contact_fixed is clipped
style chat_contact_fixed: 

    xysize (100, 70)

style chat_contact_profile_name is chat_contact

style chat_online_status is chat_contact 

style chat_online_status: 
    xysize (contact_status_width, contact_status_height)
    xalign 0.95
    yalign 0.95

## Chat Box Template ###########################################################
##
## Screen Template for an active Chat Box inside Chat App. 

screen chat_box(contact):

    ## Chat Box Header 
    fixed: 

        style "chat_box_header"

        add chat_box_header_backdrop: 
            xysize(chat_box_header_width, chat_box_header_height)

        text contact: 
            style "chat_box_header_text"

    ## Main Content Area
    fixed: 

        style "chat_box_content"

        fixed: 
            style "chat_box_bubble_content"

            # Chat Content 
            use scrollable_content("viewport", spacing=15, scrollbars=None, yinitial=1.0, yadjustment=adj):
                
                # Chat Buffer ? 

                # Chat History 
                for entry in get_chat_entries(contact): 

                    # Timestamp marker
                    if isinstance(entry, dict): 
                        if entry["type"] == "date": 
                            use chat_date_stamp(entry["value"])
                        else: 
                            use chat_time_stamp(entry["value"])

                    # Messages
                    else: 
                    
                        use chat_bubble(entry.who, entry.what)

                # Live Chat
                if nvl_list:
                    
                    # Print Chat Date
                    if ms._chat_date_change: 
                        use chat_date_stamp(ms.abyss_date.strftime("%a, %b %d"))

                    # Print Chat Time 
                    use chat_time_stamp(ms.abyss_time)
                    
                    # Print Chat Bubbles
                    for entry in nvl_list: 
                        use chat_bubble(entry[0], entry[1])
                    
    # Keyboard Field

    fixed: 
        style "chat_box_keyboard"
        clipping True

        add keyboard_bubble:
            xysize(chat_box_key_width, chat_box_key_height)

# Chat Box Styles 

style chat_box_header is clipped
style chat_box_header:
    xysize(chat_box_header_width, chat_box_header_height)

style chat_box_header_text is bolded
style chat_box_header_text: 
    # Center
    xalign 0.5 
    yalign 0.5 
    # Text Size
    size 25

style chat_box_content is clipped
style chat_box_content: 
    xysize(chat_box_content_width, chat_box_content_height)
    ypos chat_box_content_top_pad

style chat_box_bubble_content: 
    xysize(chat_box_bubble_content_width, chat_box_bubble_content_height)
    xalign 0.5 
    yalign 0.5 

style chat_box_keyboard: 
    xysize(chat_box_key_width, chat_box_key_height)
    xalign 0.5
    yanchor 1.0 
    ypos (chat_box_height - 15)


## Chat Bubble screen ##########################################################
##
## A screen that displays a script line tied to a nvl type character 

screen chat_bubble(who, what): 

    $ is_sent = (who == chat_c.name)
    $ bubble = chat_bubble_sent if is_sent else chat_bubble_received
    $ bubble_text_color = "#000" if is_sent else "#C8C8C8"
    $ xalign = 1.0 if is_sent else 0


    frame: 

        style "chat_bubble_frame"

        xalign xalign

        background Frame(bubble, 12, 12, 12, 12)

        # Chat Bubble Text Container
        fixed: 
            style "chat_bubble_content"

            text what: 
                style "chat_bubble_text"
                color bubble_text_color

# Chat Bubble Styles

style chat_bubble_frame is clipped 
style chat_bubble_frame: 
    xsize chat_bubble_width
    padding (20, 10, 20, 10)

style chat_bubble_content is clipped 
style chat_bubble_content:
    xsize chat_bubble_text_height
    yfit True

style chat_bubble_text: 
    xsize chat_bubble_text_height
    size 16 

## Chat Timestamp template for chat ############################################
##
## A screen that displays a date stamp

screen timestamp_for_chat(stamp): 

    frame: 

        style "chat_stamp_frame"

        # Timestamp Text Container
        fixed: 
            
            style "chat_stamp_fixed"

            text stamp: 
                style "chat_stamp_text"

# Timestamp Styles 

# Chat Stamp Frame
style chat_stamp_frame is clipped
style chat_stamp_frame: 
    # Height of stamp 
    ysize stamp_frame_height 
    # Center
    xalign 0.5
    yalign 0.5
    # Padding 
    padding (stamp_frame_pad, stamp_frame_pad, stamp_frame_pad, stamp_frame_pad)

    background "#C8C8C8" 

# Chat Stamp Content Container 
style chat_stamp_fixed is clipped
style chat_stamp_fixed:
    # Height of Content Container
    ysize stamp_content_height
    # Fill Content Width
    xfit True
    # Center 
    xalign 0.5
    yalign 0.5

# Chat Stamp Text
style chat_stamp_text is bolded 
style chat_stamp_text: 

    # Match to stamp content container 
    ysize stamp_content_height
    # Align Text
    textalign 0.5
    size 14
    color "#000"

## Chat Datestamp screen #######################################################
##
## A screen that displays a date stamp for chat

screen chat_date_stamp(date): 

    use timestamp_for_chat(date)

## Chat Timestamp screen #######################################################
## 
## A screen that displays a time stamp for chat

screen chat_time_stamp(time): 

    use timestamp_for_chat(time)

## Draft App screen ############################################################
## 
## A screen that lets the player view the progress of the Epilogue Draft 
## the Player Character is writing on throughout the game

screen draft_app(): 

    tag app 
    zorder 10 
    modal True 

    $ app_title = "Draft"

    use app_screen(draft_window_width, draft_window_height, draft_scroll_width, draft_scroll_height, app_title, "draft_tools"): 

        frame: 
            style "draft_app_frame"

            # Fake sense that there is something to scroll up to but don't make it actually scroll 
                # Maybe make the scroll bar look like it's already somewhat scrolled ? 
                # Or instead of scroll do something like make it look like chapters have been drafted in different files 
                    # Only file you (player) has access to is the epilogue 
                    # But all the other chapters are there you just can't click 
                    # could be implemented into tool bar for draft_app 
                        # Needs a little concept redesigning to work though 
                        # or maybe not too much... maybe can just add a related icon with implication
                            # maybe like hover on the icon will show other files ...

            use draft_file()

# Draft App Styles

style draft_app_frame is clipped 

style draft_app_frame: 
    xsize draft_frame_width
    ysize (draft_header_height + draft_content_height)
    background None 
    padding (10, 9, 10, 9)

## Draft File Template #########################################################
##
## Screen Template for an active Draft File inside Draft App.

screen draft_file(log_name="epilogue", book_title="To Be Or Not To Be", book_abrv="tbontb"): 

    # Chapter Title from log_name
    # ex. (default log_name) 
    #   chapter_title = "Epilogue"
    $ chapter_title = log_name[0].upper() + log_name[1:]

    # File Name from book_abrv and log_name 
    # ex. (default book_abrv and default log_name) 
    #   file_name = "tbontb_epilogue_transcript"
    $ file_name = book_abrv + "_" + log_name + "_transcript"

    $ paragraph_gap = 20 
    $ content_top_pad = 15
    $ content_bot_pad = content_top_pad
    $ content_left_pad = 10
    $ content_right_pad = content_left_pad

    # Display Fixed Chapter Title Header
    fixed: 
        style "draft_file_header"

        # Book Chapter Title 
        # ex. (default book_title & default chapter_title) 
        #   "To Be Or Not To Be - Epilogue"
        text (book_title + " - " + chapter_title): 
            style "draft_title_text"

        # Auto Scroll
        hbox:
            style "auto_scroll_hbox"

            # Scroll to top 
            imagebutton: 

                idle up_icon_idle 
                hover up_icon_hover

                style "scroll_button"

                action Function(scroll_top, adj)

                tooltip "Scroll to top"

            # Scroll to bottom 
            imagebutton: 

                idle down_icon_idle
                hover down_icon_hover 

                style "scroll_button"

                action Function(scroll_bottom, adj)

                tooltip "Scroll to bottom"

    # Scrollable Content 
    fixed: 
        style "draft_file_content" 

        if ms._book_transcript.get(log_name, []): 

            # Book Transcript 
            $ transcript = print_transcript(log_name)
            
            use scrollable_content("viewport", spacing=paragraph_gap, top_pad=content_top_pad, bottom_pad=content_bot_pad, left_pad=content_left_pad, right_pad=content_right_pad, yinitial=1.0, yadjustment=adj): 

                for paragraph in transcript: 

                    text paragraph: 
                        style "draft_file_paragraph"


style draft_file_header is clipped
style draft_file_header: 
    xysize(draft_header_width, draft_header_height)

style draft_title_text is bolded
style draft_title_text: 
    # Center
    xalign 0.5 
    yalign 0.5 
    color "#000"
    size 22

style auto_scroll_hbox: 
    # Scooch to the right 
    xalign 1.0 
    xoffset -6
    # Center vertically 
    yalign 0.5 
    # Spacing between auto scroll buttons 
    spacing 2

style scroll_button: 
    xysize(scroll_button_width, scroll_button_height)

style draft_file_content is clipped
style draft_file_content: 
    xysize(draft_content_width, draft_content_height)
    # Top Padding
    ypos draft_header_height

style draft_file_paragraph: 
    color "#000"
    size 18
    xfill True 

## Draft Tools screen ##########################################################
## 
## A screen that displays Draft App Tools
## Decorative (for now)

screen draft_tools(): 

    tag tools

    fixed: 
        xysize(draft_window_width, draft_window_height - app_header_height)
        ypos app_header_height + 1
        clipping True

        # Top Toolbar
        fixed: 
            style "toolbar"

            add draft_toolbar_backdrop: 
                xysize (draft_toolbar_width, draft_toolbar_height)

            frame: 
                style "toolbar_frame"

                fixed: 
                    xysize(draft_toolbar_content_width, draft_toolbar_content_height)
                
                    # Mode Switch Icons
                    hbox: 
                        style "mode_switch_icons"

                        # Edit Icon
                        use draft_tool_icon(edit_icon_idle, style="edit_icon", tooltip="Edit Mode", selected_idle=edit_icon_selected)
                            
                        # Read Icon
                        use draft_tool_icon(read_icon_idle, style="read_icon", tooltip="View Mode", selected_idle=read_icon_selected, selected=True)

                    # Misc Icons
                    hbox: 
                        style "misc_icons"

                        # Clipboard Icon
                        use draft_tool_icon(cp_icon, style="cp_icon", tooltip="Copy & Paste")
                        
                        # Scissor Icon 
                        use draft_tool_icon(cut_icon, style="cut_icon", tooltip="Cut")

                        # Microphone Icon 
                        use draft_tool_icon(mic_icon, style="mic_icon", tooltip="Voice Recordings")

                        # Printer Icon 
                        use draft_tool_icon(print_icon, style="print_icon", tooltip="Print")

                        # Airplane Icon
                        use draft_tool_icon(share_icon, style="share_icon", tooltip="Share")

                        # Three Dots Icon 
                        use draft_tool_icon(more_icon, style="more_icon", tooltip="Expand Toolbar Options")
                        
                    # Open Files Icons
                    hbox: 
                        style "open_files_icons"

                        # Folder Icon 
                        use draft_tool_icon(folder_icon, style="folder_icon", tooltip="Choose Folder")

                        # File Icon 
                        use draft_tool_icon(file_icon_backdrop, style="file_icon", text="tbontb_epilogue", tooltip="Choose File")
                        

        # Bottom Settings Bar
        fixed: 
            style "settings_bar"

            add draft_settings_bar_backdrop: 
                xysize (draft_settings_bar_width, draft_settings_bar_height)

            frame: 
                style "settings_bar_frame"

                fixed: 
                    xysize(draft_settings_bar_content_width, draft_settings_bar_content_height)

                    # Save Icons 
                    hbox: 
                        style "save_icons"

                        # Save Mode Icon
                        use draft_tool_icon(save_mode_icon_backdrop, style="save_mode_icon", text="Auto", tooltip="Save Mode", settings=True)

                        # Save Status Icon 
                        use draft_tool_icon(save_status_saved_icon, style="save_status_icon", tooltip="Save Status", settings=True)

                    # Star Icons
                    hbox: 
                        style "star_icons"

                        # Star Icon 
                        use draft_tool_icon(starred_icon_idle, style="starred_icon", tooltip="Bookmark", settings=True, selected_idle=starred_icon_selected, selected=True)

                    # Settings Icons
                    hbox: 
                        style "option_icons"

                        # Gear Icon
                        use draft_tool_icon(gear_icon, style="gear_icon", tooltip="Settings", settings=True)

# Draft Tools Styles 

# Toolbar Styles 
style toolbar is clipped
style toolbar: 
    xsize draft_toolbar_width
    ysize draft_toolbar_height

style settings_bar is toolbar: 
    ysize draft_settings_bar_height 
    yalign 1.0

style toolbar_frame is clipped
style toolbar_frame: 

    xysize(draft_toolbar_content_width, draft_toolbar_content_height)
    padding (0, 0, 0, 0)
    xalign 0.5
    yalign 0.5
    background None

style settings_bar_frame is toolbar_frame
style settings_bar_frame: 

    xysize(draft_settings_bar_content_width, draft_settings_bar_content_height)

# Toolbar Icon Tuples
style toolbar_icon_tuple: 
    ysize 20
    spacing 10
    xfit True
    yalign 0.5

style mode_switch_icons is toolbar_icon_tuple

style misc_icons is toolbar_icon_tuple
style misc_icons: 
    # Edit Icon (18) + Spacing (10) + Read Icon (30) + Gap Between Tuple [mode_switch_icons & misc_icons] (80)
    xpos (18 + 10 + 30 + 80)

style open_files_icons is toolbar_icon_tuple
style open_files_icons: 
    xalign 1.0

# Setting Icons Tuples
style settings_icon_tuple: 
    ysize 30
    spacing 10 
    xfit True 
    yalign 0.5

style save_icons is settings_icon_tuple
style save_icons: 
    ysize 20

style star_icons is settings_icon_tuple
style star_icons: 

    ysize 22
    # Save Mode Icon (80) + Spacing (10) + Save Status Icon (20) + Gap Between Tuple [save_icons & star_icons] (40)
    xpos (80 + 10 + 20 + 40)

style option_icons is settings_icon_tuple
style option_icons: 
    xalign 1.0

## Draft Tools Icon Template ###################################################
## 
## A screen that displays Draft App Tool Icons as a button with hover events
##
## Note: Some icons will gain functionality in the official game.
## But they do nothing in the Demo. 

screen draft_tool_icon(idle="#C8C8C8", style="toolbar_icon", tooltip=None, settings=False, text=None, selected_idle=None, selected=None):
         
    if text: 
        textbutton _(text): 

            background idle

            style style

            text_color gui.interface_text_color
            text_size 14
            text_xalign 0.5

            hovered SetVariable("ms._tooltip_style_override", "draft_tooltip_icon")
            unhovered SetVariable("ms._tooltip_style_override", None)

            action NullAction() 

            if tooltip: 

                tooltip tooltip

    else: 

        imagebutton: 
            idle idle

            if selected_idle: 
                
                selected_idle selected_idle

                if selected: 
                    selected selected

                else: 
                    selected False

            style style

            hovered SetVariable("ms._tooltip_style_override", "draft_tooltip_icon")
            unhovered SetVariable("ms._tooltip_style_override", None)

            action NullAction()

            if tooltip: 

                tooltip tooltip

## Draft Tool Icon Styles 

# Toolbar Icons 
style toolbar_icon: 
    xsize 22
    ysize 20

style edit_icon is toolbar_icon
style edit_icon: 
    xsize 15

style read_icon is toolbar_icon
style read_icon:
    xsize 38

style cp_icon is toolbar_icon
style cp_icon:
    xsize 18

style cut_icon is toolbar_icon

style mic_icon is toolbar_icon
style mic_icon: 
    xsize 11

style print_icon is toolbar_icon

style share_icon is toolbar_icon

style more_icon is toolbar_icon
style more_icon: 
    xsize 20

style folder_icon is toolbar_icon

style file_icon is toolbar_icon
style file_icon: 
    xsize 120

# Settings Icons 
style settings_icon: 
    xsize 20
    ysize 20

style save_mode_icon is settings_icon
style save_mode_icon: 
    xsize 80

style save_status_icon is settings_icon

style starred_icon is settings_icon
style starred_icon: 
    xysize(22, 22)

style gear_icon is settings_icon
style gear_icon: 
    xysize(30, 30)

################################################################################
## Special Game Mode screens
################################################################################

## Bedroom Screen ##############################################################
## 
## Interactable Background / Scene for Prep Phase Game Mode

## Roll forward supported version of bedroom (use for phases)
screen bedroom_live(click_map={}): 

    roll_forward True 

    tag game 

    use bedroom(click_map=click_map)

screen bedroom(click_map={}): 
    
    tag game 

    fixed:
        style "bedroom"

        # Walls - Backdrop
        add bedroom_backdrop:
            xysize(config.screen_width, config.screen_height)

        # Bookshelf
        use bedroom_bookshelf(click_map)

        # Wardrobe - Closet Click

        if "closet" in click_map:
            $ closet_script = click_map["closet"]
        else: 
            $ closet_script = None 

        use bedroom_interactable(
            sprite=bedroom_wardrobe, tooltip="Wardrobe", 
            xsize=294, ysize=470, xpos=114, ypos=62, 
            script=closet_script, 
            closet_prep=True
        )

        # Desk + Items
        use bedroom_desk(click_map)

        # Wall Shelf 
        fixed: 

            style "bedroom_wall_shelf"

            add bedroom_wall_shelf: 
                xysize(bedroom_wall_shelf_width, bedroom_wall_shelf_height)

        # Chair
        fixed: 

            style "bedroom_chair"

            add bedroom_chair:
                xysize(bedroom_chair_width, bedroom_chair_height)

        # Bed - Bed Click & Night Bed Click
        if "bed" in click_map:
            $ bed_script = click_map["bed"]
        elif "night_bed" in click_map: 
            $ bed_script = click_map["night_bed"]
        else:
            $ bed_script = None

        use bedroom_interactable(
            sprite=bedroom_bed, tooltip="Bed", 
            xsize=964, ysize=160, 
            xpos=88, ypos=config.screen_height, yanchor=1.0, 
            script=bed_script
        )

# Bedroom Styles 

# Backdrop 
style bedroom is full_screen

# Chair 
style bedroom_chair: 

    xysize(bedroom_chair_width, bedroom_chair_height)
    # Horizontal Positioning
    xpos 600
    # Vertical Positioning
    ypos 283

# Wall Shelf
style bedroom_wall_shelf: 

    xysize(bedroom_wall_shelf_width, bedroom_wall_shelf_height)
    # Horizontal Positioning
    xpos 770
    # Vertical Positioning
    ypos 114

## Bedroom Bookshelf ###########################################################
## This screen renders the bookshelf in the bedroom 
## There's a lot of layers which is why it was separated from bedroom
## so it's easier to read

screen bedroom_bookshelf(click_map={}): 

    fixed: 
        style "bedroom_bookshelf_assemble"

        # Bookshelf Skeleton 
        fixed: 
            style "bedroom_bookshelf_body"

            add bedroom_bookshelf_base: 
                xysize(bookshelf_body_width, bookshelf_body_height)

        # Bookshelf Drawers 
        fixed: 
            style "bedroom_bookshelf_drawers"

            add ms.bedroom_bookshelf_drawers: 
                xysize(bookshelf_drawer_width, bookshelf_drawer_height)

        # Suitcase 
        fixed: 
            style "bedroom_suitcase"

            add bedroom_suitcase: 
                xysize(suitcase_width, suitcase_height)

        # Camera
        fixed: 
            style "bedroom_camera"

            add bedroom_camera: 
                xysize(hand_camera_width, hand_camera_height)

        # Globe 
        fixed: 
            style "bedroom_globe"

            add bedroom_globe: 
                xysize(globe_width, globe_height)

        # Fox Plush 
        fixed: 
            style "bedroom_plush"

            add bedroom_fox_plush: 
                xysize(fox_plush_width, fox_plush_height)

        # Book Stack
        fixed: 
            style "bedroom_book_stack"

            add bedroom_book_stack: 
                xysize(book_stack_width, book_stack_height)

        # Medical Paper - Night Medical Paper Click
        if ms.sprite_status["bedroom_medical_paper"]: 

            if "night_medical_paper" in click_map: 
                $ medical_paper_script = click_map["night_medical_paper"]
                $ medical_paper_interact = Function(show_app, "medical_paper")
            else:
                $ medical_paper_script = None
                $ medical_paper_interact = None

            use bedroom_interactable(
                sprite=bedroom_medical_paper, tooltip="Medical Paper", 
                xsize=63, ysize=22, 
                xpos=medical_paper_x, ypos=medical_paper_y,                    
                script=medical_paper_script, 
                interact=medical_paper_interact
            )

        # Top Shelf (Row of Books)
        fixed: 
            style "bedroom_top_bookshelf"

            add bedroom_bookshelf_top_shelf:
                xysize(top_bookshelf_width, top_bookshelf_height)

        # Bookshelf Side to cover shelf 
        fixed: 
            style "bedroom_bookshelf_side"

            add bedroom_bookshelf_side: 
                xysize(bookshelf_side_width, bookshelf_side_height)

# Bedroom Bookshelf Styles

# Bookshelf Assemble 
style bedroom_bookshelf_assemble: 

    xysize(bookshelf_assemble_width, bookshelf_assemble_height)
    # Horizontal Positioning
    xpos bookshelf_assemble_x
    # Vertical Positioning
    ypos bookshelf_assemble_y

# Bookshelf Base
style bedroom_bookshelf_body: 
    xysize(bookshelf_body_width, bookshelf_body_height)
    # Vertical Positioning 
    ypos bookshelf_body_y

# Bookshelf Drawers
style bedroom_bookshelf_drawers: 
    xysize(bookshelf_drawer_width, bookshelf_drawer_height)
    # Horizontal Positioning 
    xpos bookshelf_drawer_x
    # Vertical Positioning 
    ypos bookshelf_drawer_y

# Suitcase
style bedroom_suitcase: 
    xysize(suitcase_width, suitcase_height)
    # Horizontal Positioning 
    xpos suitcase_x

# Camera
style bedroom_camera: 
    xysize(hand_camera_width, hand_camera_height)
    # Horizontal Positioning 
    xpos hand_camera_x 
    # Vertical Positioning 
    ypos hand_camera_y 

# Globe 
style bedroom_globe: 
    xysize(globe_width, globe_height)
    # Horizontal Positioning 
    xpos globe_x 
    # Vertical Positioning 
    ypos globe_y 

# Fox Plush
style bedroom_plush: 
    xysize(fox_plush_width, fox_plush_height)
    # Horizontal Positioning 
    xpos fox_plush_x 
    # Vertical Positioning 
    ypos fox_plush_y 

# Book Stack
style bedroom_book_stack: 
    xysize(book_stack_width, book_stack_height)
    # Horizontal Positioning 
    xpos book_stack_x
    # Vertical Positioning 
    ypos book_stack_y

# Top Shelf 
style bedroom_top_bookshelf: 
    xysize(top_bookshelf_width, top_bookshelf_height)
    # Vertical Positioning 
    ypos top_bookshelf_y

# Bookshelf Side 
style bedroom_bookshelf_side: 
    xysize(bookshelf_side_width, bookshelf_side_height)
    # Vertical Positioning 
    ypos bookshelf_side_y

## Bedroom Desk ################################################################
## This screen renders the desk in the bedroom 
## There's a lot of layers which is why it was separated from bedroom
## so it's easier to read

screen bedroom_desk(click_map={}): 

    fixed:
        style "bedroom_desk_setup"

        # Table - Night Table Click 
        $ table_id = "table_sprite"
        if "night_table" in click_map: 
            $ table_script = click_map["night_table"]

            if not ms.sprite_status["key_on_table"]: 
                $ ms.table_click_stage = "key"
                $ table_interact = Function(show_sprite, "key_on_table")
            elif not ms.sprite_status["wallet_on_table"]: 
                $ ms.table_click_stage = "wallet"
                $ table_interact = Function(show_sprite, "wallet_on_table")
            elif not ms.sprite_status["laptop_on_table"]: 
                $ ms.table_click_stage = "laptop"
                $ table_interact = Function(show_sprite, "laptop_on_table")
            else: 
                $ ms.table_click_stage = "done"
                $ table_interact = None
                
        else: 
            $ table_script = None
            $ table_interact = None

        use bedroom_interactable(
            sprite=bedroom_table_base, tooltip="Table",
            xsize=546, ysize=266,                 
            xpos=0.0, ypos=bedroom_table_y,            
            script=table_script,
            interact=table_interact
        )

        # Monitor - Night Monitor Click
        if "night_monitor" in click_map: 
            $ monitor_script = click_map["night_monitor"] 
            $ monitor_interact = Function(show_app, "computer_ui_mini")
        else: 
            $ monitor_script = None 
            $ monitor_interact = None 

        use bedroom_interactable(
            sprite=bedroom_monitor_body, tooltip="Monitor", 
            xsize=231, ysize=196,                 
            xpos=bedroom_monitor_body_x, ypos=bedroom_monitor_body_y,
            script=monitor_script, interact=monitor_interact,
            ui_script=True,
        )

        # Monitor Screen 
        fixed: 
            style "bedroom_monitor_screen"

            add bedroom_laptop_screen: 
                xysize(bedroom_monitor_screen_width, bedroom_monitor_screen_height)

        if ms._in_prep_phase and ms.wallet_on_person: 
            $ ms.sprite_status["wallet_on_table"] = False

        # Wallet - Wallet Click
        if ms.sprite_status["wallet_on_table"]:

            if "wallet" in click_map:
                $ wallet_script = click_map["wallet"]
            else: 
                $ wallet_script = None

            use bedroom_interactable(
                sprite=bedroom_wallet, tooltip="Wallet", 
                xsize=37, ysize=19, 
                xpos=bedroom_wallet_x, ypos=bedroom_wallet_y, 
                script=wallet_script
            )

        if not ms._in_wrap_phase and ms.ready_to_leave: 
            $ ms.sprite_status["key_on_table"] = False 

        # Key - Key Click
        if ms.sprite_status["key_on_table"]: 
            if "key" in click_map:
                $ key_script = click_map["key"]
            else: 
                $ key_script = None

            use bedroom_interactable(
                sprite=bedroom_key, tooltip="Key", 
                xsize=14, ysize=16, 
                xpos=bedroom_key_x, ypos=bedroom_key_y, 
                script=key_script
            )

        if ms._in_prep_phase and ms.laptop_clicked: 
            $ ms.sprite_status["laptop_on_table"] = False

        # Laptop - Laptop Click
        if ms.sprite_status["laptop_on_table"]:
            if "laptop" in click_map:
                $ laptop_script = click_map["laptop"]
                $ laptop_interact = SetVariable("ms.laptop_clicked", True)
            else: 
                $ laptop_script = None
                $ laptop_interact = None
            
            use bedroom_interactable(
                sprite=bedroom_laptop_body, tooltip="Laptop",
                xsize=142, ysize=102, 
                xpos=bedroom_laptop_body_x, ypos=bedroom_laptop_body_y,  
                script=laptop_script, interact=laptop_interact
            )

            fixed: 
                style "bedroom_laptop_screen"

                add bedroom_laptop_screen: 
                    xysize(bedroom_laptop_screen_width, bedroom_laptop_screen_height)

# Bedroom Desk Styles 

# Desk Setup 
style bedroom_desk_setup: 

    xysize(desk_setup_width, desk_setup_height)
    # Horizontal Positioning
    xpos desk_setup_x
    # Vertical Positioning
    ypos desk_setup_y

# Laptop Screen 
style bedroom_laptop_screen: 
    xysize(bedroom_laptop_screen_width, bedroom_laptop_screen_height)
    # Horizontal Positioning
    xpos bedroom_laptop_screen_x
    # Vertical Positioning
    ypos bedroom_laptop_screen_y

# Monitor Screen 
style bedroom_monitor_screen: 
    xysize(bedroom_monitor_screen_width, bedroom_monitor_screen_height)
    # Horizontal Positioning
    xpos bedroom_monitor_screen_x
    # Vertical Positioning
    ypos bedroom_monitor_screen_y

## Bedroom Interactable Template ###############################################
##
## A screen template for interactable objects in the bedroom scene.

screen bedroom_interactable(sprite, tooltip, xsize, ysize, xpos=0, ypos=0, hover_sprite=None, xanchor=0.0, yanchor=0.0, xalign=0.0, yalign=0.0, script=None, interact=None, closet_prep=False, ui_script=False, interact_only=False):
    
    $ action = None

    if script: 

        if closet_prep: 
            $ call_script = "call_closet_script"
        elif ui_script: 
            $ call_script = "call_ui_script"
        else:
            if ms._in_wrap_phase: 
                $ call_script = "call_wrap_script"

            else: 
                $ call_script = "call_prep_script"

        if interact:

            $ action = Return((interact, call_script, script))

            # $ action = (interact, Function(call_script, script))

        else: 

            # $ action = (Function(call_script, script))
            $ action = Return((None, call_script, script))
    
    if interact_only and interact: 

        # $ action = (interact)
        $ action = Return((interact, None, None))

        $ insensitive = ""
    else: 

        $ insensitive = script is None

    if ms._in_wrap_phase: 
        
        $ insensitive = insensitive or button_disabled("wrap_busy")

        if tooltip in valid_button_ids["wrap_busy"]: 
            $ insensitive = insensitive or button_disabled(tooltip)
    else: 
        $ insensitive = insensitive or button_disabled("prep_busy")

        if tooltip in valid_button_ids["prep_busy"]: 
            $ insensitive = insensitive or button_disabled(tooltip)

    imagebutton: 

        idle sprite 

        if hover_sprite: 

            hover hover_sprite

        hovered SetVariable("ms._tooltip_style_override", "bedroom_tooltip")
        unhovered SetVariable("ms._tooltip_style_override", None)

        xysize(xsize, ysize)

        if xalign != 0.0: 
            # Vertical Align 
            xalign xalign
        else: 

            # Horizontal Positioning Anchor
            xanchor xanchor

            # Horizontal Positioning
            xpos xpos

        if yalign != 0.0: 
            # Vertical Align 
            yalign yalign 
        else: 

            # Vertical Positioning Anchor
            yanchor yanchor

            # Vertical Positioning
            ypos ypos

        tooltip tooltip

        if insensitive:
            sensitive False 

        if action is None:

            action NullAction()

        else:  
            action action 

screen medical_paper(page="1", doc="appointment"): 

    modal True 

    $ interact = Function(hide_app, "medical_paper")

    $ name = "ombra_hospital_"
    $ name += doc + "_page_"
    $ name += page 

    use bedroom_interactable(
        sprite=name, tooltip="Click to Close",
        xsize=510, ysize=660, 
        xalign=0.5, yalign=0.5,
        interact_only=True, interact=interact
    )

## Wardrobe Panel ##############################################################
##
##
## Panel Screen for Closet Click in Bedroom Prep Phase 

## Roll forward supported version of wardrobe_panel (use for phases)
screen wardrobe_panel_live(click_map={}): 

    roll_forward True 

    modal True 

    use wardrobe_panel(click_map=click_map)

screen wardrobe_panel(click_map={}): 

    modal True 

    $ dress_shirt_script = click_map["dress_shirt"] if "dress_shirt" in click_map else None
    $ turtle_neck_script = click_map["turtle_neck"] if "turtle_neck" in click_map else None
    $ cargo_pants_script = click_map["cargo_pants"] if "cargo_pants" in click_map else None 
    $ dress_jeans_script = click_map["dress_jeans"] if "dress_jeans" in click_map else None

    frame: 
        style "wardrobe_panel_frame"

        # Background 
        add "#C8C8C8":
            xysize(wardrobe_panel_width, wardrobe_panel_height)

        grid 2 2: 

            style "wardrobe_panel_grid"

            ## First Row (Tops)

            ## Top Option 1 - Dress Shirt (Semiformal)
            use wardrobe_item(
                sprite_name="dress_shirt", top=True, 
                script=dress_shirt_script
            )

            ## Top Option 2 - Turtle Neck (Contour)
            use wardrobe_item(
                sprite_name="thin_turtle_neck", top=True, 
                script=turtle_neck_script
            )

            ## Second Row (Bottoms)

            ## Bottom Option 1 - Cargo Pants (Many Pockets)
            use wardrobe_item(
                sprite_name="lightweight_cargo_pants", top=False, 
                script=cargo_pants_script
            )

            ## Bottom Option 2 - Dress Jeans (Heavy Pants)
            use wardrobe_item(
                sprite_name="dress_jeans", top=False, 
                script=dress_jeans_script
            )

        if "dressed" in click_map:
            $ script = click_map["dressed"]
            $ call_script = "call_prep_script"
            $ interact = [SetVariable("ms.closet_clicked", True), Function(close_wardrobe)]
            # $ action = (interact, Function(call_script, script))
            $ action = Return((interact, call_script, script))

        ## Done Button
        textbutton "Dressed":
            style "wardrobe_panel_dressed_button"

            sensitive (ms.top_selected and ms.bottom_selected)

            if button_disabled("closet_busy"): 
                action NullAction()
                
            else:
                if "dressed" in click_map:

                    action action

# Wardrobe Panel Styles 

# Wardrobe Panel Container 
style wardrobe_panel_frame is clipped
style wardrobe_panel_frame: 
    xysize(wardrobe_panel_width, wardrobe_panel_height)
    # Center Horizontally
    xalign 0.5
    yalign 0.15
    background None

# Wardrobe Panel Grid 
style wardrobe_panel_grid: 
    xysize(wardrobe_grid_w, wardrobe_grid_h)
    # Center Horizontally
    xalign 0.5
    yalign 0.2
    xspacing wardrobe_panel_spacing
    yspacing -(wardrobe_panel_spacing * 2)

# Wradrobe Panel Dressed Button
style wardrobe_panel_dressed_button: 
    # Push to bottom
    yalign 1.0

## Wardrobe Item #############################################################
##
## A screen that displays the wardrobe clothing sprite as cell with an interactable
## button through clothing_sprite

screen wardrobe_item(sprite_name, script, top=True): 

    # Grab sprite image definitions
    $ idle = getattr(store, sprite_name)
    # $ hover = getattr(store, sprite_name + "_hover")
    # $ selected = getattr(store, sprite_name + "_selected")

    fixed: 

        if top: 
            style "wardrobe_panel_cell_t" 
        
        else: 
            style "wardrobe_panel_cell_b"

        use clothing_sprite( 
            sprite_name=sprite_name, top=top,
            idle=idle, hover="#000", selected="#C8C8C8",
            script=script, tooltip=tooltip_content[sprite_name]
        )

# Wardrobe Item Styles 

# Wardrobe Cell 
style wardrobe_panel_cell: 
    xsize wardrobe_cell_w

# Bottoms Cell
style wardrobe_panel_cell_b is wardrobe_panel_cell
style wardrobe_panel_cell_b: 
    ysize wardrobe_cell_h_bottom 

# Tops Cell
style wardrobe_panel_cell_t is wardrobe_panel_cell
style wardrobe_panel_cell_t: 
    ysize wardrobe_cell_h_top

## Clothing Sprite #############################################################
##
## A screen that displays the wardrobe clothing sprite as a button for the player 
## to click on in the bedroom scene.

screen clothing_sprite(sprite_name, idle, hover, selected, script, top=True, tooltip=None):

    $ category, flag = get_clothing_info(sprite_name)

    if script:
        $ other_flags = get_same_category_flags(sprite_name)
        $ disable_flags = [SetVariable(f, False) for f in other_flags]
        $ flag_selected = SetVariable(flag, True)
        $ selected_category = SetVariable("ms." + category + "_selected", True)
        $ interact = [*disable_flags, flag_selected, selected_category]
        $ call_script = "call_closet_script"
        $ action = Return((interact, call_script, script))
        

    imagebutton: 
        idle idle
        hover hover
        selected_idle selected

        xsize wardrobe_cell_w

        if top: 
            ysize wardrobe_cell_h_top
        else: 
            ysize wardrobe_cell_h_bottom

        selected eval(flag)

        hovered SetVariable("ms._tooltip_style_override", "wardrobe_select")
        unhovered SetVariable("ms._tooltip_style_override", None)

        if tooltip:
            tooltip tooltip
        
        if script is None: 
            sensitive False

        if button_disabled("closet_busy"):

            action NullAction()
        else:

            if script: 

                action action

## Lounge - Looking In Screen ##################################################
## 
## Interactable Background / Scene for Lounge Arrival 

screen lounge_look(click_map={}): 

    tag game 

    fixed: 

        style "lounge_look"

        add lounge_look_backdrop: 
            xysize(config.screen_width, config.screen_height)

        # Kitchen Door 
        fixed: 
            
            style "lounge_look_door"

            add lounge_look_door: 
                xysize(lounge_look_door_width, lounge_look_door_height)

        # Top Wall Shelf
        fixed: 

            style "lounge_look_top_shelf"

            add lounge_look_top_shelf: 
                xysize(lounge_look_top_shelf_width, lounge_look_top_shelf_height)

        # Bottom Wall Shelf
        fixed: 

            style "lounge_look_bot_shelf"

            add lounge_look_bottom_shelf: 
                xysize(lounge_look_bottom_shelf_width, lounge_look_bottom_shelf_height)

        # Counter Assemble 
        fixed:

            style "lounge_look_counter_assemble"

            add lounge_look_counter_assemble: 
                xysize(lounge_look_counter_width, lounge_look_counter_height) 

        $ table_interact = SetVariable("ms.seated_in_lounge", True)

        use lounge_click(
            sprite=lounge_look_table_set, 
            xsize=579, ysize=348, 
            xpos=338, yalign=1.0, 
            tooltip="Sit Down", 
            interact=table_interact
        )
        

# Lounge - Looking In Styles 

style lounge_look is full_screen

style lounge_look_door: 
    xysize(lounge_look_door_width, lounge_look_door_height)
    xpos 687 
    ypos 138 

style lounge_look_bot_shelf: 
    xysize(lounge_look_bottom_shelf_width, lounge_look_bottom_shelf_height)
    xpos lounge_look_shelf_x
    ypos 157

style lounge_look_top_shelf: 
    xysize(lounge_look_top_shelf_width, lounge_look_top_shelf_height)
    xpos lounge_look_shelf_x
    ypos 67


style lounge_look_counter_assemble: 
    xysize(lounge_look_counter_width, lounge_look_counter_height) 
    yalign 1.0 
    xpos 39

## Lounge - Seating Down Screen ################################################
##
## Interactable Background / Scene

screen lounge_sit(click_map={}): 

    tag game 

    fixed: 

        style "lounge_sit"

        add lounge_sit_backdrop: 
            xysize(config.screen_width, config.screen_height)

        ## Wind Chime & Door Assemble 
        fixed:

            style "lounge_sit_chime_door"

            add ms.lounge_sit_chime_door: 
                xysize(chime_door_width, chime_door_height)

        ## Silhouette By Door
        if ms.sprite_status["lounge_sit_silhouette_by_door"]:
            
            fixed: 

                style "silhouette_by_door"

                add silhouette_by_door: 
                    xysize(silhouette_by_door_width, silhouette_by_door_height)

        ## Windows
        fixed:  

            fixed: 

                style "lounge_sit_window_1"

                add lounge_sit_window_1: 
                    xysize(lounge_sit_window_1_width, lounge_sit_window_1_width_height)
            
            fixed: 

                style "lounge_sit_window_2"

                add lounge_sit_window_2: 
                    xysize(lounge_sit_window_2_width, lounge_sit_window_2_width_height)

        ## Lounge Table 
        fixed: 

            style "lounge_sit_table_assemble"

            # Front Chair 
            fixed: 

                style "lounge_sit_front_chair"

                add lounge_sit_front_chair: 
                    xysize(lounge_sit_front_chair_width, lounge_sit_front_chair_height)

            # Left Chair 
            fixed: 
                style "lounge_sit_left_chair"

                add lounge_sit_left_chair: 
                    xysize(lounge_sit_left_chair_width, lounge_sit_left_chair_height)

            # Right Chair 
            fixed: 
                style "lounge_sit_right_chair"

                add lounge_sit_right_chair: 
                    xysize(lounge_sit_right_chair_width, lounge_sit_right_chair_height)

            # Table 
            fixed: 
                style "lounge_sit_table"

                add lounge_sit_table: 
                    xysize(lounge_sit_table_width, lounge_sit_table_height)

        ## Drink Sprites
        fixed: 
            
            # Mephisto's Drink
            if ms.sprite_status["lounge_sit_drink_m"]:

                fixed:

                    style "lounge_sit_drink_m"

                    add drink_m1: 
                        xysize(drink_m_width, drink_m_height)

            # Player Character's Drink 
            if ms.sprite_status["lounge_sit_drink_p"]:
                
                fixed: 

                    style "lounge_sit_drink_p"

                    add drink_p1: 
                        xysize(drink_p_width, drink_p_height)

        ## Laptop Sprite 
        $ laptop_interact = Function(show_app, "computer_ui_mini")

        use lounge_click(
            sprite=lounge_sit_laptop_body,
            xsize=222, ysize=161,
            xpos=570, ypos=492, 
            tooltip="Laptop",
            interact=laptop_interact
        )

        ## Laptop Screen 
        fixed: 

            style "lounge_laptop_screen"
        
            add lounge_sit_laptop_screen: 
                xysize(lounge_laptop_screen_width, lounge_laptop_screen_height)

# Lounge - Seating Down Styles 
        
style lounge_sit is full_screen

style lounge_sit_chime_door: 

    xysize(chime_door_width, chime_door_height)
    xpos 167

style silhouette_by_door:
    xysize(silhouette_by_door_width, silhouette_by_door_height)
    xpos 360
    ypos 260

style lounge_sit_window_1: 

    xysize(lounge_sit_window_1_width, lounge_sit_window_1_width_height)
    xpos 564
    ypos lounge_sit_window_y 

style lounge_sit_window_2: 

    xysize(lounge_sit_window_2_width, lounge_sit_window_2_width_height)
    xalign 1.0 
    ypos lounge_sit_window_y

style lounge_sit_table_assemble: 
    xysize(lounge_sit_table_assemble_width, lounge_sit_table_assemble_height)
    xpos lounge_sit_table_assemble_x
    yalign 1.0 

style lounge_sit_front_chair is lounge_sit_table_assemble
style lounge_sit_front_chair: 
    xysize(lounge_sit_front_chair_width, lounge_sit_front_chair_height)
    xpos lounge_sit_front_chair_x

style lounge_sit_left_chair is lounge_sit_table_assemble
style lounge_sit_left_chair: 
    xysize(lounge_sit_left_chair_width, lounge_sit_left_chair_height)
    xalign 0.0

style lounge_sit_right_chair is lounge_sit_table_assemble
style lounge_sit_right_chair: 
    xysize(lounge_sit_right_chair_width, lounge_sit_right_chair_height)
    xpos lounge_sit_right_chair_x 

style lounge_sit_table is lounge_sit_table_assemble
style lounge_sit_table: 
    xysize(lounge_sit_table_width, lounge_sit_table_height)
    xpos lounge_sit_table_x

style lounge_sit_drink_m: 
    xysize(drink_m_width, drink_m_height)
    xpos 500
    ypos 519

style lounge_sit_drink_p:
    xysize(drink_p_width, drink_p_height)
    xpos 822
    ypos 552

style lounge_laptop_screen: 
    xysize(lounge_laptop_screen_width, lounge_laptop_screen_height)
    xpos 588
    ypos 508

## Lounge Click #############################################################
##
## A screen that displays an interactable component in Lounge Scenes: 
## Lounge - Looking In Scene
## Lounge - Seating Down Scene 

screen lounge_click(sprite, xsize, ysize, sprite_hover=None, xpos=0, ypos=0, xalign=None, yalign=None, xanchor=0.0, yanchor=0.0, tooltip=None, interact=None, script=None): 

    if interact: 

        if script: 

            $ action = (interact, script) 

        else: 
            $ action = interact

    else: 

        $ action = None 

    imagebutton: 

        idle sprite 

        if sprite_hover: 

            hover sprite_hover

        xysize(xsize, ysize)

        if xalign is not None:

            # Horizontal Aligment 
            xalign xalign 

        else: 
            # Horizontal Positioning Anchor
            xanchor xanchor

            # Horizontal Positioning
            xpos xpos

        if yalign is not None: 

            # Vertical Aligment 
            yalign yalign 

        else: 
            # Vertical Positioning Anchor
            yanchor yanchor

            # Vertical Positioning
            ypos ypos

        if button_disabled("lounge_busy"): 
            sensitive False

        if tooltip: 
            tooltip tooltip 

        if action is None: 
            
            action NullAction()
        
        else: 

            if action: 

                action action 

################################################################################
## Cosmetic Screens
################################################################################

## Computer UI - Lock screen ###################################################
##
## A screen that displays in-game date & in-game time a step before the 
## Computer UI (Main Screen) within game narrative. 

screen computer_ui_locked(): 

    tag cosmetic 

    $ content_width = 430
    $ content_height = 600
    $ date_time_container_width = 160
    $ profile_lock_container_width = 270 
    $ profile_lock_container_height = 270 
    $ profile_lock_inner_width = 160 
    $ profile_lock_inner_height = 160
    $ locked_icon_width = 30
    $ locked_icon_height = 35

    fixed: 

        style "computer_ui_locked"

        add "#797979"

        # Screen Content
        vbox: 

            style "computer_ui_locked_vbox"
            xysize(content_width, content_height)

            # Date & Time
            fixed:
                style "computer_lock_datetime_container"

                xysize(content_width, date_time_container_width)

                add "#C8C8C8": 
                    xysize(content_width, date_time_container_width)

                vbox: 
                    style "computer_lock_datetime_vbox"

                    text ms.abyss_date.strftime("%A, %B %d"): 
                        style "computer_lock_date"
                        
                    text ms.abyss_time: 
                        style "computer_lock_time"
                        

            # Profile & Lock
            fixed: 

                style "computer_ui_locked_profile_container"

                xysize(profile_lock_container_width, profile_lock_container_height)

                vbox: 

                    style "computer_ui_locked_profile_vbox"

                    xysize(profile_lock_container_width, profile_lock_container_height)

                    # Profile
                    vbox: 

                        style "computer_ui_locked_profile"

                        xysize(profile_lock_container_width, profile_lock_inner_height)

                        # Profile Pic
                        add abyss_stares_profile_pic:
                            xysize(profile_lock_inner_width, profile_lock_inner_height)
                            xalign 0.5
                            

                        text "[ms.player_name]":
                            style "computer_ui_locked_name"
                            
                    # Lock
                    add lock_icon_black: 
                        xysize(locked_icon_width, locked_icon_height)
                        xalign 0.5

# Computer UI Locked Styles

# Computer UI Lock Screen
style computer_ui_locked is full_screen: 
    clipping True

# Computer UI Lock Screen Main Content
style computer_ui_locked_vbox is clipped
style computer_ui_locked_vbox: 
    # Center Horizontally
    xalign 0.5
    # Spacing between Date-Time and Profile-Lock
    spacing 120
    # Top Padding 
    ypos 95

# Computer UI Lock Screen Date & Time Container 
style computer_lock_datetime_container is clipped
style computer_lock_datetime_vbox: 
    # Center
    xalign 0.5 
    yalign 0.5 
    spacing 10 # Spacing between Date & Time 

# Computer UI Lock Screen Text
style computer_lock_text: 
    color "#000"
    size 30
    xalign 0.5 

# Computer UI Lock Screen Date Text
style computer_lock_date is computer_lock_text

# Computer UI Lock Screen Time Text
style computer_lock_time is computer_lock_text

style computer_lock_time: 
    size 60

# Computer UI Lock Screen Profile Container
style computer_ui_locked_profile_container is clipped 

style computer_ui_locked_profile_container: 
    xalign 0.5 

# Computer UI Lock Screen Profile Inner Container 
style computer_ui_locked_profile_vbox is clipped

style computer_ui_locked_profile_vbox: 
    # Spacing between Profile & Lock 
    spacing 30

# Computer UI Lock Screen Profile
style computer_ui_locked_profile is clipped

style computer_ui_locked_profile: 
    # Spacing between Profile Pic and Player Name
    spacing 10 

# Computer UI Lock Screen Lock
style computer_ui_locked_name is computer_lock_text

################################################################################
## Additional screens
################################################################################


## Confirm screen ##############################################################
##
## The confirm screen is called when Ren'Py wants to ask the player a yes or no
## question.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## Ensure other screens do not get input while this screen is displayed.
    modal True

    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 30

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 100

                textbutton _("Yes") action yes_action
                textbutton _("No") action no_action

    ## Right-click and escape answer "no".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame([ "gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"
    color "#C8C8C8"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.text_properties("confirm_button")


## Skip indicator screen #######################################################
##
## The skip_indicator screen is displayed to indicate that skipping is in
## progress.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 6

            text _("Skipping")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## This transform is used to blink the arrows one after another.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size
    color gui.text_color

style skip_triangle:
    ## We have to use a font that has the BLACK RIGHT-POINTING SMALL TRIANGLE
    ## glyph in it.
    font "DejaVuSans.ttf"


## Notify screen ###############################################################
##
## The notify screen is used to show the player a message. (For example, when
## the game is quicksaved or a screenshot has been taken.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")
    color gui.text_color


## NVL screen ##################################################################
##
## This screen is used for NVL-mode dialogue and menus.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl

## NVL is used exclusively for Chat in this project. 
## Visually Hidden with nvl_dialogue kept for required Text object by Ren'Py

screen nvl(dialogue, items=None):


    window:
        style "nvl_window"
        background None
        

        has vbox: 
            spacing gui.nvl_spacing 

        use nvl_dialogue(dialogue) 

screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## This controls the maximum number of NVL-mode entries that can be displayed at
## once.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background None
    padding (0, 0, 0, 0)

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    color "#00000000"
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


## Bubble screen ###############################################################
##
## The bubble screen is used to display dialogue to the player when using speech
## bubbles. The bubble screen takes the same parameters as the say screen, must
## create a displayable with the id of "what", and can create displayables with
## the "namebox", "who", and "window" ids.
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## Mobile Variants
################################################################################

style pref_vbox:
    variant "medium"
    xsize 450

## Since a mouse may not be present, we replace the quick menu with a version
## that uses fewer and bigger buttons that are easier to touch.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        hbox:
            style "quick_menu"
            style_prefix "quick"

            textbutton _("Back") action Rollback()
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Menu") action ShowMenu()


style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 340

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 870

style pref_vbox:
    variant "small"
    xsize 400

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    top_margin 20 
    bottom_margin 20

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 600