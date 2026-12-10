# The Graphics Module
# by Ilan Ascencio
# The goal of this python file is to allow the user to interact with the file monitoring system through the GUI interfaces for ease of use
# The Tools that will be used are the following:
from tkinter import *
from tkinter import ttk
import tkinter as tk
from tkinter import filedialog
from tkinter.scrolledtext import ScrolledText
import json
import random
import Logic as logic
from pathlib import Path
from themes import StyleParser
from components import CustomCard
from components import StyleDialog
from tkinter import messagebox


    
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
    # Startup Check
    script_directory_path =  Path(__file__).resolve().parent
    logic.start_up()

    # Important Variables
    info = "None"
    folder_path_storage = {}
    displays = []
    baselines = {}

    # Window setup
    print("Appstart")
    root = Tk()
    print("Root created")
    root.title("File Integrity Monitor")

    win_width = 400
    win_height = 320

    # Calculate center coordinates
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = int((screen_width / 2) - (win_width / 2))
    y = int((screen_height / 2) - (win_height / 2))

    root.geometry(f"{win_width}x{win_height}+{x}+{y}")

    root.grid_rowconfigure(0, weight=0)
    root.grid_rowconfigure(1, weight=0)
    root.grid_rowconfigure(2, weight=0)
    root.grid_rowconfigure(3, weight=1)
    root.grid_columnconfigure(0, weight=1)
    root.grid_columnconfigure(1, weight=0)


    # Current Selected Baseline
    selectedCard = StringVar(value="")

    # Set up style for GUI
    style = StyleParser()
    style.load()
    style.apply_root(root)

    # Updaters
    def update():
        """
        (METHOD) UPDATE:
        Check JSON Files For Changes in Data and such
        If changes are made change the baseline display
        """

        # Clear lists
        for x in baselines.keys():
            baselines[x].destroy()

        baselines.clear()
        # Load the registry for info
        registry = logic.load_registry()
        #paths = [directory["path"] for directory in registry["directories"]]
        # List of baslines in JSON
        temp_baselines  = [ folder for folder in registry["directories"] ]
        print(registry)
        for base in temp_baselines:
            card = CustomCard(frameCanvas, selectedCard, base["name"], relief="groove", borderwidth=2, style="Default.TFrame")
            card.updateName(base["name"])
            card.updatePath(base["path"])
            baselines[base["name"]] = card
            baselines[base["name"]].pack(fill="x", expand=True)

        print("update")

    def on_mouse_wheel(event):
        """
        (METHOD) ON MOUSE WHEEL:
        Allows the usage of the scroll wheel on the scrollbar
        """
        print("Mouse wheel moved")
        canvas.yview_scroll(-int(event.delta / 120), "units")

    def config_scroll_region(event):
        """
        (METHOD) CONFIGURE SCROLL REGION:
        Configures the scroll region when new elements are made
        """
        print("Scroll region")
        canvas.configure(scrollregion=canvas.bbox("all"))

    def configureCanvasWidth(event):
        """
        (METHOD) CONFIGURE CANVAS WIDTH:
        Configures the canvas width when the pane is resized
        """
        print("Canvas width")
        canvas.itemconfigure(canvasWindow, width=event.width)

    def validate_handler():
        selected_name = selectedCard.get()

        if not selected_name:
            print("No Card Selected")
            return
        
        path = baselines[selected_name].getPath()
        print(path)

        if logic.check_baseline_exist(selected_name):

            compare = logic.compare_base_line(path)

            if compare["Any_change"]:
                temp = f"{selected_name}:\n"

                for x in compare.items():
                    temp += str(x) + "\n"

                info_label.configure(state ='normal')
                info_label.delete("1.0", tk.END)
                info_label.insert(tk.INSERT, temp)
                info_label.configure(state ='disabled')
            else:
                info_label.configure(state ='normal')
                info_label.delete("1.0", tk.END)
                info_label.insert(tk.INSERT, "None")
                info_label.configure(state ='disabled')

            #print(f"Validated for {selected_name}")
            #print(f"Hashes: {compare}")
            print(logic.load_registry())
        else:
            print("Failed")

    def snap_handler():
        selected_name = selectedCard.get()
        
        if not selected_name:
            print("No Card Selected")
            return

        path = baselines[selected_name].getPath()
        print(path)
        
        if logic.check_baseline_exist(selected_name):
            logic.update_base_line(path)
            print(f"Updated snapshot for {selected_name}")
            print(logic.load_registry())
        else:
            print("Failed")

    def add_handler():
        """
        (METHOD) ADD HANDLER:
        Handles the addition of a new baseline
        If a baseline exists do nothing
        If a baseline does exist create and add to json
        If any changes update the display
        """
        print("Add")
        # Get directory and check if valid
        try:
            path = logic.check_path_validity("dir",filedialog.askdirectory())
        except ValueError as e:
            print(e)
        except TypeError as e:
            print(e)
        except FileExistsError as e:
            print(e)
        except IsADirectoryError as e:
            print(e)
        except FileNotFoundError as e:
            print(e)
        except Exception:
            print("Unknown Error Found")
        finally:
            print("Try Catch End")

        # Check if baselines exists already
        if logic.check_baseline_exist(str(path)):
            # Baseline already exists
            print("Baseline already exists")
            messagebox.showinfo(title="INFO", message="Baseline Already Exists")
        else:
            # Baseline doesn't exist
            logic.save_new_base_line(path)  # Add the new baseline
            messagebox.showinfo(title="INFO", message="Baseline Added")

        #card = CustomCard(frameCanvas, selectedCard, relief="groove", borderwidth=2, style="Default.TFrame")
        #baselines.append((card,data))
        #print(card)
        #baselines[len(baselines)-1][0].pack(fill="x", expand=True)
        # Inform me
        print("Code has passed")

        update()

    def remove_handler():
        """
        (METHOD) REMOVE HANDLER:
        Handles the remove of a baseline
        """
        print("Remove")
        selected_name = selectedCard.get()

        if not selected_name:
            print("No card selected")
            return

        print(selected_name)
        if logic.check_baseline_exist(selected_name):
            print(selected_name)
            logic.delete_base_line(baselines[selected_name].getPath())
            temp = baselines.pop(selected_name)
            temp.destroy()

            print("Done")
            update()
        else:
            print("Failed")
        #temp = baselines.pop()
        #CustomCard.decrement()

    def next_handler():
        """
        (METHOD) NEXT HANDLER:

        """
        print("Next")
        update()

    def prev_handler():
        """
        (METHOD) PREV HANDLER:

        """
        print("Prev")
        update()

#    def folder_get_handler():
#        """
#        Currently Inoperable Due to Main being in a different branch
#        (METHOD) HANDLE FOLDER PATH METHOD:
#        This method handles the folder path when picked with open function file explorer
#        Once a folder is picked it will save the path in the folder_path_storage
#        """
#        print("Getting Folder...")
#        path = None
#        try:
#            # Ask user for folder
#            path = logic.check_path_validity("dir",filedialog.askdirectory())
#            print("Attained path...")
#
#            # Check if baseline for folder exists
#            if logic.check_baseline_exist(str(path.name)):
#                # Inform already existing baseline
#                s = "Already has this baseline"
#                print(s)
#                messagebox.showinfo(title="Creating baseline", message=s)
#            else:
#                # Create if doesn't exist
#                s = "Creating new baseline"
#                print(s)
#                messagebox.showinfo(title="Creating baseline", message=s)
#
#
#            # Return the path variable to user
#            return path
#
#        except ValueError as e:
#            print(e)
#            messagebox.showwarning(title="Error", message=str(e))
#
#        except TypeError as e:
#            print(e)
#            messagebox.showwarning(title="Error", message=str(e))
#
#        except FileExistsError as e:
#            print(e)
#            messagebox.showwarning(title="Error", message=str(e))
#
#        except IsADirectoryError as e:
#            print(e)
#            messagebox.showwarning(title="Error", message=str(e))
#
#        except FileNotFoundError as e:
#            print(e)
#            messagebox.showwarning(title="Error", message=str(e))
#
#        except Exception as e:
#            print("Unknown Error has occurred")
#            messagebox.showwarning(title="Error", message=str(e))
#
#        finally:
#            status_label.config(text=f"{path if path else "None"}")

    def option_handler():
        temp_dialog = StyleDialog(root)

#    Menubar Setup
#    menubar = Menu(root)    # Apply Menu to the root window
#    file_menu = Menu(menubar, tearoff=0)    # Apply menu items to the menubar
#    file_menu.add_command(label="New")  # Add a menu item named "New"
#    file_menu.add_command(label="Open Folder", command=folder_get_handler)    # Adda menut item named "Open" with logic
#    file_menu.add_separator()
#    file_menu.add_command(label="Save")
#    file_menu.add_command(label="Save as")
#    file_menu.add_separator()
#    file_menu.add_command(label="Options", command=option_handler)
#    file_menu.add_command(label="Exit", command=root.destroy)
#    menubar.add_cascade(label="File", menu=file_menu)
#    option_menu = Menu(menubar, tearoff = 0)
#    root.config(menu=menubar)
    
    # Display setup
    frame1 = ttk.Frame(root, padding=10, style="Default.TFrame")
    frame2 = ttk.Frame(root, padding=10, relief= "groove", style = "Default.TFrame")
    frame3 = ttk.Frame(root, padding=10, relief= "groove", style = "Default.TFrame")

    canvas = Canvas(root, highlightthickness=0)
    scrollbarCanvas = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbarCanvas.set)
    scrollbarCanvas.grid(row=3, column=1, sticky="ns")
    frameCanvas = ttk.Frame(canvas, padding=10)

    for index, widget in enumerate([frame1,frame2,frame3,canvas]):
        widget.grid(row=index, column=0, sticky="nsew", padx=0, pady=0)

    canvasWindow = canvas.create_window((0,0), window=frameCanvas, anchor="nw")
    frameCanvas.bind("<Configure>", config_scroll_region)
    canvas.bind("<Configure>", configureCanvasWidth)
    canvas.bind_all("<MouseWheel>", on_mouse_wheel)
    
    # FRAME 1 CONTENT
    label = ttk.Label(frame1, text="INFORMATION:", style="Fancy.TLabel")
    info_label = ScrolledText(frame1, width=40, height=4)
    info_label.insert(tk.INSERT, "None")
    info_label.configure(state ='disabled')
    label.pack(fill=BOTH, expand=False)
    info_label.pack(side=LEFT, fill=BOTH, expand=True)


    # FRAME 2 CONTENT
    #label = ttk.Label(frame2, text="OPERATIONS")
    #label.pack(side=LEFT, fill=BOTH, expand=True)
    #status_label.pack(side=LEFT, fill=BOTH, expand=True)

    #buttonNext = ttk.Button( frame2,text = "Check", command=next_handler)
    buttonValid = ttk.Button( frame2,text = "Validate", command=validate_handler)
    buttonSnap = ttk.Button( frame2,text = "Snap", command=snap_handler)
    #buttonSub = ttk.Button( frame2,text = "Delete", command=remove_handler)
    
    for widget in {buttonSnap, buttonValid}:
        widget.pack(side=LEFT, expand=True, anchor="center")
    # FRAME 3 CONTENT
    label = ttk.Label(frame3, text="Folder Selected:")
    #status_label = ttk.Label(frame3, text="None")
    label.pack(side=LEFT, fill=BOTH, expand=False)
    #status_label.pack(side=LEFT, fill=BOTH, expand=True)

    buttonAdd = ttk.Button( frame3,text = "Add", command=add_handler)
    buttonAdd.pack(side=LEFT, expand=False)
    buttonSub = ttk.Button( frame3,text = "Remove", command=remove_handler)
    buttonSub.pack(side=LEFT, expand=False)
    
    # Start Application
    update()
    root.mainloop()
def main():
    application()

main()
