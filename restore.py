#!/usr/bin/env python3
import shutil, os, sys
from pathlib import Path

BACKUP = Path.home() / "backup"
HOME = Path.home()

DIRS = [
    ".config/hypr", ".config/waybar", ".config/rofi", ".config/kitty",
    ".config/wofi", ".config/swaync", ".config/wlogout", ".config/gtklock",
    ".config/fastfetch", ".config/gtk-3.0", ".config/gtk-4.0",
    ".config/wal", ".config/waypaper", ".config/spicetify",
    ".config/vesktop",
    "scripts", "bin",
]
FILES = [".bashrc", ".zshrc", ".profile", ".gitconfig"]
LOCAL_BIN = ".local/bin"

def restore():
    for rel in DIRS:
        src = BACKUP / rel
        dst = HOME / rel
        if src.is_dir():
            for item in src.rglob("*"):
                rel_path = item.relative_to(src)
                dest = dst / rel_path
                if item.is_dir():
                    dest.mkdir(parents=True, exist_ok=True)
                else:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    if item.stat().st_ino != dest.stat().st_ino:
                        shutil.copy2(item, dest)

    for f in FILES:
        src = BACKUP / f
        if src.is_file():
            shutil.copy2(src, HOME / f)

    src_local = BACKUP / LOCAL_BIN
    if src_local.is_dir():
        dst_local = HOME / LOCAL_BIN
        dst_local.mkdir(parents=True, exist_ok=True)
        for item in src_local.rglob("*"):
            rel_path = item.relative_to(src_local)
            dest = dst_local / rel_path
            if item.is_dir():
                dest.mkdir(parents=True, exist_ok=True)
            else:
                dest.parent.mkdir(parents=True, exist_ok=True)
                if item.stat().st_ino != dest.stat().st_ino:
                    shutil.copy2(item, dest)

if __name__ == "__main__":
    restore()
