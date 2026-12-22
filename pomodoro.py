from tkinter import *
from tkinter import ttk
import tkinter.font as tkFont


class PomodoroTimer:
    def __init__(self, root) -> None:
        root.title("Pomodoro")
        mainframe = ttk.Frame(root, padding=(20))
        mainframe.grid(column=0, row=0, sticky=(N, W, E, S))

        # Validate user input: digits only
        def validate_input(user_input):
            return user_input.isdigit() or user_input == ""
        self.check_wrapper = root.register(validate_input)
        
        # Field for minute entry
        self.user_entry = StringVar()
        ttk.Label(mainframe, text="Minutes: ").grid(column=1, row=1, sticky=W)
        self.minutes_entry = ttk.Entry(mainframe, width=2, textvariable=self.user_entry, validate="key", validatecommand=(self.check_wrapper, "%P"))
        self.minutes_entry.grid(column=2, row=1, sticky=(W, E))
        self.minutes_entry.focus()

        # Start button
        ttk.Button(mainframe, text="Start", command=self.start_timer).grid(column=1, row=2, sticky=W)
        root.bind("<Return>", self.start_timer) # Enter starts the timer

        # Timer to be displayed
        self.timer_text = StringVar()
        self.timer_font = tkFont.Font(family="Arial", size=25)
        self.default_timer_label = ttk.Label(mainframe, text="25:00", font=self.timer_font)
        self.timer_label = ttk.Label(mainframe, textvariable=self.timer_text, font=self.timer_font)
        self.default_timer_label.grid(column=1, row=3)

        # Error message for incorrect input
        self.error_message = StringVar()
        self.error_label = ttk.Label(mainframe, textvariable=self.error_message)


    def start_timer(self, *args):
        try:
            user_input_in_s = int(self.user_entry.get()) * 60
        except ValueError:
            self.error_message.set("Incorrect value. Enter a number of minutes.")
            self.error_label.grid(column=1, row=4)
        else:
            if user_input_in_s == 0:
                self.error_message.set("Value cannot be 0.")
                self.error_label.grid(column=1, row=4)
            else:
                self.error_label.grid_remove()
                minutes, seconds = divmod(user_input_in_s, 60)
                self.timer_text.set(f"{minutes:02d}:{seconds:02d}")
                self.timer_label.grid(column=1, row=3)
                # schedule first update
                root.after(1000, self.update_timer)

    def update_timer(self, *args):
        # get current time in seconds
        timer = self.timer_text.get()
        current_minutes = int(timer[:2])
        current_seconds = int(timer[3:5])
        current_seconds += current_minutes * 60

        # calculate next time and set timer label to it
        current_seconds -= 1
        next_minutes, next_seconds = divmod(current_seconds, 60)
        self.timer_text.set(f"{next_minutes:02d}:{next_seconds:02d}")
        # schedule next updates
        if current_seconds > 0:
            root.after(1000, pomodoro_timer.update_timer)

root = Tk()
pomodoro_timer = PomodoroTimer(root)
root.mainloop()