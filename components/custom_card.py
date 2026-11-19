from tkinter import *
from tkinter import ttk
class CustomCard(ttk.Frame):
        """
        (CLASS) CUSTOM CARD:
        Custom card for baselines
        """
        classAmount = 0
        def __init__(self, parent, selectedCard, *args, **kwargs):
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


