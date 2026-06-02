#!/usr/bin/env python3
"""
wallnut.py — post-hook for wallsel
Called as:  wallnut.py /absolute/path/to/image.jpg

Responsibilities:
  1. Decide which pywal theme to apply based on the IMAGE FILENAME:
     - contains "gray"             → use base16-grayscale theme
     - contains "black"            → use base16-black-metal-immortal theme
     - contains "tk"               → use ~/scripts/tk.jsonc
     - contains "gruvbox"          → use ~/scripts/muted.jsonc
     - contains "sepia"            → use ~/scripts/sepia.jsonc
     - otherwise                   → generate from the image itself (wal -i)
  2. Update hyprlock.conf background image path.
  3. Update rofi config.rasi background-image path.
  4. Print clear, colored logs so the user sees what happened.
"""

import os
import sys
import re
import subprocess

# ── CONFIG ──────────────────────────────────────────────────────
HOME = os.path.expanduser("~")
HYPRLOCK_CONF = os.path.join(HOME, ".config/hypr/hyprlock.conf")
ROFI_CONF = os.path.join(HOME, ".config/rofi/config.rasi")

# Keyword → absolute path to theme file (used ONLY for tk/gruvbox/sepia)
THEME_FILES = {
    "gray":    None,
    "black":   None,
    "tk":      os.path.join(HOME, "scripts/tk.jsonc"),
    "gruvbox": os.path.join(HOME, "scripts/muted.jsonc"),
    "sepia":   os.path.join(HOME, "scripts/sepia.jsonc"),
}

# ── HELPERS ─────────────────────────────────────────────────────

def log(msg):
    print(f"\033[0;36m[wallnut]\033[0m {msg}")


def warn(msg):
    print(f"\033[1;33m[wallnut]\033[0m {msg}")


def err(msg):
    print(f"\033[0;31m[wallnut]\033[0m {msg}", file=sys.stderr)


def run(cmd):
    """Run a shell command; raise on failure so caller can handle."""
    try:
        subprocess.run(cmd, shell=True, check=True)
        return True
    except subprocess.CalledProcessError as e:
        err(f"Command failed: {cmd}")
        err(f"  → {e}")
        return False


# ── PYWAL THEMING ───────────────────────────────────────────────

def apply_pywal(image_path):
    """
    Returns True if a wal theme was actually applied (i.e., colors changed),
    False if we intentionally skipped wal (gray/black case).
    """
    name = os.path.basename(image_path).lower()

    for kw, theme_path in THEME_FILES.items():
        if kw in name:
            if kw in ("gray", "black"):
                theme_name = "base16-grayscale" if kw == "gray" else "base16-black-metal-immortal"
                log(f"Matched '{kw}' → applying theme: {theme_name}")
                if not run(f"wal --theme {theme_name} -n -q"):
                    return False
                return True
            else:
                if not os.path.isfile(theme_path):
                    err(f"Theme file not found: {theme_path}")
                    return False
                log(f"Matched '{kw}' → applying theme: {os.path.basename(theme_path)}")
                if not run(f"wal --theme '{theme_path}' -n -q"):
                    return False
                return True

    # 2️⃣  NOTHING matched → generate palette from the image itself
    log("No special keyword → generating palette from image")
    if not run(f"wal --backend colorthief -i '{image_path}' -n -q"):
        return False
    return True


# ── HYPRLOCK ────────────────────────────────────────────────────

def update_hyprlock(image_path):
    if not os.path.isfile(HYPRLOCK_CONF):
        warn(f"hyprlock.conf not found: {HYPRLOCK_CONF}")
        return

    try:
        with open(HYPRLOCK_CONF, "r", encoding="utf-8") as f:
            content = f.read()

        # Replace:  path = /any/path.jpg
        new_content = re.sub(
            r'(path\s*=\s*)\S+',
            rf'\g<1>{image_path}',
            content
        )

        if new_content != content:
            with open(HYPRLOCK_CONF, "w", encoding="utf-8") as f:
                f.write(new_content)
            log("Updated hyprlock background")
        else:
            warn("hyprlock.conf has no 'path = ...' line (nothing to update)")
    except Exception as e:
        err(f"Failed to update hyprlock: {e}")


# ── ROFI ────────────────────────────────────────────────────────

def update_rofi(image_path):
    if not os.path.isfile(ROFI_CONF):
        warn(f"rofi config not found: {ROFI_CONF}")
        return

    try:
        with open(ROFI_CONF, "r", encoding="utf-8") as f:
            content = f.read()

        if "background-image" not in content:
            warn("rofi config has no 'background-image' property")
            return

        # Matches:  url("old/path.jpg", height);
        pattern = r'(url\(")[^"]*("\s*,\s*height\s*\);)'
        replacement = rf'\g<1>{image_path}\2'
        new_content = re.sub(pattern, replacement, content)

        if new_content != content:
            with open(ROFI_CONF, "w", encoding="utf-8") as f:
                f.write(new_content)
            log("Updated rofi background")
        else:
            warn("rofi background pattern not found (nothing to update)")
    except Exception as e:
        err(f"Failed to update rofi: {e}")


# ── MAIN ────────────────────────────────────────────────────────

def main():
    if len(sys.argv) < 2:
        err("Usage: wallnut.py <image_path>")
        sys.exit(1)

    image_path = os.path.realpath(os.path.expanduser(sys.argv[1]))
    if not os.path.isfile(image_path):
        err(f"Image not found: {image_path}")
        sys.exit(1)

    log(f"Processing: {image_path}")

    # 1. Apply pywal (or skip for gray/black)
    wal_applied = apply_pywal(image_path)

    # 2. Always update hyprlock/rofi background image (even if wal skipped)
    update_hyprlock(image_path)
    update_rofi(image_path)

    if wal_applied:
        log("Colorscheme applied successfully!")
    else:
        log("Colorscheme left unchanged (keyword skip).")

    log("Done!")


if __name__ == "__main__":
    main()
