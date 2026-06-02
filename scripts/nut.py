import os 
import time 
import re
import subprocess

image = input("Enter the name of the image: ")

Picture = f"/home/freakyice/Pictures/Wallpaper/{image}"

if "gray" in image.lower():
    os.system(f"wal --theme base16-grayscale && awww img /home/freakyice/Pictures/Monochrome_theme/{image} --transition-type wave")

elif "black" in image.lower():
    os.system(f"wal --theme base16-black-metal-immortal && awww img {Picture} --transition-type wave")

elif "gruvbox" in image.lower():
    os.system(f"wal --theme /home/freakyice/scripts/muted.json && awww img /home/freakyice/Pictures/Gruvbox_theme/{image} --transition-type wave")

elif "tk" in image.lower():
    os.system(f"wal --theme /home/freakyice/scripts/tk.jsonc && awww img /home/freakyice/Pictures/Tokyo-night_theme/{image} --transition-type wave")


elif "sepia" in image.lower():
    os.system(f"wal --theme /home/freakyice/scripts/sepia.jsonc && awww img /home/freakyice/Pictures/Tokyo-night_theme/{image} --transition-type wave")


else:
    os.system(f"wal -i {Picture} -n && awww img {Picture} --transition-type wave")


hyprlock_path = "/home/freakyice/.config/hypr/hyprlock.conf"

with open(hyprlock_path, "r") as file:
    content = file.read()



updated_content = re.sub(
    r'path\s*=\s*(\S+)',
    f'path = {Picture}',
    content
    )
with open(hyprlock_path, "w") as file:
    file.write(updated_content)



# 1. Get the wallpaper path from awww
background = subprocess.check_output(
    "awww query | awk -F 'image: ' '{print $2}'", 
    shell=True, 
    text=True
).strip() 

print(f"New path found: {background}")

# 2. Set the directory and file
config_dir = '/home/freakyice/.config/rofi'
config_file = "config.rasi"
os.chdir(config_dir)

if os.path.exists(config_file):
    # 3. Read the WHOLE file into the 'text' variable
    with open(config_file, "r") as f:
        text = f.read()
    
    # 4. Check if the property exists
    if "background-image" in text:
        # The Pattern (The Sandwich Bread)
        # Group 1: (url")
        # Group 2: (", height);)
        pattern = r'(url\(")[^"]*("\s*,\s*height\s*\);)'
        
        # The Replacement
        # We use \1 and \2 to keep the bread and put the background in the middle
        replacement = rf'\1{background}\2'
        
        # 5. Perform the surgery
        new_text = re.sub(pattern, replacement, text)
        
        # 6. CRITICAL STEP: Write the new text back to the file
        with open(config_file, "w") as f:
            f.write(new_text)
            
        print("Successfully changed config file!!") 
    
