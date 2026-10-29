# Bunch of random notes
###Important documentation

https://docs.python.org/3/builtins/exceptions.html

https://docs.python.org/3/library/os.html#os.stat_result

https://docs.python.org/3/library/pathlib.html#

https://docs.python.org/3/library/hashlib.html

https://www.w3resource.com/JSON/structures.php
           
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
new_file_path = directory_path / "coolNewFile.txt"
```
### JSON Learning

#### JSON file using list of objects
```json
{
  "employees": [
    {"id": 1, "name":  "Alice"},
    {"id": 2, "name":  "Todd"}
  ]
}
```
#### This should demonstrate some things for python dictionaries which will help for JSON handling
```python
def test():
    data = {
    "employees": [
        {"id": 1, "name":  "Alice"},
        {"id": 2, "name":  "Todd"}
    ]
    }
    #prints first list
    print(data.get("employees")[0])
    #prints first list's id value
    print(data.get("employees")[0].get("id"))
    #prints the ID value for every object in object list
    for object in data.get("employees"):
        print(object.get("id"))
    #adds another object to the object list 
    data.get("employees").append({"id": 3, "name": "Bobby"})
    print(data.get("employees"))
```
https://stackoverflow.com/questions/49099565/accessing-a-list-contained-in-a-json-object-with-python