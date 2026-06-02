import os
import re
import 
config_dir = '/home/freakyice/.config/hypr'
config_file = "hyprland.conf"
texts = "layerrule = blur on, match:namespace waybar, ignore_alpha 0.2"
os.chdir(config_dir)
if os.path.exists(config_file):
    # 3. Read the WHOLE file into the 'text' variable
    with open(config_file, "r") as f:
        text = f.read()
    
    # 4. Check if the property exists
    if texts in text:
        # The Pattern (The Sandwich Bread)
        # Group 1: (url")
        # Group 2: (", height);)
        pattern = r"layerrule\s*=\s*blur\s+on,\s*match:namespace\s+waybar,\s*ignore_alpha\s+0\.2"
        
        # The Replacement
        # We use \1 and \2 to keep the bread and put the background in the middle
        
        # 5. Perform the surgery
        new_text = re.sub(pattern, "", text)
        
        # 6. CRITICAL STEP: Write the new text back to the file
        with open(config_file, "w") as f:
            f.write(new_text)
            f.close()
            
        print("Successfully changed config file!!") 
    elif texts not in text:

        with open(config_file, "a") as file_new:
            file_new.write(texts)
            file_new.close()
