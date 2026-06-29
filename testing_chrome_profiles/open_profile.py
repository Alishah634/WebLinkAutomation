import json
import os
import subprocess

# The specific folder name discovered by your script
profile_name = "Default"  # Labeled as 'Default'

# The URL you want to open
url = "https://www.google.com"

print(f"Launching Chrome with 'Default' profile ({profile_name})...")

try:
    # Use the standard Linux command to launch Chrome with the profile flag
    subprocess.Popen(["google-chrome", f"--profile-directory={profile_name}", url])

except FileNotFoundError:
    # Fallback just in case the Ubuntu environment sets it as google-chrome-stable (cuz apparently that's a thing :( ?!?  )
    subprocess.Popen(["google-chrome-stable", f"--profile-directory={profile_name}", url])

def get_exact_chrome_profiles():
    # Path to Chrome's global configuration file on Ubuntu
    local_state_path = os.path.expanduser('~/.config/google-chrome/Local State')
    
    if not os.path.exists(local_state_path):
        print("Chrome configuration file not found.")
        return

    with open(local_state_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Find Chrome's profile cache (So cool they just have this):
    profile_info = data.get('profile', {}).get('info_cache', {})

    print(f"{'FOLDER NAME':<18} | {'YOUR CUSTOM NAME':<20}")
    print("-" * 45)

    for folder_name, info in profile_info.items():
        # This grabs the exact names on my dashboard screen ("some_profile_name", "John Doe", etc.)
        custom_name = info.get('name', 'Unknown')
        print(f"{folder_name:<18} | {custom_name:<20}")

if __name__ == "__main__":
    get_exact_chrome_profiles()





