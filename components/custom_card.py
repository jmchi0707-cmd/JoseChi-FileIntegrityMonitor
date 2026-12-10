from tkinter import *
from tkinter import ttk
class CustomCard(ttk.Frame):
        """
        (CLASS) CUSTOM CARD:
        Custom card for baselines
        """
        classAmount = 0
        def __init__(self, parent, selectedCard, chosenValue, *args, **kwargs):
            super().__init__(parent, *args, **kwargs)
            self.columnconfigure(0, weight=1)
            self.rowconfigure(0, weight=1)
            self.radio = ttk.Radiobutton(self, text=f"({CustomCard.classAmount})PATH: ", value=chosenValue, variable=selectedCard, style="Card.TRadiobutton")
            self.radio.pack(side=LEFT, anchor="w", expand=True)
            CustomCard.increment()


        def updateName(self, intext):
            self.radio.configure(text=intext)
            self.name = intext
            print("Applied Changes")

        def getName(self):
            return self.name

        def updatePath(self, path):
            self.path = path

        def getPath(self):
            return self.path

        @classmethod
        def increment(self):
            CustomCard.classAmount += 1

        @classmethod
        def decrement(self):
            CustomCard.classAmount -= 1
            #label = ttk.Label(self, text="PATH: ")
            #label.pack(side=LEFT, expand=True)


