# Proof of concept to get Chrome profiles on my Linux machine

import json
import os 
from typing import List

def find_chrome_profiles() -> List[str]:
    # Expand to the full home directory path:
    chrome_base_path = os.path.expanduser('~/.config/google-chrome/')

    if not os.path.exists(chrome_base_path):
        print("Chrome configuration directory not found. Is Chrome installed ???")
        return []

    profiles = list()

    for folder in os.listdir(chrome_base_path):
        folder_path = os.path.join(chrome_base_path, folder)
        
        # Check its a directory, and matche the Chrome's profile naming convention:
        if os.path.isdir(folder_path):
            if folder =='Default'  or folder.startswith("Profile "):
                profiles.append(folder)

    return sorted(profiles)

def map_chrome_profiles():
    chrome_base_path = os.path.expanduser('~/.config/google-chrome/')

    if not os.path.exists(chrome_base_path):
        print("Chrome directory not found.")
        return

    for folder in os.listdir(chrome_base_path):
        folder_path = os.path.join(chrome_base_path, folder)
        preferences_path = os.path.join(folder_path, 'Preferences')

        # Check if it's a valid profile directory containing a Preferences file
        if os.path.isdir(folder_path) and os.path.exists(preferences_path):
            try:
                with open(preferences_path, 'r', encoding='utf-8', errors='ignore') as f:
                    data = json.load(f)

                    # Extract the profile's visible name and associated email
                    profile_info = data.get('profile', {})
                    name = profile_info.get('name', 'Unknown Name')
                    email = profile_info.get('account_name_without_honeycomb', 'No Email Linked')

                    print(f"Folder: [ {folder} ]")
                    print(f"  => Name:  {name}")
                    print(f"  => Email: {email}\n")
            except Exception:
                # Skip folders that aren't actual profiles or have corrupted JSON
                continue

if __name__ == "__main__":
    # Run the function and print the results:
    print("Found the following Chrome Profiles:") 
    avaialble_profiles = find_chrome_profiles()
    for profile in avaialble_profiles:
        print(f"- {profile}")

    map_chrome_profiles()



