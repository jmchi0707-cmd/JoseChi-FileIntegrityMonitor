from tkinter import *
from tkinter import ttk
from themes import StyleParser
class StyleDialog(Toplevel):
    def __init__(self, parent, title="Custom Dialog", style_manager=None):
        super().__init__(parent)
        self.title(title)
        self.geometry("500x500")
        self.resizable(False, False)
        self.result = None

        # Important variables
        self.style_manager = style_manager
        # Variables
        self.chosen_style = StringVar()
        

        self.transient(parent)
        self.grab_set()
        self.protocol("WM_DELETE_WINDOW", self.on_cancel)

        frame = ttk.Frame(self, padding=20)
        frame.pack(fill="both", expand=True)
        frame.grid_rowconfigure(0, weight=1)
        frame.grid_columnconfigure(0, weight=1)

        form = ttk.Frame(frame, padding = 20)
        form.grid(row = 0, column = 0, sticky="nsew")
        ttk.Label(form, text = "Options").pack(fill="x")
        ttk.Label(form, text = "Style").pack(anchor="w", fill="x", expand=True)
        ttk.Combobox(form, textvariable=self.chosen_style, values=("dark","light")).pack(anchor="w", fill="x", expand=True)
        #ttk.Entry(form).pack(anchor="w", fill="x", expand=True)
        ttk.Label(form, text = "Font Size").pack(anchor="w", fill="x", expand=True)
        ttk.Scale(form, from_=1, to=100).pack(anchor="w", fill="x", expand=True)
        labels_frame = ttk.Frame(form, height=10)
        labels_frame.pack(fill="x", padx=9, pady=(5,0))
        labels_frame.pack_propagate(False)

        for column in range(5):
            labels_frame.grid_columnconfigure(column, weight=1)

        ticks = [0, 25, 50, 75, 100]
        for column, val in enumerate(ticks):
            lbl = ttk.Label(labels_frame, text=str(val))
            lbl.grid(row=0, column=column, sticky="")

        buttons = ttk.Frame(frame, padding = 20)
        buttons.grid(row = 1, column = 0, sticky="nsew")
        ttk.Button(buttons, text="Cancel", command=self.on_cancel).pack(side="right")
        ttk.Button(buttons, text="Apply", command=self.on_apply).pack(side="right")
        ttk.Button(buttons, text="Save", command=lambda: print("Hello")).pack(side="right")

    def on_apply(self):
        # Package any custom data you want to return
        self.style_manager.load_style(self.chosen_style)


    def on_submit(self):
        # Package any custom data you want to return
        self.result = {
            "username": self.user_entry.get(),
            "role": self.role_combo.get()
        }
        self.destroy()

    def on_cancel(self):
        self.result = None
        self.destroy()
