# The Graphics Module
# by Ilan Ascencio
# The goal of this python file is to allow the user to interact with the file monitoring system through the GUI interfaces for ease of use
# The Tools that will be used are the following:
from tkinter import *
from tkinter import ttk
from tkinter import filedialog
import json
import random
import temp_module as Logic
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
    # Important Variables
    folder_path_storage = {}
    displays = []
    baselines = []

    # Window setup
    print("Appstart")
    root = Tk()
    print("Root created")
    root.title("File Integrity Monitor")
    root.geometry("500x320")
    root.grid_rowconfigure(0, weight=0)
    root.grid_rowconfigure(1, weight=0)
    root.grid_rowconfigure(2, weight=0)
    root.grid_rowconfigure(3, weight=1)
    root.grid_columnconfigure(0, weight=1)
    root.grid_columnconfigure(1, weight=0)

    selectedCard = IntVar(value=-1)

    # Style setup
    style = ttk.Style()
    style.configure("Custom.TRadiobutton", font=("Segoe UI", 14, "bold"))
    style.configure("Custom.TLabel", font=("Segoe UI", 14, "bold"))
    #style.configure("status.TLabel", foreground="white", background="black")
    #style.configure("status2.TLabel", foreground="#0FFF50", background="black")
    #style.configure("retrocolor.TFrame", foreground="white", background="black")

    # Inner Class Objects
    #class Popup():

    class CustomCard(ttk.Frame):
        """
        (CLASS) CUSTOM CARD:
        Custom card for baselines
        """
        classAmount = 0
        def __init__(self, parent, *args, **kwargs):
            super().__init__(parent, *args, **kwargs)
            self.columnconfigure(0, weight=1)
            self.rowconfigure(0, weight=1)
            self.radio = ttk.Radiobutton(self, text=f"({CustomCard.classAmount})PATH: ", value=CustomCard.classAmount, variable=selectedCard, style="Custom.TRadiobutton")
            self.radio.pack(side=LEFT, anchor="w", expand=True)
            CustomCard.increment()

        def updateText(self, intext):
            self.radio.configure(text=intext)
            print("Applied Changes")
        @classmethod
        def increment(self):
            CustomCard.classAmount += 1

        @classmethod
        def decrement(self):
            CustomCard.classAmount -= 1
            #label = ttk.Label(self, text="PATH: ")
            #label.pack(side=LEFT, expand=True)

    # Updaters
    def update():
        """
        (METHOD) UPDATE:
        Check JSON Files For Changes in Data and such
        """
        for base in baselines:
            card = base[0]
            djson = base[1]
            card.updateText(djson["path"])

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

    def add_handler():
        """
        (METHOD) ADD HANDLER:
        Handles the addition of a new baseline
        """
        print("Add")
        path = ".//Testing//practice.json"
        data = {}

        try:
            with open(path) as file:
                data = json.load(file)
        except FileNotFoundError:
            print("Error: File not found")
        except json.JSONDecodeError:
            print("Error: JSON could not be decoded, invalid json format")

        card = CustomCard(frameCanvas, relief="groove", borderwidth=2)
        baselines.append((card,data))
        print(card)
        baselines[len(baselines)-1][0].pack(fill="x", expand=True)
        update()

    def remove_handler():
        """
        (METHOD) REMOVE HANDLER:
        Handles the remove of a baseline
        """
        print("Remove")
        temp = baselines.pop()
        CustomCard.decrement()
        temp[0].destroy()
        update()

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

    def folder_get_handler():
        """
        Currently Inoperable Due to Main being in a different branch
        (METHOD) HANDLE FOLDER PATH METHOD:
        This method handles the folder path when picked with open function file explorer
        Once a folder is picked it will save the path in the folder_path_storage
        """
        print("Getting Folder...")
        path = None
        try:
            path = Logic.check_path_validity("dir",filedialog.askdirectory())
            print("Attained path...")
            if Logic.check_baseline_exist(str(path.name)):
                print("Already has this baseline")
            else:
                print("Creating new baseline")

        except ValueError as e:
            print(e)
            messagebox.showwarning(title="Error", message=str(e))

        except TypeError as e:
            print(e)
            messagebox.showwarning(title="Error", message=str(e))

        except FileExistsError as e:
            print(e)
            messagebox.showwarning(title="Error", message=str(e))

        except IsADirectoryError as e:
            print(e)
            messagebox.showwarning(title="Error", message=str(e))

        except FileNotFoundError as e:
            print(e)
            messagebox.showwarning(title="Error", message=str(e))

        except Exception as e:
            print("Unknown Error has occurred")
            messagebox.showwarning(title="Error", message=str(e))

        finally:
            status_label.config(text=f"{path if path else "None"}")

    # Menubar Setup
    menubar = Menu(root)    # Apply Menu to the root window
    file_menu = Menu(menubar, tearoff=0)    # Apply menu items to the menubar
    file_menu.add_command(label="New")  # Add a menu item named "New"
    file_menu.add_command(label="Open Folder", command=folder_get_handler)    # Adda menut item named "Open" with logic
    file_menu.add_separator()
    file_menu.add_command(label="Save")
    file_menu.add_command(label="Save as")
    file_menu.add_separator()
    file_menu.add_command(label="Exit", command=root.destroy)
    menubar.add_cascade(label="File", menu=file_menu)
    root.config(menu=menubar)
    
    # Display setup
    frame1 = ttk.Frame(root, padding=10)
    frame2 = ttk.Frame(root, padding=10, relief= "groove", style = "")
    frame3 = ttk.Frame(root, padding=10, relief= "groove", style = "")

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
    label = ttk.Label(frame1, text="INFORMATION:", style="Custom.TLabel")
    status_label = ttk.Label(frame1, text="None")
    label.pack(fill=BOTH, expand=False)
    status_label.pack(side=LEFT, fill=BOTH, expand=True)


    # FRAME 2 CONTENT
    #label = ttk.Label(frame2, text="OPERATIONS")
    #label.pack(side=LEFT, fill=BOTH, expand=True)
    #status_label.pack(side=LEFT, fill=BOTH, expand=True)

    buttonNext = ttk.Button( frame2,text = "Check", command=next_handler)
    buttonPrev = ttk.Button( frame2,text = "Validate", command=prev_handler)
    buttonAdd = ttk.Button( frame2,text = "Open", command=add_handler)
    buttonSub = ttk.Button( frame2,text = "Delete", command=remove_handler)
    
    for widget in {buttonNext, buttonPrev, buttonAdd, buttonSub}:
        widget.pack(side=LEFT, expand=True, anchor="center")
    # FRAME 3 CONTENT
    label = ttk.Label(frame3, text="Folder Selected:")
    status_label = ttk.Label(frame3, text="None")
    label.pack(side=LEFT, fill=BOTH, expand=False)
    status_label.pack(side=LEFT, fill=BOTH, expand=True)

    buttonAdd = ttk.Button( frame3,text = "Add", command=add_handler)
    buttonAdd.pack(side=LEFT, expand=False)
    buttonSub = ttk.Button( frame3,text = "Remove", command=remove_handler)
    buttonSub.pack(side=LEFT, expand=False)
    
    # Start Application
    root.mainloop()
def main():
    Logic.start_up()
    application()

main()
