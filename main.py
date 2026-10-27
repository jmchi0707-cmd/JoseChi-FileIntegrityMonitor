import hashlib
import json
from contextlib import nullcontext`
from pathlib import Path
script_directory_path =  Path(__file__).resolve().parent

def new_user_detection():
    base_lines_directory = script_directory_path / "baselines" / ".json"
    if base_lines_directory.is_file():
        print("Existing Saves detected")
    else:
        print("New User Detected")
        print("Creating baselines.json")

#methods we probably gonna need
def scan_directory():
    return nullcontext
def save_base_line():
    return nullcontext
def load_read_base_line():
    return nullcontext
def compare_base_line():
    return nullcontext
#main method ig
def main():
    new_user_detection()

main()





