from tkinter import *
from tkinter import ttk
import tkinter.font as tkFont


class PomodoroTimer:
    def __init__(self, root) -> None:
        root.title("Pomodoro")
        mainframe = ttk.Frame(root, padding=(3, 3, 12, 12))
        mainframe.grid(column=0, row=0, sticky=(N, W, E, S))

        # Field for minute entry
        self.user_entry = StringVar()
        self.minutes_entry = ttk.Entry(mainframe, width=2, textvariable=self.user_entry)
        self.minutes_entry.grid(column=1, row=1, sticky=(W, E))
        self.minutes_entry.focus()
        

        # Start button
        ttk.Button(mainframe, text="Start", command=self.start_timer).grid(column=1, row=2, sticky=W)
        root.bind("<Return>", self.start_timer) # Enter starts the timer

        # Timer to be displayed
        self.timer = StringVar()
        self.timer_font = tkFont.Font(family="Arial", size=25)
        timer_label = ttk.Label(mainframe, textvariable=self.timer, font=self.timer_font)
        timer_label.grid(column=1, row=3, sticky=(W, E))


    def start_timer(self, *args):
        minutes = int(self.user_entry.get())
        self.timer.set(str(minutes))

root = Tk()
pomodoro_timer = PomodoroTimer(root)
root.mainloop()