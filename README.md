## About TaskAutomatizer
**TaskAutomatizer** is a program where you can choose a folder from your own device and automatically organize it into *Images*, *Videos*, *Documents*, *Compressed*, *Audio*, and *Installer* folders. It is useful for keeping those folders that usually end up completely disorganized with all kinds of files (like *Downloads*) clean and structured.

---
## Goals
This project has a purely educational purpose. The goal was to learn in the creation process, while at the same time creating a simple and easy-to-use program for any user who wants to quickly sort documents
## Known Limitations
The program runs directly in the terminal; therefore, it has a limited GUI. Additionally, if you want to customize which files go into each category, you must modify the code directly, as the program doesn't have a built-in option for this. It's a very experimental project.

---
## How to use
### Run from .exe file
Download the `.exe` file from *Releases* and run it. Then, choose whether you want to run a simulation test first or organize a folder directly. 
<p align="center">
  <img src="src/screenshots/first_menu.png" alt="First menu" width="500px">
</p>

Select the folder using the interactive menu or by entering its path, and simply wait to see the result. A folder named *Organized_Files* will appear with a `.txt` log.
<p align="center">
  <img src="src/screenshots/second_menu.png" alt="First menu" width="500px">
</p>

In simulation mode, the program doesn't move anything; it just shows the user how the files would move in normal mode by printing a log to the terminal.
### Run from code
Run the code from the terminal. Command syntax:
```bash
python index.py [--simulate] [--path <folder_path>]
```
Usage example:
```bash
python index.py --path "C:/Users/Name/Downloads" --simulate
```
- `--simulate` activates the simulation mode.
- `--path <folder_path>` bypasses the interactive menu and runs directly.