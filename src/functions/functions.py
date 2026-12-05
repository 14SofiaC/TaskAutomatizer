import os
from src.config import FILE_TYPE # Import dictionary from config.py
from pathlib import Path
import shutil
from datetime import datetime

def classify_file(file_path):
    _, ext = os.path.splitext(file_path) # Get the file extension from the file_path
    ext = ext.lower()

    for category, extensions in FILE_TYPE.items(): # Search if the extension is in the dictionary
        if ext in extensions:
            return category # If it is, return the category name

    return 'Others' # If it isn't, return 'Others' as the category name

def create_log(main_folder, file, base_path, destination_path):
    with open(main_folder / 'log.txt', 'a', encoding='utf-8') as log_file:
        log_file.write(f'[{datetime.now().strftime("%d/%m/%Y")}] Moved "{file.name}" from "{base_path}" to "{destination_path}".\n') # Log the moved file and its new path

def move_files(folder, sim=False):
    base_path = Path(folder) # Create a main folder to store the organized files
    main_folder = base_path / 'Organized_Files'
    if not sim:
        try:
            main_folder.mkdir(exist_ok=True) # Create the main folder if it doesn't exist
        except PermissionError: # If the user doesn't have permission to create the folder, we catch the exception and print a message to the user.
            print(f'[ERROR] Not enough permission to create folders in {main_folder}')
            return
    created_folders = set() # Create a set to store the created folders

    with os.scandir(folder) as files: # Scan the folder for files
        for file in files:
            if not file.is_file(): # Ignore if it's a folder or a subfolder
                continue
            category = classify_file(file.path) # Classify the file using the classify_file function
            destination = main_folder / category
            if category not in created_folders:
                if destination.exists() and not destination.is_dir(): # Check if the category folder wasn't already created or if there is a file with the exact same name (just in case)
                    destination = destination.with_name(f'{destination.name}_folder')
                if not sim:
                    destination.mkdir(exist_ok=True)
                created_folders.add(category)
            destination_path = destination / file.name # Path where we will move the file
            if destination_path.exists(): # If the file already exists, we change the name of the new file so it doesn't overwrite the existent one
                base = destination_path.stem
                ext = destination_path.suffix
                num = 1
                while destination_path.exists():
                    destination_path = destination / f'{base}_{num}{ext}'
                    num += 1
            if not sim: # If it's not a simulation, the program moves the files and creates a log.txt. Also catches a PermissionError in case it's not allowed to move a file or the user is already using that file.
                try:
                    shutil.move(file.path, destination_path)
                    create_log(main_folder, file, base_path, destination_path) # Create a log.txt file to store the actions performed by the program
                except PermissionError:
                    print(f'[SKIPPED] File "{file.name}" already in use or not enough permission for moving it')
            else:
                print(f'[SIMULATION] Would move "{file.name}" from "{base_path}" to "{destination}".')