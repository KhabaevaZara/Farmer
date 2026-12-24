import tkinter as tk
from page_creator import PageCreate


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pixel Farm")
        self.geometry("400x560")
        self.resizable(False, False)
        self.state = type("State", (), {"player_name": "Фермер"})()
        PageCreate(self, self).pack(fill="both", expand=True)


if __name__ == "__main__":
    App().mainloop()