#!/bin/bash



mainwall=$(grep '^\$wallpaper' ~/.cache/wal/colors-hyprland.conf | cut -d '=' -f2- | xargs)


awww-daemon & sleep 1 && awww img $wallpaper --transition-type fade




