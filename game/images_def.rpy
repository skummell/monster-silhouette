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

## This file contains image definitions for this project.
## Allowing for the images to remain neatly organized inside of the image/
## folder while also being easily replaced in code usage 

init offset = -2

################################################################################
## Backgrounds
################################################################################

define background_path = "images/background_assets/"

## Lounge - Looking In

define lounge_look_path = background_path + "lounge_looking_in/"

## Background 
define lounge_look_backdrop = lounge_look_path + "lounge_look_backdrop.png"

## Foreground
define lounge_look_door = lounge_look_path + "lounge_look_door.png"
define lounge_look_bottom_shelf = lounge_look_path + "lounge_look_bottom_shelf.png"
define lounge_look_top_shelf = lounge_look_path + "lounge_look_top_shelf.png"

## Counter Assembly 
define lounge_look_counter_assemble = lounge_look_path + "lounge_look_counter_assemble.png"

## Table Set
define lounge_look_table_set = lounge_look_path + "lounge_look_table_set.png"

## Lounge - Seating Down 

define lounge_sit_path = background_path + "lounge_seating_down/"

## Background 
define lounge_sit_backdrop = lounge_sit_path + "lounge_sit_backdrop.png"

## Foreground 
define lounge_sit_chime_door_static = lounge_sit_path + "lounge_sit_chime_door.png"

define lounge_sit_chime_door_anim_path = lounge_sit_path + "chime_door"
define lounge_sit_chime_door_animated = animated(lounge_sit_chime_door_anim_path, delay=0.2)

define lounge_sit_window_1 = lounge_sit_path + "lounge_sit_window_1.png"
define lounge_sit_window_2 = lounge_sit_path + "lounge_sit_window_2.png"

## Table Set 
define lounge_sit_front_chair = lounge_sit_path + "lounge_sit_front_chair.png"
define lounge_sit_left_chair = lounge_sit_path + "lounge_sit_left_chair.png"
define lounge_sit_right_chair = lounge_sit_path + "lounge_sit_right_chair.png"
define lounge_sit_table = lounge_sit_path + "lounge_sit_table.png"

## Laptop Sprite 
define lounge_sit_laptop_body = lounge_sit_path + "lounge_sit_laptop_body.png"
define lounge_sit_laptop_screen = lounge_sit_path + "lounge_sit_laptop_screen_off.png"

# Silhouette 
define silhouette_by_door = lounge_sit_path + "mephisto_silhouette_by_lounge_door.png"

## Bedroom 

define bedroom_path = background_path + "bedroom/"

## Background 
define bedroom_backdrop = bedroom_path + "bedroom_backdrop.png"

## Foreground 
define bedroom_bookshelf_base = bedroom_path + "bedroom_bookshelf_base.png"
define bedroom_wardrobe = bedroom_path + "bedroom_wardrobe.png"
define bedroom_table_base = bedroom_path + "bedroom_table_base.png"
define bedroom_wall_shelf = bedroom_path + "bedroom_wall_shelf.png"

## Bookshelf Content 
define bedroom_bookshelf_path = bedroom_path + "bookshelf_content/"

define bedroom_bookshelf_drawers_def = bedroom_bookshelf_path + "bedroom_bookshelf_drawers.png"
define bedroom_bookshelf_drawers_a = bedroom_bookshelf_path + "bedroom_bookshelf_drawers_var1.png"

define bedroom_suitcase = bedroom_bookshelf_path + "bedroom_suitcase.png"
define bedroom_camera = bedroom_bookshelf_path + "bedroom_camera.png"
define bedroom_globe = bedroom_bookshelf_path + "bedroom_globe.png"
define bedroom_fox_plush = bedroom_bookshelf_path + "bedroom_fox_plush.png"
define bedroom_book_stack = bedroom_bookshelf_path + "bedroom_book_stack.png"
define bedroom_medical_paper = bedroom_bookshelf_path + "bedroom_medical_paper.png"
define bedroom_bookshelf_top_shelf = bedroom_bookshelf_path + "bedroom_bookshelf_top_shelf.png"
define bedroom_bookshelf_side = bedroom_bookshelf_path + "bedroom_bookshelf_side.png"

## Desk Content
define bedroom_desk_path = bedroom_path + "desk_content/"

define bedroom_monitor_body = bedroom_desk_path + "bedroom_monitor_body.png"
define bedroom_monitor_screen = bedroom_desk_path + "bedroom_monitor_screen.png"
define bedroom_wallet = bedroom_desk_path + "bedroom_wallet.png"
define bedroom_key = bedroom_desk_path + "bedroom_key.png"
define bedroom_laptop_body = bedroom_desk_path + "bedroom_laptop_body.png"
define bedroom_laptop_screen = bedroom_desk_path + "bedroom_laptop_screen.png"

## Frontground 
define bedroom_chair = bedroom_path + "bedroom_chair.png"
define bedroom_bed = bedroom_path + "bedroom_bed.png"

################################################################################
## Computer UI 
################################################################################

define computer_ui_path = "gui/computer_ui/"

## Home Screen

define ui_home_screen_path = computer_ui_path + "home_screen/"

## Status Bar 
define status_bar_backdrop = ui_home_screen_path + "status_bar_backdrop.svg"

## Status Bar Icons
define ui_logo_icon = ui_home_screen_path + "ui_logo_icon.svg"
define battery_icon = ui_home_screen_path + "battery_icon.svg"
define wifi_icon = ui_home_screen_path + "wifi_icon.svg"
define spotlight_icon = ui_home_screen_path + "spotlight_icon.svg"

## Dock Icons 
define dock_icon_default = ui_home_screen_path + "dock_icon.svg"
define history_dock_icon = ui_home_screen_path + "history_dock_icon.svg"
define save_load_dock_icon = ui_home_screen_path + "save_load_dock_icon.svg"
define preferences_dock_icon = ui_home_screen_path + "preferences_dock_icon.svg"
define endings_dock_icon = ui_home_screen_path + "endings_dock_icon.svg"
define about_dock_icon = ui_home_screen_path + "about_dock_icon.svg"
define help_dock_icon = ui_home_screen_path + "help_dock_icon.svg"

## Power Off Icon 
define power_off_icon = ui_home_screen_path + "power_off_icon.svg"

## App Grid Icons 
define grid_slot = ui_home_screen_path + "grid_empty_slot.svg"
define profile_grid_icon = ui_home_screen_path + "profile_grid_icon.svg"
define chat_grid_icon = ui_home_screen_path + "chat_grid_icon.svg" 
define draft_grid_icon = ui_home_screen_path + "draft_grid_icon.svg" 

## Meta Screens

define meta_screen_path = computer_ui_path + "meta_screen/"

## Background 
define meta_screen_backdrop = meta_screen_path + "meta_screen_backdrop.svg"

## Foreground 
define meta_content_area = meta_screen_path + "meta_content_area.svg"
define meta_header_backdrop = meta_screen_path + "meta_header_backdrop.svg"

## Exit Button
define meta_exit_idle = meta_screen_path + "meta_exit_idle.svg"
define meta_exit_hover = meta_screen_path + "meta_exit_hover.svg"

define main_menu_bg = "gui/main_menu/starting_screen_no_logo.png"

## App Screens 

define app_screen_path = computer_ui_path + "app_screen/"

## Background 
define app_screen_backdrop = app_screen_path + "app_bg.svg"

## Foreground 
define app_content_area = app_screen_path + "app_main_content_bg.svg"
define app_header_backdrop = app_screen_path + "app_header_bg.svg"

## Buttons
define app_exit_idle = app_screen_path + "app_exit_idle.svg"
define app_exit_hover = app_screen_path + "app_exit_hover.svg"
define app_exit_insensitive = app_screen_path + "app_exit_insensitive.svg"

## Profile App 

define profile_app_path = app_screen_path + "profile_app/"

## Section Backgrounds 
define deadline_widget_backdrop = profile_app_path + "profile_app_deadline_widget_bg.svg"
define profile_info_backdrop = profile_app_path + "profile_app_info_backdrop.svg"
define stat_tracker_backdrop = profile_app_path + "stat_tracker_bg.svg"
define wallet_tracker_backdrop = profile_app_path + "wallet_tracker_bg.svg"
define wallet_tracker_map = profile_app_path + "wallet_tracker_map.svg"

## Profile App Icons 
define calendar_icon = profile_app_path + "calendar_icon.svg"
define rapport_icon = profile_app_path + "rapport_icon.svg"
define suspicion_icon = profile_app_path + "suspicion_icon.svg"
define wallet_tracker_spotter = profile_app_path + "wallet_tracker_spotter.svg"

## Chat App 

define chat_app_path = app_screen_path + "chat_app/"

## Section Backgrounds 
define chat_box_backdrop = chat_app_path + "chat_box_backdrop.svg"
define chat_box_header_backdrop = chat_app_path + "chat_box_header.svg"
define contact_panel_backdrop = chat_app_path + "contact_panel_backdrop.svg"
define contact_item_backdrop = chat_app_path + "contact_item_backdrop.svg"

## Additional Elements 
define chat_bubble_sent = chat_app_path + "chat_bubble_sent.svg"
define chat_bubble_received = chat_app_path + "chat_bubble_receive.svg"
define keyboard_bubble = chat_app_path + "keyboard_bubble.svg"
define status_offline_dot = chat_app_path + "status_offline.svg"
define status_online_dot = chat_app_path + "status_online.svg"

## Draft App 

define draft_app_path = app_screen_path + "draft_app/"

## Section Backgrounds
define draft_settings_bar_backdrop = draft_app_path + "draft_settings_bar_backdrop.svg"
define draft_toolbar_backdrop = draft_app_path + "draft_toolbar_backdrop.svg"

## Draft Icons
## Text Icon Backdrops
define file_icon_backdrop = draft_app_path + "file_icon_bg.svg"
define save_mode_icon_backdrop = draft_app_path + "save_mode_icon_bg.svg"
## Toolbar Icons
define edit_icon_idle = draft_app_path + "edit_icon_idle.svg"
define edit_icon_selected = draft_app_path + "edit_icon_selected.svg"
define read_icon_idle = draft_app_path + "read_icon_idle.svg"
define read_icon_selected = draft_app_path + "read_icon_selected.svg"
define cp_icon = draft_app_path + "cp_icon.svg"
define cut_icon = draft_app_path + "cut_icon.svg"
define mic_icon = draft_app_path + "mic_icon.svg"
define print_icon = draft_app_path + "print_icon.svg"
define share_icon = draft_app_path + "share_icon.svg"
define more_icon = draft_app_path + "more_icon.svg"
define folder_icon = draft_app_path + "folder_icon.svg"
## Settings Icons
define save_status_outdated_icon = draft_app_path + "save_status_outdated_icon.svg"
define save_status_load_icon = draft_app_path + "save_status_load_icon.svg"
define save_status_saved_icon = draft_app_path + "save_status_saved_icon.svg"
define starred_icon_idle = draft_app_path + "starred_icon_idle.svg"
define starred_icon_selected = draft_app_path + "starred_icon_selected.svg"
define gear_icon = draft_app_path + "gear_icon.svg"

## Reusable Icons 

define ui_icons_path = computer_ui_path + "icons/"

# Lock Icon
define lock_icon = ui_icons_path + "lock_icon.svg"
define lock_icon_black = ui_icons_path + "lock_icon_black.svg"

# Auto Scroll Icons 
define up_icon_idle = ui_icons_path + "up_icon_idle.svg"
define up_icon_hover = ui_icons_path + "up_icon_hover.svg"
define down_icon_idle = ui_icons_path + "down_icon_idle.svg"
define down_icon_hover = ui_icons_path + "down_icon_hover.svg"

# Hint Icon 
define hint_icon_idle = ui_icons_path + "hint_icon_idle.svg"
define hint_icon_hover = ui_icons_path + "hint_icon_hover.svg"

# Profile Pics
define abyss_stares_profile_pic = ui_icons_path + "abyss_stares_profile_pic.svg"
define and_profile_pic = ui_icons_path + "and_profile_pic.svg"
define at_you_profile_pic = ui_icons_path + "at_you_profile_pic.svg"
define golden_manager_profile_pic = ui_icons_path + "golden_manager_profile_pic.svg"
define stare_into_profile_pic = ui_icons_path + "stare_into_profile_pic.svg"

################################################################################
## Main Menu
################################################################################

define main_menu_path = "gui/main_menu/"

# Background
define main_menu_bg_anim_path = main_menu_path + "starting_screen"
image main_menu_bg_anim = dynamic_animation(path=main_menu_bg_anim_path, delay=0.3)

# Logo 
define logo = main_menu_path + "monster_silhouette_logo.svg"

# Buttons 
define text_button_main_menu = main_menu_path + "text_button_main_menu_bg.svg"
define save_load_main_menu = main_menu_path + "save_load_main_menu_icon.svg"
define endings_main_menu = main_menu_path + "endings_main_menu_icon.svg"
define preferences_main_menu = main_menu_path + "preferences_main_menu_icon.svg"

################################################################################
## Dialogue & Choices
################################################################################

define dialogue_path = "gui/dialogue/"

# Backdrops
define dialogue_box = dialogue_path + "dialogue_box.svg"
define name_box = dialogue_path + "name_box.svg"
define chat_choices_backdrop = dialogue_path + "chat_choices_backdrop.svg"

# Dialogue Choice Buttons
define dialogue_choice = dialogue_path + "dialogue_choice.svg"
define dialogue_choice_hover = dialogue_path + "dialogue_choice_hover.svg"
define chat_dialogue_choice = dialogue_path + "chat_dialogue_option.svg"
define chat_dialogue_choice_hover = dialogue_path + "chat_dialogue_option_hover.svg"

# Input
define input_title = dialogue_path + "input_title.svg"
define input_box = dialogue_path + "input_box.svg" 

################################################################################
## Quick Menu
################################################################################

define quick_menu_path = "gui/quick_menu/"

# Computer UI Icon
define ui_icon = quick_menu_path + "ui_icon.svg"
define ui_icon_hover = quick_menu_path + "ui_icon_hover.svg"

# Auto & Back & Skip Icons
define back_qm_icon = quick_menu_path + "back_qm_icon.svg"
define back_qm_icon_hover = quick_menu_path + "back_qm_icon_hover.svg"
define back_qm_icon_insensitive = quick_menu_path + "back_qm_icon_insensitive.svg"

define skip_qm_icon = quick_menu_path + "skip_qm_icon.svg"
define skip_qm_icon_hover = quick_menu_path + "skip_qm_icon_hover.svg"
define skip_qm_icon_insensitive = quick_menu_path + "skip_qm_icon_insensitive.svg"
define skip_qm_icon_selected = quick_menu_path + "skip_qm_icon_selected.svg"

define auto_qm_icon = quick_menu_path + "auto_qm_icon.svg"
define auto_qm_icon_hover = quick_menu_path + "auto_qm_icon_hover.svg"
define auto_qm_icon_insensitive = quick_menu_path + "auto_qm_icon_insensitive.svg"
define auto_qm_icon_selected = quick_menu_path + "auto_qm_icon_selected.svg"

# History, Save & Preferences Icons
define history_qm_icon = quick_menu_path + "history_qm_icon.svg"
define history_qm_icon_hover = quick_menu_path + "history_qm_icon_hover.svg"
define save_load_qm_icon = quick_menu_path + "save_load_qm_icon.svg"
define save_load_qm_icon_hover = quick_menu_path + "save_load_qm_icon_hover.svg"
define preferences_qm_icon = quick_menu_path + "preferences_qm_icon.svg"
define preferences_qm_icon_hover = quick_menu_path + "preferences_qm_icon_hover.svg"

################################################################################
## Prop Sprites
################################################################################

define prop_path = "images/prop_assets/"

# Drinks 
define drink_m1 = prop_path + "drink_m1.png"
define drink_p1 = prop_path + "drink_p1.png"

# Medical Papers 
image ombra_hospital_appointment_page_1 = prop_path + "ombra_hospital_appointment_page_1.png"
define ombra_hospital_appointment_page_2 = prop_path + "ombra_hospital_appointment_page_2.png"

# Wooden Carvings 
define dog_carving = prop_path + "dog_carving.png"

################################################################################
## Clothing Sprites 
################################################################################

define clothing_sprite_path = "images/clothing_sprites/"

# Tops 
define dress_shirt = clothing_sprite_path + "dress_shirt.png"
define thin_turtle_neck = clothing_sprite_path + "thin_turtle_neck.png"

# Bottoms 
define lightweight_cargo_pants = clothing_sprite_path + "lightweight_cargo_pants.png"
define dress_jeans = clothing_sprite_path + "dress_jeans.png"

################################################################################
## Character Sprites
################################################################################

define char_sprite_path = "images/char_sprites/"

# Victor 
image victor_sprite default = char_sprite_path + "victor_default.png"
image victor_sprite smile = char_sprite_path + "victor_smile.png"
image victor_sprite confused = char_sprite_path + "victor_confused.png"
image victor_sprite laugh = char_sprite_path + "victor_laugh.png"
image victor_sprite worried = char_sprite_path + "victor_worry.png"

# Mephisto
image mephisto_sprite default = char_sprite_path + "mephisto_default.png" 
image mephisto_sprite grin = char_sprite_path + "mephisto_grin.png"
image mephisto_sprite serious = char_sprite_path + "mephisto_serious.png"  
image mephisto_sprite curious = char_sprite_path + "mephisto_curious.png" 
image mephisto_sprite eerie = char_sprite_path + "mephisto_eerie.png" 