import hashlib
import json
from fileinput import close
from pathlib import Path
from time import sleep

script_directory_path =  Path(__file__).resolve().parent
registry_directory = script_directory_path / "registry.json"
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
    if registry_directory.is_file():
        if check_empty_file(registry_directory):
            print("No saves detected")
        print("Existing Saves detected")
    else:
        print("New User Detected")
        print("Creating registry.json")

        registry = {
            "directories": [

            ]
        }
        registry_directory.touch()
        with open(registry_directory, "w") as file:
            json.dump(registry,file,indent=4, )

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
def check_empty_file(file_path):
    file_path = check_path_validity("file",file_path)
    if file_path.stat().st_size == 0:
        return True
    else:
        return False








"""
Function: 
Used to validate whether a path object or string is a directory or file depending on choice

args:
choice - determines whether validating for a directory or file
path - the path that is meant ot be validated

Errors:
ValueError - Raised when the path arg is empty or choice isn't "dir" or "file"
TypeError - Raised when path isn't a Path object or String
FileExistsError - Raised when choice is dir and path leads to a valid file
IsADirectoryError - Raised when choice is file and path leads to a valid directory
FileNotFoundError - When choice is a valid input and path is a valid data type and input but path leads 
to neither a file or directory.

returns: a path object that is valid to the choice given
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



"""
Function: Goes through an entire directory and returns its hashes

args: dir_path - holds the path for the directory to be hashed
holds the path of the directory that you want to hash

Errors:

returns: a dictionary with at the end with the collective-hash. key being the relative path and the value being the hash key-value pairs 
"""
def hash_directory(dir_path):
    dir_path = check_path_validity("dir",dir_path)
    hasher = hashlib.sha256()
    collective_hash = ""
    hash_dictionary = {

    }

    for child in dir_path.iterdir():
        if child.is_file():
            with open(child,'rb') as file:
                while True:
                    data = file.read(65536)
                    if not data:
                        break
                    hasher.update(data)
            child_hash = hasher.hexdigest()
            hash_dictionary[str(child.relative_to(dir_path))] = child_hash
            collective_hash += child_hash
    hash_dictionary["collective_hash"] = collective_hash
    return hash_dictionary


# print(hash_directory(Path(str(r"C:\Users\jmchi\PycharmProjects\File Integrity Monitor\Testing"))))


"""
Function: Saves to registry the object that has the name,path,and JSON Snapshot location for the wanted directory
also creates the snapshot which holds the collective hash, timestamp, and individual hashes of every file within that directory
args:
hashes: holds the dictionary which has the paths and hashes of the files in the dictionary
dir_path: holds the path to the dir


Errors:

returns:
nothing
"""
def save_base_line(hashes: dict, dir_path):

    return None
"""
Function:
Reads the baseline of the selected path and idk
args:

returns:

"""
def load_read_base_line():
    return None
"""
Function:Compares a snapshot file to the base_line 

args: 


returns: 

whether the two hashes are equal and return a dictionary of which files no longer equal their previous baseline hashes
"""
def compare_base_line():
    return None





# start_up()
# sleep(15)
# registry_directory.unlink()



