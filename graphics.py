# The Graphics Module
# 
# The goal of this python file is to allow the user to interact with the file monitoring system through the GUI interfaces for ease of use
# The Tools that will be used are the following:
#   1. TKinter Module
from tkinter import *
from tkinter import ttk

counter = 0
def increment():
    global counter
    counter += 1
    print(counter)

def handle_combo(event):
    match event.widget.get():
        case "Exit": 
            root_window = event.widget.winfo_toplevel()
            root_window.destroy()

def start_app():

    root = Tk()
    root.geometry("300x200")
    
    style = ttk.Style()
    style.theme_use("clam")
    root.grid_rowconfigure(0, weight=0)
    root.grid_rowconfigure(1, weight=1)
    root.grid_columnconfigure(0, weight=1)

    frames = []

    frames.append(ttk.Frame(root, padding=5))

    frames.append(ttk.Frame(root, padding=10))

    for index, frame in enumerate(frames):
        frame.grid(row=index, column=0, sticky="nsew", padx=1, pady=1)


    #ttk.Label(frames[0], text="Frame 1").grid(row=0, column=0)
    #ttk.Label(frames[1], text="Frame 2").grid(row=0,column=0)
    
    root.mainloop()


#    root = Tk()
#    root.geometry("300x200")
#    root.grid_rowconfigure(0, weight=1)
#    root.grid_columnconfigure(0, weight=1)
#
#    mainFrame = ttk.Frame(root, padding=0)
#    mainFrame.grid()
#
#    toolbar = ttk.Frame(mainFrame, padding=5)
#    toolbar.grid(column=0, row=0, sticky="nsew")
#
#    textframe = ttk.Frame(mainFrame, padding=10)
#    textframe.grid(column=0, row=1, sticky="nsew")
#
##sticky="nsew"
#    textframe.rowconfigure(0, weight=1)
#    textframe.columnconfigure(0, weight=1)
#
#    for x in range(10):
#        ttk.Button(toolbar, text=f"Button {x}", command=increment).pack(fill=BOTH, expand= True, side=RIGHT)
#
#    ttk.Style().configure("TLabel", padding=10, relief="flat", background="#000",foreground="#ccc")
#
#    ttk.Label(textframe, text="Grid 1").grid(column=0, row=0, sticky="nsew")
#    ttk.Label(textframe, text="Grid 2").grid(column=0, row=1, sticky="nsew")
#    ttk.Label(textframe, text="Grid 3").grid(column=0, row=2, sticky="nsew")
#    ttk.Label(textframe, text="Grid 4").grid(column=1, row=0, sticky="nsew")
#    ttk.Label(textframe, text="Grid 5").grid(column=1, row=1, sticky="nsew")
#    ttk.Label(textframe, text="Grid 6").grid(column=1, row=2, sticky="nsew")
#
#    root.mainloop()
3   #Examle code
    #ttk.Label(frm, text="Hello World!").grid(column=0, row=0)
    #btn = ttk.Button(frm, text="Quit", command=root.destroy)
    #btn.grid(column=1, row=0)
    #ttk.Style().configure("TButton", padding=6, relief="flat", background="#ccc")
    #print(btn.configure().keys())
    #print(set(btn.configure().keys()) - set(frm.configure().keys()))

def main():
    start_app()

main()
