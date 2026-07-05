#!/usr/bin/env python3

import argparse
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import threading
import time
import webbrowser
from collections import defaultdict
from typing import Dict, List, Optional

import pandas as pd
from termcolor import cprint

DEFAULT_TIMEOUT = 60  # Timeout in seconds

SCRIPT_DIR = Path(__file__).resolve().parent
CSV_PATH = SCRIPT_DIR /  "web_groups.csv" 

class WebGroups:
    def __init__(self, csv_file: Path):
        self.web_groups: Dict[str, List[str]] = defaultdict(list)

        # Is the csv in the current file directory ?:
        self.csv_file = csv_file 

        self.base_links = {
            "Default": [
                "https://www.google.com",
                # "https://www.youtube.com",
                # "https://github.com/Alishah634/"
                ]
        }
        self.load_web_groups_from_csv()

    def get_chrome_profiles(self) -> Dict[str, dict]:
        """Reads Chrome's Local State to map custom profile names to folder names."""
        local_state_path = os.path.expanduser("~/.config/google-chrome/Local State")

        if not os.path.exists(local_state_path):
            return {}
        try:
            with open(local_state_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            profile_info = data.get("profile", {}).get("info_cache", {})
            mapping = {}
            for folder_name, info in profile_info.items():
                custom_name = info.get("name", "Unknown").strip()
                mapping[custom_name.lower()] = {
                    "folder": folder_name,
                    "display_name": custom_name,
                }
            return mapping
        except Exception:
            return {}

    def load_web_groups_from_csv(self) -> None:
        try:
            df = pd.read_csv(self.csv_file)
            for _, row in df.iterrows():
                if row['link'] not in self.web_groups[row['group']]:
                    self.web_groups[row['group']].append(row['link'])

        except FileNotFoundError:
            cprint(f"CSV file '{self.csv_file}' not found. Using base web groups.", "red")
            self.web_groups.update(self.base_links)

        except Exception as e:
            cprint(f"Couldn't load {self.csv_file}", "red")
            cprint(str(e), "red")

    def save_web_groups_to_csv(self) -> None:
        rows = []
        for group, links in self.web_groups.items():
            for link in links:
                rows.append({"group": group, "link": link})
        df = pd.DataFrame(rows)
        df.to_csv(self.csv_file, index=False)

    def get_groups(self) -> List[str]:
        return list(self.web_groups.keys())

    def add_group(self, group: str, link: Optional[str] = None) -> None:
        if group not in self.web_groups:
            self.web_groups[group] = []
            if link:
                self.web_groups[group].append(link)
            self.save_web_groups_to_csv()
            cprint(f"Group '{group}' added.", "green")
        else:
            cprint(f"Group '{group}' already exists.", "red")

    def add_webpage_to_group(self, group: str, link: str) -> None:
        if group in self.web_groups:
            if link not in self.web_groups[group]:
                self.web_groups[group].append(link)
                self.save_web_groups_to_csv()
                cprint(f"Link '{link}' added to group '{group}'.", "green")
            else:
                cprint(f"Link '{link}' already exists in group '{group}'.", "red")
        else:
            cprint(f"Group '{group}' does not exist. Use '--add-group' to create it first.", "red")

    def remove_group(self, group: str) -> None:
        if group in self.web_groups:
            del self.web_groups[group]
            self.save_web_groups_to_csv()
            cprint(f"Group '{group}' removed.", "yellow")
        else:
            cprint(f"Group '{group}' does not exist.", "red")

    def get_links_for_group(self, group: str) -> List[str]:
        return self.web_groups.get(group, [])

    def open_webpage(self, url: str, chrome_folder: Optional[str] = None) -> None:
        try:
            if chrome_folder:
                # Adding the explicit config directory isolates the session completely
                user_data = os.path.expanduser("~/.config/google-chrome")
                cmd = ["google-chrome", f"--user-data-dir={user_data}", f"--profile-directory={chrome_folder}", url]
                try:
                    subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                except FileNotFoundError:
                    cmd[0] = "google-chrome-stable"
                    subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                webbrowser.open_new_tab(url)

            cprint(f"{url} Opened successfully", "green")
        except Exception as e:
            cprint(f"An error occurred while opening {url}: {e}", "red")

    def prompt_for_arguments(self, parser: argparse.ArgumentParser) -> Optional[argparse.Namespace]:
        start_time = time.time()

        def timer_check():
            while time.time() - start_time < DEFAULT_TIMEOUT:
                time.sleep(1)
            cprint("\nTime's up! Proceeding with base links...", "yellow")
            cprint("\nNo arguments provided. Opening base links.", "yellow")
            for link in self.base_links["Default"]:
                self.open_webpage(link)
            os._exit(0)

        threading.Thread(target=timer_check, daemon=True).start()

        while True:
            cprint(f"You have {DEFAULT_TIMEOUT} seconds to enter arguments (e.g., '-t 9 -cp 1' or 'q' to quit):", "yellow")
            user_input = input()
            if user_input.lower() == 'q':
                os._exit(0)
            try:
                # Shlex for splitting user input strings, treating them like one argument in quotes:
                args = parser.parse_args(shlex.split(user_input) )
                if any(vars(args).values()):
                    return args
            except SystemExit:
                cprint("Invalid input sequence. Please try again. Example: -t 9 -cp 1", "red")

    def open_base_links_and_exit(self, chrome_folder: Optional[str] = None):
        cprint("No arguments provided. Opening base links.", "yellow")
        for link in self.base_links["Default"]:
            self.open_webpage(link, chrome_folder)
        os._exit(0)


def main():
    parser = argparse.ArgumentParser(description="Usage: python web_brightspace.py [options] {Arguments}")

    # Webpage and group handling:
    parser.add_argument("-ag", "--add-group", dest="add_group", help="Add a group", metavar="GROUP")
    parser.add_argument("-awg", "--add-webpage", dest="add_webpage", nargs=2, help="Add a webpage to a group", metavar=("GROUP", "LINK"))
    parser.add_argument("-lg", "--list-groups", dest="list_groups", action='store_true', help="List all the groups")
    parser.add_argument("-rg", "--remove-group", dest="remove_group", help="Remove a group", metavar="GROUP")
    parser.add_argument("-og", "--open-group", dest="open_group", help="Open a group of webpages", metavar="GROUP") 
    parser.add_argument("-t", "--task", dest="task_num", help="Opens a group based on task number in list. Check --list-groups to get task number", metavar="TASK_NUM")

    # For chrome folders:
    parser.add_argument("-lc","--list-chrome",dest="list_chrome",action="store_true",help="List your custom Google Chrome profile names")
    parser.add_argument("-cp","--chrome-profile",dest="chrome_profile",help="The index number or custom name of the profile to launch into",metavar="PROFILE")
    
    # TODO: Add the ability to specify the CSV path and hence the web groups you want to use.user_input
    # This would be a large overhaul of this script!!!
    web_groups = WebGroups(CSV_PATH)
    args = parser.parse_args()

    # Chrome Profiles:
    profiles = web_groups.get_chrome_profiles()
    sorted_profile_list = sorted(profiles.items(), key=lambda x: x[1]["display_name"])
    indexed_profiles = {i + 1: info for i, (_, info) in enumerate(sorted_profile_list)}

    if args.list_chrome:
        cprint(f"\n{'#':<3} | {'CHROME PROFILE NAME':<22} | {'FOLDER NAME':<15}","white",attrs=["bold"])
        cprint("-" * 47, "white")
        for idx, info in indexed_profiles.items():
            cprint(f"{idx:<3} | {info['display_name']:<22} | {info['folder']:<15}","cyan")
        print()
        sys.exit(0)


    print(f"Script dir: {SCRIPT_DIR}", file=sys.stderr)
    print( f"CSV path: {CSV_PATH}", file=sys.stderr )
    print( f"Exists: {CSV_PATH.exists()}", file=sys.stderr)

    if not any(vars(args).values()):
        parser.print_help()

        cprint("Listing all the groups:", "white", attrs=["bold"])

        temp_colors = ["light_green", "light_yellow"]
        for i, group in enumerate(web_groups.get_groups()):
            cprint(f"{i+1}. {group} ", f"{temp_colors[i%len(temp_colors)]}", end=' ')

        cprint("\nListing all the Chrome Profile:", "white", attrs=["bold"])
        for idx, info in indexed_profiles.items():
            cprint(f"{idx}. {info['display_name'] }", "cyan")
        print()
        args = web_groups.prompt_for_arguments(parser)

    chrome_folder = None
    if args and args.chrome_profile:
        target = args.chrome_profile.strip()
        if target.isdigit() and int(target) in indexed_profiles:
            chosen = indexed_profiles[int(target)]
            chrome_folder = chosen["folder"]
            cprint(f"Using Profile: {chosen['display_name']}", "blue")
        elif target.lower() in profiles:
            chosen = profiles[target.lower()]
            chrome_folder = chosen["folder"]
            cprint(f"Using Profile: {chosen['display_name']}", "blue")
        else:
            cprint(f"Warning: Chrome profile '{args.chrome_profile}' not found.","red")

    if args is None or not any(
        [args.add_group,args.add_webpage,args.list_groups,args.remove_group,args.open_group,args.task_num]
    ):
        web_groups.open_base_links_and_exit(chrome_folder)

    if args.task_num:
        print(args.task_num)
        assert args.task_num.isdigit(), "Task number must be an integer."
        task_pairs = dict(enumerate(web_groups.get_groups(), 1))
        for key, val in task_pairs.items():
            print(key, val) 
        
        args.task_num = int(args.task_num)
        if args.task_num in task_pairs:
            cprint(f"Opening links for group: {task_pairs[args.task_num]}", "blue")
            for link in web_groups.get_links_for_group(task_pairs[args.task_num]):
                web_groups.open_webpage(link, chrome_folder) 
        else:
            cprint(f"Task number {args.task_num} does not exist.", "red")
    
    if args.add_group:
        cprint(f"Adding group: {args.add_group}", "green")
        link = input("Enter the webpage link (optional): ")
        web_groups.add_group(args.add_group, link if link else None)

    if args.add_webpage:
        group, link = args.add_webpage
        web_groups.add_webpage_to_group(group, link)

    if args.list_groups:
        cprint("Listing all the groups:", "white")
        for i, group in enumerate(web_groups.get_groups()):
            cprint(f"{i+1}. {group}", "white")

    if args.remove_group:
        web_groups.remove_group(args.remove_group)

    if args.open_group:
        group = args.open_group
        if group in web_groups.get_groups():
            cprint(f"Opening links for group: {group}", "white")
            for link in web_groups.get_links_for_group(group):
                web_groups.open_webpage(link, chrome_folder)
        else:
            cprint(f"Group {group} does not exist.", "red")

if __name__ == '__main__':
    main()


