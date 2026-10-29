# Bunch of random notes
###Important documentation

https://docs.python.org/3/builtins/exceptions.html

https://docs.python.org/3/library/os.html#os.stat_result

https://docs.python.org/3/library/pathlib.html#

https://docs.python.org/3/library/hashlib.html

### Looping an entire Directory and hashing and printing each file
```python
monitor_directory_path = Path(str(input("Input path of Directory to Monitor: ")))
for child in monitor_directory_path.iterdir():
     if child.is_file():
         with open(child,"rb") as file:
             digest = hashlib.file_digest(file, "sha256")
             print(digest.hexdigest())
```
##e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 - Empty
##5cac0a318669fadfee734fb340a5f5b70b428ac57a9f4b109cb6e150b2ba7e57 - 12321

Two different hashes one with **test.txt** being empty and having 12321
### How to concatenate an existing path
```python
#This creates the path to a new file for an already existing directory
new_file_path = directory_path / "coolNewFile" / ".txt"
```
