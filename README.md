# WEB Link Automation

<!-- BADGES -->
<img src="https://img.shields.io/github/license/Alishah634/WebLinkAutomation?style=default&logo=opensourceinitiative&logoColor=white&color=0080ff" alt="license">

<img src="https://img.shields.io/github/last-commit/Alishah634/WebLinkAutomation?style=default&logo=git&logoColor=white&color=0080ff" alt="last-commit">

<img src="https://img.shields.io/github/languages/top/Alishah634/WebLinkAutomation?style=default&color=0080ff" alt="repo-top-language">

<img src="https://img.shields.io/github/languages/count/Alishah634/WebLinkAutomation?style=default&color=0080ff" alt="repo-language-count">

</div>
<br>

---

## Table of Contents

- [Table of Contents](#table-of-contents)
- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
    - [Prerequisites](#prerequisites)
    - [Installation](#installation)
    - [Usage](#usage)
- [Contributing](#contributing)

---

## Overview
A Python CLI productivity tool that organizes and launches custom groups of URLs (web groups) directly from the terminal. Designed to streamline workflows (organize), it offloads bookmarks to a lightweight local CSV file and integrates with Google Chrome to launch specific link batches into dedicated browser profiles

---

## Features
Web Grouping: Group related URLs into custom categories (saved to a local CSV) to open whole workspaces instantly.

Chrome Profile Integration: Auto-detects local Google Chrome profiles, allowing you to isolate and launch link groups into specific profile environments. Helps with organizing projects, tasks, work/life.

Idle Auto Launch: Interactive terminal prompt that automatically falls back to your default links if no input is received within 60 seconds.

Full CLI Management: Easily add, list, open, or remove web groups and links using clean command-line flags. For usage just run the script with the help option.

Colorized Output: Uses color-coded terminal messages for instant success, warning, and error feedback. (Sorry, I just like colors)

---

## Project Structure

```sh
└── WebLinkAutomation/
    ├── requirements.txt
    ├── web_link_automation.py
    └── web_link_automation_wo_profiles.py
```

---

## Getting Started

### Prerequisites

This project requires the following dependencies:

- **Programming Language:** Python
- **Package Manager:** Pip

### Installation

Build WebLinkAutomation from the source and intsall dependencies:

1. **Clone the repository:**

    ```sh
    git clone https://github.com/Alishah634/WebLinkAutomation
    ```

2. **Navigate to the project directory:**

    ```sh
    cd WebLinkAutomation
    ```

3. **Install the dependencies:**
<!-- SHIELDS BADGE CURRENTLY DISABLED -->

      pip install -r requirements.txt

### Usage

Run the project with:
```sh
python3 web_link_automation.py
```

---

## Contributing

- **[Submit Pull Requests](https://github.com/Alishah634/WebLinkAutomation/blob/main/CONTRIBUTING.md)**: Review open PRs, and submit your own PRs.
- **[Report Issues](https://github.com/Alishah634/WebLinkAutomation/issues)**: Submit bugs found or log feature requests for the `WebLinkAutomation` project.

<details closed>
<summary>Contributing Guidelines</summary>

1. **Fork the Repository**: Start by forking the project repository to your github account.
2. **Clone Locally**: Clone the forked repository to your local machine using a git client.
   ```sh
   git clone https://github.com/Alishah634/WebLinkAutomation
   ```
3. **Create a New Branch**: Always work on a new branch, giving it a descriptive name.
   ```sh
   git checkout -b new-feature-x
   ```
4. **Make Your Changes**: Develop and test your changes locally.
5. **Commit Your Changes**: Commit with a clear message describing your updates.
   ```sh
   git commit -m 'Implemented new feature x.'
   ```
6. **Push to github**: Push the changes to your forked repository.
   ```sh
   git push origin new-feature-x
   ```
7. **Submit a Pull Request**: Create a PR against the original project repository. Clearly describe the changes and their motivations.
8. **Review**: Once your PR is reviewed and approved, it will be merged into the main branch. Congratulations on your contribution!
</details>

<details closed>
<summary>Contributor Graph</summary>
<br>
<p align="left">
   <a href="https://github.com{/Alishah634/WebLinkAutomation/}graphs/contributors">
      <img src="https://contrib.rocks/image?repo=Alishah634/WebLinkAutomation">
   </a>
</p>
</details>

