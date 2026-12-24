import tkinter as tk
from pixels import draw_sprite, FARMER, HAT


class PageCreate(tk.Frame):

    def __init__(self, master, app):
        super().__init__(master, bg="#F9E79F")
        self.app = app
        self.build()


    def build(self):
        tk.Label(self, text="Farm", font=("Arial", 36, "bold"),
                 bg="#F9E79F", fg="#7E5109").pack(pady=(20, 10))
        tk.Label(self, text="Создание персонажа", font=("Arial", 18),
                 bg="#F9E79F", fg="#7E5109").pack(pady=(0, 20))

        self.hat_var = tk.BooleanVar()
        self.canvas = tk.Canvas(self, width=200, height=200, bg="#FDF2E9",
                                highlightthickness=2, highlightbackground="#7E5109")
        self.canvas.pack(pady=10)
        self.draw_preview()

        tk.Label(self, text="Имя персонажа:", font=("Arial", 14),
                 bg="#F9E79F", fg="#7E5109").pack(pady=(20, 4))

        self.name_entry = tk.Entry(self, font=("Arial", 12), justify="center")
        self.name_entry.insert(0, "Фермер")
        self.name_entry.pack(ipadx=10, ipady=4)

        tk.Checkbutton(self, text="Надеть шляпу", variable=self.hat_var,
                       command=self.draw_preview, font=("Arial", 12),
                       bg="#F9E79F", activebackground="#F9E79F",
                       selectcolor="white").pack(pady=10)

        self.start_btn = tk.Label(self, text="Начать игру", bg="#27AE60", fg="white", 
                                  font=("Arial", 16), padx=20, pady=10, cursor="hand2")
        self.start_btn.pack(pady=20)
        self.start_btn.bind("<Button>", self.start_game)

    def draw_preview(self):
        self.canvas.delete("all")
        if self.hat_var.get():
            draw_sprite(self.canvas, HAT, 44, 36, 8)
        else:
            draw_sprite(self.canvas, FARMER, 44, 36, 8)

    def start_game(self, event):
        name = self.name_entry.get().strip()
        if name == "":
            name = "Фермер"

        self.app.state.player_name = name
        self.start_btn.config(text="Загрузка...", bg="#F39C12")

        if hasattr(self.app, "show_farm"):
            self.after(200, self.app.show_farm)
        else:
            print("Имя героя:", name)