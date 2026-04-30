import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

class AnimatedGraph:
    def __init__(self, parent, title="Resource Usage", colors=["#3498db"], bg_color="#1e1e2e", fg_color="#cdd6f4", yrange=(0,100)):
        self.title = title
        self.colors = colors
        self.bg_color = bg_color
        self.fg_color = fg_color
        self.yrange = yrange

        plt.style.use('dark_background')
        
        self.figure, self.ax = plt.subplots(figsize=(4, 2.5))
        self.figure.patch.set_facecolor(self.bg_color)
        self.ax.set_facecolor(self.bg_color)
        
        for spine in self.ax.spines.values():
            spine.set_visible(False)
            
        # Remove tick lines (length=0) and X-axis labels for "floating" look
        self.ax.tick_params(colors=self.fg_color, labelsize=9, length=0)
        self.ax.set_xticks([])
        self.ax.set_title(self.title, color=self.fg_color, pad=15, fontsize=12, fontweight="bold")

        self.canvas = FigureCanvasTkAgg(self.figure, master=parent)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)

    def update_graph(self, data_list):
        if not data_list: return
        
        is_multi = isinstance(data_list[0], list) or isinstance(data_list[0], tuple)
        self.ax.clear()
        
        self.ax.set_facecolor(self.bg_color)
        for spine in self.ax.spines.values():
            spine.set_visible(False)
            
        self.ax.tick_params(colors=self.fg_color, labelsize=9, length=0)
        self.ax.set_xticks([])
        self.ax.set_title(self.title, color=self.fg_color, pad=15, fontsize=12, fontweight="bold")
        
        if self.yrange:
            self.ax.set_ylim(*self.yrange)
            
        x_data = list(range(len(data_list)))

        if is_multi:
            num_lines = len(data_list[0])
            for i in range(num_lines):
                y_data = [row[i] for row in data_list]
                c = self.colors[i % len(self.colors)]
                self.ax.plot(x_data, y_data, color=c, linewidth=2)
                self.ax.fill_between(x_data, y_data, color=c, alpha=0.15)
        else:
            y_data = data_list
            c = self.colors[0]
            self.ax.plot(x_data, y_data, color=c, linewidth=2.5)
            self.ax.fill_between(x_data, y_data, color=c, alpha=0.25)
            
        self.figure.tight_layout()
        self.canvas.draw()