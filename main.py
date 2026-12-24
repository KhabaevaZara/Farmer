import tkinter as tk
from state import GameState


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pixel Farm")
        self.geometry("400x560")
        self.resizable(False, False)
        self.state = GameState()
        self.current_page = None
        self.show_creator()

    def show_creator(self):
        from page_creator import PageCreate
        self._switch(PageCreate)

    def show_farm(self):
        from page_farm import PageFarm
        self._switch(PageFarm)

    def _switch(self, page_cls):
        if self.current_page is not None:
            self.current_page.destroy()
        self.current_page = page_cls(self, self)
        self.current_page.pack(fill="both", expand=True)


if __name__ == "__main__":
    App().mainloop()