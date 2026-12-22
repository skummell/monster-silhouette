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

## This file contains helper functions and classes for this project

################################################################################
## Initialization
################################################################################

init offset = -2

## Child Context Flag 
default ms._in_child_context = False

## Current Child Context Label flag
default ms._current_child_label = None 

################################################################################
## Helper Functions, Classes, and Python Init Variables
################################################################################

################################################################################
## Auto Scroll
##
##  Functions
##      _on_adj_ranged(adj)
##      scroll_top(adj_var)
##      scroll_bottom(adj_var)
##
##  Variables
##      adj
##

init python:

    def _on_adj_ranged(adj):
        adj.value = adj.range

    adj = ui.adjustment(ranged=_on_adj_ranged)

    def scroll_top(adj_var): 
        adj_var.change(0)

    def scroll_bottom(adj_var): 
        adj_var.change(adj_var.range)

################################################################################
## Script Routine
##
##  Functions
##      format_player_name(raw)
##      nvl_char(name, **kwargs)
##      send_chat(who, what)
##

init python: 
    # Format Player Name (First Letter Upper + Following Letters Lower)
    def format_player_name(raw): 
        raw = "".join(ch for ch in raw if ch.isalpha())
        if not raw: 
            return ""
        return raw[0].upper() + raw[1:].lower()

    # NVL Characters 
    def nvl_char(name, **kwargs): 
        # Transparent "#00000000" color to avoid it printing out on nvl_window
        return Character(name, color="#00000000", kind=nvl, **kwargs) 

    def send_chat(who, what): 
        who(what, interact=False)
        renpy.restart_interaction()

################################################################################
## By Frame Animation
## 
##  Classes 
##      _FrameAnimator
##          .__init__(self, images, delays, total_time, loop)
##          .__call__(self, trans, st, at)
##          .reset(self)
##
##  Functions
##      scan_frames(folder, prefix="frame_", extension=".png")
##      frame_anim(frames_or_folder, delay=1.0, loop=False, prefix="frame_", extension=".png")
##      animated(path, delay=1.0, loop=False, prefix="frame_", extension=".png")
##      dynamic_animation(path, delay=1.0, loop=False, prefix="frame_", extension=".png")
##      reset_animation(path)
##
##  Variables 
##      _animation_cache
##

init python:
    import os
    import re
    import time

    def scan_frames(folder, prefix="frame_", extension=".png"):
        """
        Auto-load frame_1.png, frame_2.png, ... from `folder`
        (path relative to the game/ directory).
        Returns the frame paths sorted by their numeric index.

        Handles both frame_1.png and frame_01.png.
        Raises IOError if the folder is missing or contains no matches.
        """
        base = renpy.config.gamedir
        folder_rel = folder.replace("\\", "/").strip("/")
        full = os.path.join(base, folder_rel)

        if not os.path.isdir(full):
            raise IOError("scan_frames: folder not found: %s" % full)

        pattern = re.compile(
            r"^" + re.escape(prefix) + r"(\d+)" + re.escape(extension) + r"$",
            re.IGNORECASE,
        )

        found = []
        for name in os.listdir(full):
            m = pattern.match(name)
            if m:
                found.append((int(m.group(1)), name))

        if not found:
            raise IOError(
                "scan_frames: no files matching '%s<N>%s' in %s"
                % (prefix, extension, full)
            )

        found.sort()  # sort by the captured integer, not by string
        return ["%s/%s" % (folder_rel, name) for _, name in found]

    ## Picklable class at the global scope
    class _FrameAnimator:
        def __init__(self, images, delays, total_time, loop):
            self.images = images
            self.delays = delays
            self.total_time = total_time
            self.loop = loop
            self.birth = None

        def __call__(self, trans, st, at):
            if renpy.predicting():
                trans.child = self.images[0]
                return 0.0

            if self.birth is None:
                self.birth = time.time()

            local_st = time.time() - self.birth
            t = (local_st % self.total_time) if self.loop else min(local_st, self.total_time - 0.001)

            # Find the current frame index
            elapsed = 0.0
            idx = len(self.images) - 1
            for i, d in enumerate(self.delays):
                if t < elapsed + d:
                    idx = i
                    break
                elapsed += d

            trans.child = self.images[idx]

            # Return time until next frame
            if self.loop or local_st < self.total_time:
                return max(0.016, (elapsed + self.delays[idx]) - local_st)
            return None

        def reset(self):
            self.birth = None

    ## Factory function
    def frame_anim(frames_or_folder, delay=1.0, loop=False, prefix="frame_", extension=".png"):
        if isinstance(frames_or_folder, str):
            frames = scan_frames(frames_or_folder, prefix=prefix, extension=extension)
        else:
            frames = list(frames_or_folder)

        if isinstance(delay, (int, float)):
            delays = [float(delay)] * len(frames)
        else:
            delays = [float(d) for d in delay]
            if len(delays) != len(frames):
                raise ValueError(f"Got {len(delays)} delays for {len(frames)} frames.")

        total_time = sum(delays)
        images = [renpy.display.im.Image(f) for f in frames]

        # Returns a Transform using the picklable class instance
        return Transform(function=_FrameAnimator(images, delays, total_time, loop))

    ## Return Animation made with By Frame Animation (frame_anim) curried
    def animated(path, delay=1.0, loop=False, prefix="frame_", extension=".png"): 

        return renpy.curry(frame_anim)(path, delay=delay, loop=loop, prefix=prefix, extension=extension) 

    ## Cache for Dynamic Animations
    _animation_cache = { }

    ## Animation as Dynamic Displayable based on cache
    def dynamic_animation(path, delay=1.0, loop=False, prefix="frame_", extension=".png"):
        
        def callback(st, at):
            if path not in _animation_cache:
                _animation_cache[path] = frame_anim(path, delay=delay, loop=loop, prefix=prefix, extension=extension)
                
            return _animation_cache[path], None

        return DynamicDisplayable(callback)

    ## Animation Reset for Dynamic Animations
    def reset_animation(path):

        if path in _animation_cache:
            _animation_cache[path].function.reset()

################################################################################
## State Snapshotting
##
##  Classes
##      StateSnapshot
##          .__init__(self, context_type, target_label=None)
##          .restore(self)
##
##  Functions
##      _snapshot_value(v)
##      
##
##  Variables
##      _PLAIN_TYPES 
##      _SKIP
##

init python:
    import copy
    import datetime
    import pickle

    # Types to deep-copy. 
    # Others (Displayables, Characters, Transforms, etc.) kept as a plain reference — immutable & heavy
    _PLAIN_TYPES = (dict, list, tuple, set, frozenset, str, int, float, bool, type(None), datetime.date, datetime.datetime, datetime.time)

    _SKIP = object()

    def _snapshot_value(v):
        if isinstance(v, _PLAIN_TYPES):
            return copy.deepcopy(v)

        try:
            pickle.dumps(v)
        except Exception:
            return _SKIP

        return v

    class StateSnapshot:
        def __init__(self):

            # Variable Snapshot
            self.store = {}

            for k, v in vars(store.ms).items():

                _value = _snapshot_value(v)

                if _value is not _SKIP: # Skip unpicklable objects

                    self.store[k] = _value

        def restore(self):
            current_store = vars(store.ms)
            current_store.update(self.store)

            should_be_open = set(current_store.get('_open_panel_screens', set()))

            # Restore Open Panels 
            for name in should_be_open:
                if renpy.get_screen(name, layer="master") is None:
                    show_app(name)

            # Hide Panels that shouldn't be open 
            for name in all_panel_screens:
                if name not in should_be_open and renpy.get_screen(name, layer="master") is not None:
                    hide_app(name)

            # Catch any missing resets to the notif counter
            for notif_screen in valid_notif_screens: 
                if notif_screen not in should_be_open: 
                    store.ms.notif_counts[notif_screen] = 0
            