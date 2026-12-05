import json
import os
from tkinter import ttk
from pathlib import Path

class StyleParser:
    def __init__(self):
        self.style = ttk.Style()

        self.script_path = Path(__file__).resolve().parent / "styles/style.json"
        if not self.script_path.exists():
            print("Unable to find style directory!!!")
            raise FileNotFoundError
        print("Style JSON found!")

    def load(self, style_name="main"):
        print("Loading Styles")

        with open(self.script_path) as file:
            data = json.load(file)

            if style_name == "main":
                chosen_theme = data[style_name]
            else:
                raise ValueError

        for name, opts in chosen_theme.items():

            if "font" in opts:
                opts["font"] = tuple(opts["font"])

            if "Canvas" in name:
                canvas
            print(self.style.configure(name, **opts))       # Sets up the styles

        print("Styles Loaded")

    def apply_root(self, root, theme_name="main"):
        print("Applying root...")
        with open(self.script_path) as file:
            data = json.load(file)
        print(data)
        root_options = data[theme_name].get("root", {})
        print(data[theme_name])
        print(data[theme_name].get("root",{}))
        root.configure(**root_options)
        print("Applied Root")
