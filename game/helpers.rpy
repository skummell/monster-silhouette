# Script Routine Functions
init python: 
    # Format Player Name (First Letter Upper + Following Letters Lower)
    def format_player_name(raw): 
        raw = raw.strip()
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


# By Frame Animation
init python:
    import os
    import re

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

    def frame_anim(frames_or_folder, delay=1.0, loop=False,
                   prefix="frame_", extension=".png"):
        """
        frames_or_folder : either a folder path (string) relative to game/
                        — auto-scanned via scan_frames()
                        — or a pre-built list of frame paths.
        delay  : seconds between frames (float, or list matching len(frames)).
        loop   : if False (default), stops on the last frame.
        prefix, extension : forwarded to scan_frames() when a folder is passed.
        """
        if isinstance(frames_or_folder, str):
            frames = scan_frames(frames_or_folder, prefix=prefix, extension=extension)
        else:
            frames = list(frames_or_folder)

        if isinstance(delay, (int, float)):
            delays = [float(delay)] * len(frames)
        else:
            delays = [float(d) for d in delay]
            if len(delays) != len(frames):
                raise ValueError(
                    "Per-frame delay list must match the number of frames "
                    "(got %d delays for %d frames)." % (len(delays), len(frames))
                )

        args = []
        for f, d in zip(frames, delays):
            args.append(f)
            args.append(d)

        if not loop:
            args.pop()  # odd arg count → Animation stops on the last image

        return Animation(*args)