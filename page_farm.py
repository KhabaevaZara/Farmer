import tkinter as tk
from pixels import PLOT_SPRITES, PALITRA

GROW_TIME = 3000  


class PageFarm(tk.Frame):

    def __init__(self, master, app):
        super().__init__(master, bg="#F9E79F")
        self.app = app
        self.plots = [[0] * 3 for _ in range(3)] 
        self.grow_timers = {}
        self.plot_size = 100
        self.build()

    def build(self):
        self.header = tk.Label(
            self, text="", font=("Arial", 16, "bold"),
            bg="#F9E79F", fg="#7E5109"
        )
        self.header.pack(pady=(12, 8))
        self.update_header()

        self.canvas = tk.Canvas(
            self, width=360, height=360, bg="#AED6F1",
            highlightthickness=2, highlightbackground="#7E5109"
        )
        self.canvas.pack(pady=8)
