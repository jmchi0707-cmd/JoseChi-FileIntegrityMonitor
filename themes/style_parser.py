import json
import os
from pathlib import Path

class StyleParser:
    def __init__(self):
        self.script_path = Path(__file__).resolve().parent / "styles/style.json"
        if not script_path.exists():
            print("Unable to find style directory!!!")
            raise FileNotFoundError

    def load_style(self, style_name="dark"):
        data = json.load(self.script_path)
        chosen_theme = data[style_name]
        for x in chosen_theme.keys()
            match x:
                case "buttons":
