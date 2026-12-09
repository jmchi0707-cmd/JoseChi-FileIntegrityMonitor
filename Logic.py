import hashlib
import json
from datetime import datetime
from pathlib import Path
from time import sleep

script_directory_path =  Path(__file__).resolve().parent
registry_directory = script_directory_path / "registry.json"
snapshot_directory = script_directory_path / "snapshots"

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
        if check_empty_registry():
            print("No saves detected")
        else:
            print("Existing Saves detected")
    else:
        print("New User Detected")
        print("Creating registry.json")

        registry = {
            "directories": [

            ]
        }
        registry_directory.touch()
        with open(registry_directory, "w", encoding="utf-8") as file:
            json.dump(registry,file,indent=4, )
    if not snapshot_directory.is_dir():
        print("snapshot directory not detected")
        print("Creating snapshot directory")
        snapshot_directory.mkdir()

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
# empty registry hash = 916697a6b5f17839624ff7776bedcf396424985b1d1cbb406de65e22060eedf1
"""

"""
def check_empty_registry():
    hasher = hashlib.sha256()
    empty_registry_hash = "916697a6b5f17839624ff7776bedcf396424985b1d1cbb406de65e22060eedf1"
    with open(registry_directory,"rb") as file:
        hasher.update(file.read())
        if empty_registry_hash == hasher.hexdigest():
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
    collective_hash = ""
    hash_dictionary = {

    }

    for child in dir_path.iterdir():
        if child.is_file():
            hasher = hashlib.sha256()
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
def save_new_base_line(dir_path):
    dir_path = check_path_validity("dir", dir_path)

    if not check_baseline_exist(dir_path.name):
        #makes snapshot_path object
        snapshot_path = snapshot_directory / f"{dir_path.name}_snapshot.json"
        #makes baseline in registry
        registry = load_registry()
        new_baseline = {"name": str(dir_path.name), "path": str(dir_path), "snapshot": str(snapshot_path)}
        registry.get("directories").append(new_baseline)
        with open("registry.json", "w" , encoding="utf-8") as file:
            json.dump(registry, file, indent=4)
        #makes snapshot directory and saves it
        new_snapshot(dir_path)

    else:
        raise LookupError("baseline already exist")

"""
function: Helper function used by other functions to create a snapshot of given directory's
path. Snapshot file contains hash of ever individual file, collective_hash, and timestamp
arg: the path to the directory which you're making a snapshot of
return: nothing
"""
def new_snapshot(dir_path):
    dir_path = check_path_validity("dir", dir_path)
    snapshot_path = snapshot_directory / f"{dir_path.name}_snapshot.json"
    snapshot = hash_directory(dir_path)
    date_stats = datetime.now()
    snapshot["time_stamp"] = str(date_stats)
    snapshot_path.touch()
    with open(snapshot_path, "w", encoding="utf-8") as file:
        json.dump(snapshot, file, indent=4)
"""
function: Checks registry.json for a baseline object with the name given as an 
argument.
arg:
dir_name: The name of the baseline you are looking for 
return:
returns True if the baseline is in registry.json False if otherwise
"""
def check_baseline_exist(dir_name:str):
    registry = load_registry()
    for item in registry.get("directories"):
        if item.get("name") == dir_name:
            return True
    else:
            return False
"""
Function: Reads the current state of registry as a python dictionary

returns: python dictionary counterpart of registry.json

"""
def load_registry():
    with open(registry_directory,"r",encoding="utf-8") as file:
        registry = json.load(file)
    return registry


"""
function: Loads the baseline object using the name from registry.json
args:
dir_name: name of the registry you are looking for 
return:
returns the baseline object with the same name as the dir_name argument
"""
def load_read_base_line(dir_name: str):
    registry = load_registry()
    for item in registry.get("directories"):
        if item.get("name") == dir_name:
            return item
    else:
        return None
"""
function: deletes the baseline with the given path 
arg: dir_path - the path of the directory who's baseline you want to delete
return: nothing
"""
def delete_base_line(dir_path):
    dir_path = check_path_validity("dir",dir_path)
    registry = load_registry()
    for index,item in enumerate(registry.get("directories")):
        if item.get("path") == str(dir_path):
            snapshot_path = item["snapshot"]
            path_snap = Path(snapshot_path)
            path_snap.unlink()
            print("Snapshot unlinked")
            registry.get("directories").pop(index)
            print("registry baseline deleted")
    with open(registry_directory,"w", encoding="utf-8") as file:
        json.dump(registry,file,indent=4)
"""
function: updates a baseline through deleting old snapshot file and making an new one
args: dir_path - the path of the directory who's snapshot you want to update
return: nothing
"""
def update_base_line(dir_path):
    dir_path = check_path_validity("dir", dir_path)
    if check_baseline_exist(dir_path.name):
        registry = load_registry()
        for index, item in enumerate(registry.get("directories")):
            if item.get("path") == str(dir_path):
                snapshot_path = item["snapshot"]
                path_snap = Path(snapshot_path)
                path_snap.unlink()

        new_snapshot(dir_path)
    else:
        raise ValueError("Baseline doesn't exist to update")


"""
Function:Compares a snapshot file to the base_line 

args: dir_path - the path to the directory to who's baseline you want to delete


returns: A dictionary which holds the whether the hash of the current files are equal or not (True or false) key is the file
name. 

whether the two hashes are equal and return a dictionary of which files no longer equal their previous baseline hashes
"""
def compare_base_line(dir_path):
    dir_path = check_path_validity("dir",dir_path)
    currentHashes = hash_directory(dir_path)
    with open(load_read_base_line(dir_path.name)["snapshot"], "r", encoding="utf-8") as file:
        storedHashes = json.load(file)
    storedHashes.pop("time_stamp")

    comparison_dictionary = {

    }

    if currentHashes["collective_hash"] != storedHashes["collective_hash"]:
        comparison_dictionary["Any_change"] = "True"
        storedHashes.pop("collective_hash")
        currentHashes.pop("collective_hash")
        #checks for keys in currentHashes to collectiveHashes
        #Can spot changes or no changes, and new files
        for key,value in currentHashes.items():
            if key in storedHashes.keys():
                if currentHashes.get(key) == storedHashes.get(key):
                    comparison_dictionary[key] = "No Modification"
                    print(f"{key}: {comparison_dictionary[key]}")
                else:
                    comparison_dictionary[key] = "Modified"
                    print(f"{key}: {comparison_dictionary[key]}")
            else:
                comparison_dictionary[key] = "Added"
                print(f"{key}: {comparison_dictionary[key]}")
        #Checks for keys in storedHashes in collectiveHashes
        #if a key is mising then it was deleted
        #deletions can not be detected in other comparison
        for key,value in storedHashes.items():
            if key not in currentHashes.keys():
                comparison_dictionary[key] = "Deleted"
                print(f"{key}: {comparison_dictionary[key]}")
    else:
        comparison_dictionary["Any_change"] = "False"
        print("No changes between new and baseline")


if __name__ == "__main__":
    start_up()
    compare_base_line(r"C:\Users\jmchi\PycharmProjects\File Integrity Monitor\Testing")
    update_base_line(r"C:\Users\jmchi\PycharmProjects\File Integrity Monitor\Testing")
    compare_base_line(r"C:\Users\jmchi\PycharmProjects\File Integrity Monitor\Testing")
#"90df6e3e21079a4f2151b569a316ccbd0188b6ece62593040c6d6b8abd3aac43"


