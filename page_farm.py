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
        self.plot_rects = {}
        pad = 10
        gap = 10
        for r in range(3):
            for c in range(3):
                x1 = pad + c * (self.plot_size + gap)
                y1 = pad + r * (self.plot_size + gap)
                x2 = x1 + self.plot_size
                y2 = y1 + self.plot_size
                tag = f"plot_{r}_{c}"
        self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill="#8B4513", outline="#5D3A1A", width=2,
                    tags=(tag,), cursor="hand2"
                )
        self.canvas.tag_bind(
            tag, "<Button>",
            lambda e, rr=r, cc=c: self.click_plot(rr, cc)
                )
        
        self.plot_rects[(r, c)] = (x1, y1)
        self.stats_label = tk.Label(
            self, text="", font=("Arial", 14, "bold"),
            bg="#F9E79F", fg="#7E5109"
        )
        self.stats_label.pack(pady=(8, 4))
        self.update_stats()

        tk.Label(
            self, text="Кликни по грядке: посадить → вырастет → собрать урожай",
            font=("Arial", 10), bg="#F9E79F", fg="#7E5109"
        ).pack(pady=(0, 10))


    def update_header(self):
        self.header.config(text=f"Ферма · {self.app.state.player_name}")

    def update_stats(self):
        self.stats_label.config(text=f"Монеты: {self.app.state.coins}")

    def click_plot(self, r, c):
        stage = self.plots[r][c]
        if stage == 0:                     
            self.plots[r][c] = 1
            self.draw_plot(r, c)
            self.schedule_grow(r, c)
        elif stage == 3:                   
            self.app.state.coins += 10
            self.plots[r][c] = 0
            self.draw_plot(r, c)
            self.update_stats()


    def schedule_grow(self, r, c):
        key = (r, c)
        if key in self.grow_timers:
            try:
                self.after_cancel(self.grow_timers[key])
            except Exception:
                pass
        self.grow_timers[key] = self.after(
            GROW_TIME, lambda: self.advance(r, c)
        )
    def advance(self, r, c):
        stage = self.plots[r][c]
        if stage == 0 or stage >= 3:
            return
        self.plots[r][c] = stage + 1
        self.draw_plot(r, c)
        if self.plots[r][c] < 3:
            self.schedule_grow(r, c)
        else:
            self.grow_timers.pop((r, c), None)

    def draw_plot(self, r, c):
        stage = self.plots[r][c]
        x1, y1 = self.plot_rects[(r, c)]
        tag = f"sprite_{r}_{c}"
        plot_tag = f"plot_{r}_{c}"
        self.canvas.delete(tag)
        if stage == 0:
            return
        sprite = PLOT_SPRITES[stage]
        pixel = 10
        sprite_w = len(sprite[0]) * pixel
        sprite_h = len(sprite) * pixel
        sx = x1 + (self.plot_size - sprite_w) // 2
        sy = y1 + (self.plot_size - sprite_h) // 2
        for row, line in enumerate(sprite):
            for col, ch in enumerate(line):
                color = PALITRA.get(ch)
                if color is None:
                    continue
                px1 = sx + col * pixel
                py1 = sy + row * pixel
                self.canvas.create_rectangle(
                    px1, py1, px1 + pixel, py1 + pixel,
                    fill=color, outline=color,
                    tags=(tag, plot_tag)
                )
                
    def destroy(self):
        for timer in self.grow_timers.values():
            try:
                self.after_cancel(timer)
            except Exception:
                pass
        self.grow_timers.clear()
        super().destroy()