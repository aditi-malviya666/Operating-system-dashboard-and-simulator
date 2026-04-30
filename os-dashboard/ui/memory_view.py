import customtkinter as ctk
import tkinter as tk
import random

class MemoryView:
    def __init__(self, parent, bg_card="#1e1e2e", text_color="#cdd6f4", accent1="#89b4fa", accent2="#f38ba8"):
        self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        self.frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Split layout: Stats on left, Animation on right
        self.grid = ctk.CTkFrame(self.frame, fg_color="transparent")
        self.grid.pack(fill="both", expand=True)
        self.grid.grid_columnconfigure(0, weight=1)
        self.grid.grid_columnconfigure(1, weight=1)
        self.grid.grid_rowconfigure(0, weight=1)
        
        # --- Left: Stats ---
        self.stats_frame = ctk.CTkFrame(self.grid, fg_color="transparent")
        self.stats_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        self.vm_card = ctk.CTkFrame(self.stats_frame, fg_color=bg_card, corner_radius=20)
        self.vm_card.pack(fill="x", pady=(15, 5), ipadx=20, ipady=10)
        
        ctk.CTkLabel(self.vm_card, text="Physical RAM (Virtual Memory)", font=ctk.CTkFont(size=18, weight="bold"), text_color=text_color).pack(pady=(10, 10), anchor="w", padx=20)
        self.vm_progress = ctk.CTkProgressBar(self.vm_card, height=15, progress_color=accent1, corner_radius=10, fg_color="#313244")
        self.vm_progress.pack(fill="x", padx=20, pady=5)
        self.vm_lbl = ctk.CTkLabel(self.vm_card, text="Total: - | Used: -", font=ctk.CTkFont(size=13), text_color="#a6adc8")
        self.vm_lbl.pack(pady=(0, 10), anchor="w", padx=20)

        self.swap_card = ctk.CTkFrame(self.stats_frame, fg_color=bg_card, corner_radius=20)
        self.swap_card.pack(fill="x", pady=10, ipadx=20, ipady=10)
        
        ctk.CTkLabel(self.swap_card, text="Swap Memory (Paging Backing)", font=ctk.CTkFont(size=18, weight="bold"), text_color=text_color).pack(pady=(10, 10), anchor="w", padx=20)
        self.swap_progress = ctk.CTkProgressBar(self.swap_card, height=15, progress_color=accent2, corner_radius=10, fg_color="#313244")
        self.swap_progress.pack(fill="x", padx=20, pady=5)
        self.swap_lbl = ctk.CTkLabel(self.swap_card, text="Total: - | Used: -", font=ctk.CTkFont(size=13), text_color="#a6adc8")
        self.swap_lbl.pack(pady=(0, 10), anchor="w", padx=20)
        
        # --- Right: Paging Animation ---
        self.anim_card = ctk.CTkFrame(self.grid, fg_color=bg_card, corner_radius=20)
        self.anim_card.grid(row=0, column=1, sticky="nsew", pady=15, padx=(10, 0))
        
        ctk.CTkLabel(self.anim_card, text="Live Paging/Swapping Visualization", font=ctk.CTkFont(size=18, weight="bold"), text_color=text_color).pack(pady=10)
        
        self.canvas = tk.Canvas(self.anim_card, bg=bg_card, bd=0, highlightthickness=0, height=350)
        self.canvas.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Draw RAM and DISK boxes
        self.canvas.create_rectangle(50, 50, 150, 300, outline="#89b4fa", width=3)
        self.canvas.create_text(100, 35, text="RAM", fill="#89b4fa", font=("Segoe UI", 12, "bold"))
        
        self.canvas.create_rectangle(300, 50, 400, 300, outline="#f38ba8", width=3)
        self.canvas.create_text(350, 35, text="DISK (SWAP)", fill="#f38ba8", font=("Segoe UI", 12, "bold"))
        
        self.animation_items = []
        self.animate_loop()

    def update_view(self, stats):
        gb = 1024 ** 3
        
        vm_used = stats['memory_used'] / gb
        vm_tot = stats['memory_total'] / gb
        self.vm_progress.set(stats['memory_percent'] / 100.0)
        self.vm_lbl.configure(text=f"Used: {vm_used:.1f} GB / {vm_tot:.1f} GB")
        
        sw_used = stats['swap_used'] / gb
        sw_tot = stats['swap_total'] / gb
        sw_perc = stats['swap_percent']
        self.swap_progress.set(sw_perc / 100.0)
        self.swap_lbl.configure(text=f"Used: {sw_used:.1f} GB / {sw_tot:.1f} GB")
        
        # Spawn pages
        if random.random() < 0.3:
            is_swap_out = random.random() < 0.5
            if is_swap_out:
                item = self.canvas.create_rectangle(150, random.randint(100, 250), 170, 0, fill="#f9e2af", outline="")
                self.canvas.coords(item, 150, random.randint(100, 250), 170, random.randint(100, 250) + 10)
                self.animation_items.append({"id": item, "target_x": 300, "dx": 5, "type": "out"})
            else:
                y_pos = random.randint(100, 250)
                item = self.canvas.create_rectangle(280, y_pos, 300, y_pos+10, fill="#a6e3a1", outline="")
                self.animation_items.append({"id": item, "target_x": 150, "dx": -5, "type": "in"})
        
    def animate_loop(self):
        for anim in self.animation_items[:]:
            self.canvas.move(anim["id"], anim["dx"], 0)
            coords = self.canvas.coords(anim["id"])
            if not coords:
                self.animation_items.remove(anim)
                continue
                
            x1 = coords[0]
            if anim["type"] == "out" and x1 >= anim["target_x"]:
                self.canvas.delete(anim["id"])
                self.animation_items.remove(anim)
                if random.random() < 0.2:
                    self.canvas.create_rectangle(random.randint(310, 380), random.randint(60, 280), random.randint(310, 380)+8, random.randint(60, 280)+8, fill="#45475a")
            elif anim["type"] == "in" and x1 <= anim["target_x"]:
                self.canvas.delete(anim["id"])
                self.animation_items.remove(anim)
                
        self.frame.after(30, self.animate_loop)