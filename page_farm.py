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