# The Graphics Module
# by Ilan Ascencio
# The goal of this python file is to allow the user to interact with the file monitoring system through the GUI interfaces for ease of use
# The Tools that will be used are the following:
from tkinter import *
from tkinter import ttk
from tkinter import filedialog
import json
import random

# Test Method
def test():
    """
    TEST METHOD:
    A simple method to test features that have any actions such as buttons
    """
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    RESET = "\033[0m"
    print(f"{random.choice([RED,GREEN,YELLOW])}Test{RESET}")

# Starts the application creation process
def application():
    """
    APPLICATION METHOD:
    Handles all the application setup and logic
    """
    # Important Variables
    folder_path_storage = {}
    frames = []
    baselines = []

    # Window setup
    print("Appstart")
    root = Tk()
    print("Root created")
    root.title("File Integrity Monitor")
    root.geometry("500x320")
    root.grid_rowconfigure(0, weight=1)
    root.grid_rowconfigure(1, weight=0)
    root.grid_rowconfigure(2, weight=1)
    root.grid_columnconfigure(0, weight=1)

    # Updaters
    def update():
        print("update")
        update()

    def handle_add():
        print("Add")
        baselines.append(ttk.Label(frames[2],text="Baseline"))
        baselines[len(baselines)-1].pack()
        update()

    def handle_remove():
        print("Remove")
        temp = baselines.pop()
        temp.destroy()
        update()

    def handle_next():
        print("Next")
        update()

    def handle_prev():
        print("Prev")
        update()

    def handle_folder_path_get():
        """
        HANDLE FOLDER PATH METHOD:
        This method handles the folder path when picked with open function file explorer
        Once a folder is picked it will save the path in the folder_path_storage
        """
        print("Getting Folder")
        path = filedialog.askdirectory()
        if path:
            folder_path_storage["path"] = path
            path = str(path).split("/")[::-1]
            status_label.config(text=f"{path[0]}")
            print(f"Variable updated securely: {folder_path_storage['path']}")
        else:
            status_label.config(text=f"None")
    # Style setup
    #style = ttk.Style()
    #style.configure("status.TLabel", foreground="white", background="black")
    #style.configure("status2.TLabel", foreground="#0FFF50", background="black")
    #style.configure("retrocolor.TFrame", foreground="white", background="black")

    # Menubar Setup
    menubar = Menu(root)    # Apply Menu to the root window
    file_menu = Menu(menubar, tearoff=0)    # Apply menu items to the menubar
    file_menu.add_command(label="New")  # Add a menu item named "New"
    file_menu.add_command(label="Open Folder", command=handle_folder_path_get)    # Adda menut item named "Open" with logic
    file_menu.add_separator()
    file_menu.add_command(label="Save")
    file_menu.add_command(label="Save as")
    file_menu.add_separator()
    file_menu.add_command(label="Exit", command=root.destroy)
    menubar.add_cascade(label="File", menu=file_menu)
    root.config(menu=menubar)
    
    # Frame setup
    frames.append(ttk.Frame(root, padding=10))
    frames.append(ttk.Frame(root, padding=10, relief= "groove", style = ""))
    frames.append(ttk.Frame(root, padding=10))
    for index, frame in enumerate(frames):
        frame.grid(row=index, column=0, sticky="nsew", padx=0, pady=0)

    label = ttk.Label(frames[1], text="Folder Selected:")
    status_label = ttk.Label(frames[1], text="None")
    label.pack(side=LEFT, fill=BOTH, expand=False)
    status_label.pack(side=LEFT, fill=BOTH, expand=True)

    #for posY in range(2):
    #for posX in range(4):
    buttonNext = ttk.Button( frames[1],text = "Next", command=handle_next)
    buttonNext.pack(side=LEFT, expand=False)
    buttonPrev = ttk.Button( frames[1],text = "Prev", command=handle_prev)
    buttonPrev.pack(side=LEFT, expand=False)
    buttonAdd = ttk.Button( frames[1],text = "Add", command=handle_add)
    buttonAdd.pack(side=LEFT, expand=False)
    buttonSub = ttk.Button( frames[1],text = "Remove", command=handle_remove)
    buttonSub.pack(side=LEFT, expand=False)
    #button.grid(row=posY, column=posX, sticky="nsew", padx=10, pady=10)
    #frames[2].grid_rowconfigure(posY, weight=1)
    #frames[2].grid_columnconfigure(posX, weight=1)
    
    # Start Application
    root.mainloop()
def main():
    application()

main()
