import customtkinter as ctk
import tkinter as tk
import random

class SchedulerView:
    def __init__(self, parent, bg_card="#1e1e2e", text_color="#cdd6f4", accent="#a6e3a1"):
        self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        self.frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.grid = ctk.CTkFrame(self.frame, fg_color="transparent")
        self.grid.pack(fill="both", expand=True)
        self.grid.grid_columnconfigure(0, weight=1)
        self.grid.grid_columnconfigure(1, weight=1)
        self.grid.grid_rowconfigure(0, weight=1)
        
        # --- Left: Top Processes ---
        self.stats_frame = ctk.CTkFrame(self.grid, fg_color="transparent")
        self.stats_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        self.cpu_card = ctk.CTkFrame(self.stats_frame, fg_color=bg_card, corner_radius=20)
        self.cpu_card.pack(fill="x", pady=15, ipadx=10, ipady=10)
        
        ctk.CTkLabel(self.cpu_card, text="Top Processes", font=ctk.CTkFont(size=18, weight="bold"), text_color=text_color).pack(pady=(10, 10), padx=20, anchor="w")
        
        self.bars = []
        for i in range(5):
            row = ctk.CTkFrame(self.cpu_card, fg_color="transparent")
            row.pack(fill="x", pady=4, padx=10)
            name = ctk.CTkLabel(row, text="-", width=120, anchor="w", font=ctk.CTkFont(size=12, weight="bold"))
            name.pack(side="left", padx=5)
            prog = ctk.CTkProgressBar(row, height=12, progress_color=accent, fg_color="#313244")
            prog.pack(side="left", fill="x", expand=True, padx=5)
            prog.set(0)
            val = ctk.CTkLabel(row, text="0%", width=40, font=ctk.CTkFont(size=12))
            val.pack(side="right")
            self.bars.append((name, prog, val))
            
        # --- Right: Context Switch Animation ---
        self.anim_card = ctk.CTkFrame(self.grid, fg_color=bg_card, corner_radius=20)
        self.anim_card.grid(row=0, column=1, sticky="nsew", pady=15, padx=(10, 0))
        
        ctk.CTkLabel(self.anim_card, text="Live Context Switch Visualization", font=ctk.CTkFont(size=18, weight="bold"), text_color=text_color).pack(pady=10)
        
        self.canvas = tk.Canvas(self.anim_card, bg=bg_card, bd=0, highlightthickness=0, height=350)
        self.canvas.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.canvas.create_oval(180, 50, 280, 150, outline="#f38ba8", width=3, dash=(4,4))
        self.canvas.create_text(230, 100, text="CPU Core", fill="#f38ba8", font=("Segoe UI", 14, "bold"))
        
        self.canvas.create_rectangle(50, 250, 400, 320, outline="#89b4fa", width=2)
        self.canvas.create_text(230, 230, text="Ready Queue", fill="#89b4fa", font=("Segoe UI", 12))
        
        self.queue_items = []
        self.active_processes = []
        self.color_pool = ["#a6e3a1", "#f9e2af", "#cba6f7", "#94e2d5", "#fab387"]
        
        self.animate_loop()

    def update_view(self, processes):
        top5 = sorted(processes, key=lambda x: x['cpu_percent'], reverse=True)[:5]
        for i, proc in enumerate(top5):
            name, prog, val = self.bars[i]
            cpu = proc['cpu_percent']
            disp = proc['name'][:12] + ".." if len(proc['name']) > 12 else proc['name']
            name.configure(text=disp)
            prog.set(min(cpu / 100.0, 1.0))
            val.configure(text=f"{cpu}%")
            
        # Spawn dots waiting in the ready queue
        self.canvas.delete("queue_dots")
        for i in range(10):
            x = 70 + (i * 30)
            c = random.choice(self.color_pool)
            self.canvas.create_oval(x, 270, x+20, 290, fill=c, tags="queue_dots")
            
        # Issue a context switch: moving from ready queue into the CPU
        if random.random() < 0.8:
            sel_x = 70 + (random.randint(0, 9) * 30)
            col = random.choice(self.color_pool)
            
            p = self.canvas.create_oval(sel_x, 270, sel_x+15, 285, fill=col, outline="")
            self.active_processes.append({"id": p, "dx": (230-sel_x)/30, "dy": -5, "target_y": 100, "phase": "loading"})
        
    def animate_loop(self):
        for p in self.active_processes[:]:
            self.canvas.move(p["id"], p["dx"], p["dy"])
            coords = self.canvas.coords(p["id"])
            if not coords:
                self.active_processes.remove(p)
                continue
                
            y1 = coords[1]
            if p["phase"] == "loading" and y1 <= p["target_y"]:
                # Reached core, switch direction to leave
                p["phase"] = "leaving"
                p["dx"] = random.choice([-2, 2])
                p["dy"] = 6
                p["target_y"] = 350
                
            elif p["phase"] == "leaving" and y1 >= p["target_y"]:
                self.canvas.delete(p["id"])
                self.active_processes.remove(p)
                
        self.frame.after(30, self.animate_loop)