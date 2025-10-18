from tkinter import Tk
from tkinter.ttk import Button
from close_combat import CloseCombat


class Calculator(Tk):
    def __init__(self):
        super().__init__()

        self.geometry('300x250')
        self.title('Main Window')
        close_combat_btn = Button(self, text='Close_Combat',
                                  command=self.close_combat, width=15)
        close_combat_btn.place(x=50, y=50)


    def close_combat(self):
        window = CloseCombat(self)
        window.grab_set()