import hashlib
import json
from contextlib import nullcontext
from operator import truediv
from pathlib import Path
from time import sleep

script_directory_path =  Path(__file__).resolve().parent
"""
Function: Used to determine whether this is the first time program is opened.
This is determined by checking whether registry.json exists. This file holds
previously saved baselines and information regarding them. If this file isn't created
then it is assumed this is the first time the program was started and creates
it. If registry.json is detected but has not any received any baselines to monitor
then prints "No saves detected"

Logic: script_directory_path is modified using / and strings into turning into
path valid for making a file within the folder that the script is held in.
If a file holding the path and name of registry.json exists then checks if that
file holds any baselines through checking if it's data size in bytes is zero. 
To do that it uses .stat() which returns on os.stat_result for more information
on this check this out https://docs.python.org/3/library/os.html#os.stat_result
afterward it compares the amount of bytes to 0 if its zero then assumes there
are no saves and says so. If it has saves (byte != 0) then it says so.
If registry.json isn't found then it creates it.

Returns:
nothing

"""
def start_up():

    registry_directory = script_directory_path / "registry.json"
    if registry_directory.is_file():
        if check_empty_file(registry_directory):
            print("No saves detected")
        print("Existing Saves detected")
    else:
        print("New User Detected")
        print("Creating registry.json")
        registry_directory.touch()
"""
Function:
Checks if an file from a file path is empty or not
args:
file_path - either a Path object or a string which has the path to the file you want to check if it's empty

Logic:

If file_path is valid and leads to a file then checks if the size of the file is 0.

Errors:
raises ValueError if file_path argument is empty
raises TypeError if file_path isn't a valid data type (Path or String)
raises FileNotFoundError if file_path is valid but doesn't lead to a meaningful file
Returns:
True - File is empty
False - File has content

"""



def check_empty_file(file_path)-> bool:
    file_path = check_path_validity(file_path)
    if file_path.stat().st_size == 0:
        return True
    else:
        return False




#methods we probably gonna need
"""
returns: A dictionary which contains the total_Hash and the hashes for every file stored through key-value pairs
"""
def check_path_validity(choice: str,path):
    if path is None or path == "":
        raise ValueError("path cannot be empty")

    if not isinstance(path, Path) and not isinstance(path, str):
        raise TypeError(f"Path argument is not a valid path: {path}")

    if not choice == "dir" and not choice == "file":
        raise ValueError("Choice is not a valid option: Either dir or file")

    if isinstance(path, str):
        path = Path(path)

    if path.exists():
        if choice == "dir":
            if path.is_dir():
                return path
            else:
                raise FileExistsError("Path leads to a file")
        else:
            if path.is_file():
                return path
            else:
                raise IsADirectoryError("Path leads to Directory")
    else:
        raise FileNotFoundError("Path leads to neither Directory or File")
def scan_directory(dir_path):
    if dir_path is None:
        raise ValueError("dir_path cannot be empty")
    if not isinstance(dir_path, Path) and not isinstance(dir_path, str):
        raise TypeError(f"dir path argument is not a potential path: {dir_path}")
    #turns str into usable path object
    if isinstance(dir_path, str):
        dir_path = Path(dir_path)
    if not dir_path.is_dir():
        raise NotADirectoryError("The path is not a directory")


    return None
def save_base_line():
    return None
def load_read_base_line():
    return None
def compare_base_line():
    return None









