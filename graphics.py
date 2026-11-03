# The Graphics Module
# by Ilan Ascencio
# The goal of this python file is to allow the user to interact with the file monitoring system through the GUI interfaces for ease of use
# The Tools that will be used are the following:
from tkinter import *
from tkinter import ttk
from tkinter import filedialog
import random

# Test Method and 
def test():
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    RESET = "\033[0m"
    print(f"{random.choice([RED,GREEN,YELLOW])}Test{RESET}")

# Starts the application creation process
def start_app():
   
    # Important Variables
    file_path_storage = {}
    frames = []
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

    # Handlers
    def handle_filepath_get():
        path = filedialog.askopenfilename()
        if path:
            file_path_storage["path"] = path
            status_label.config(text=f"{path}")
            print(f"Variable updated securely: {file_path_storage['path']}")
        else:
            status_label.config(text=f"None")

    # Style setup
    style = ttk.Style()
    style.configure("status.TLabel", foreground="white", background="black")
    style.configure("status2.TLabel", foreground="#0FFF50", background="black")
    style.configure("retrocolor.TFrame", foreground="white", background="black")

    # Menubar Setup
    menubar = Menu(root)
    file_menu = Menu(menubar, tearoff=0)
    file_menu.add_command(label="New")
    file_menu.add_command(label="Open", command=handle_filepath_get)
    file_menu.add_separator()
    file_menu.add_command(label="Save")
    file_menu.add_command(label="Save as")
    file_menu.add_separator()
    file_menu.add_command(label="Exit", command=root.destroy)
    menubar.add_cascade(label="File", menu=file_menu)
    root.config(menu=menubar)
    
    # Frame setup
    frames.append(ttk.Frame(root, padding=10))
    frames.append(ttk.Frame(root, padding=10, style="status.TLabel"))
    frames.append(ttk.Frame(root, padding=10, style="retrocolor.TFrame"))
    for index, frame in enumerate(frames):
        frame.grid(row=index, column=0, sticky="nsew", padx=0, pady=0)

    label = ttk.Label(frames[1], text="File Selected:", style="status.TLabel")
    status_label = ttk.Label(frames[1], text="None", style="status2.TLabel")
    label.pack(side=LEFT, fill=BOTH, expand=False)
    status_label.pack(side=LEFT, fill=BOTH, expand=True)

    for posY in range(2):
        for posX in range(4):
            button = ttk.Button( frames[2],text = f"Button{posX}", command=test, style="")
            button.grid(row=posY, column=posX, sticky="nsew", padx=10, pady=10)
            frames[2].grid_rowconfigure(posY, weight=1)
            frames[2].grid_columnconfigure(posX, weight=1)
    
    # Start Application
    root.mainloop()
def main():
    start_app()

main()
