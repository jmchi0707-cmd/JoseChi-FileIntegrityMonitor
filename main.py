import hashlib
import json
from pathlib import Path
scriptDirectoryPath =  Path(__file__).resolve().parent
monitorDirectoryPath = Path(str(input("Input path of Directory to Monitor: ")))

for child in monitorDirectoryPath.iterdir():
    print(child)
hasher = hashlib.new("SHA256")
