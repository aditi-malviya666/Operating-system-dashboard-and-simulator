import customtkinter as ctk
import tkinter as tk
import random

class SystemCallView:
    def __init__(self, parent, bg_card="#1e1e2e", text_color="#cdd6f4", accent1="#89b4fa", accent2="#f38ba8", accent3="#f9e2af"):
        self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Top Stats
        self.stats_frame = ctk.CTkFrame(self.frame, fg_color=bg_card, corner_radius=20)
        self.stats_frame.pack(fill="x", pady=10, ipady=15)
        self.stats_frame.grid_columnconfigure((0, 1), weight=1)
        
        self.ctx_lbl = ctk.CTkLabel(self.stats_frame, text="Ctx Switches: 0", font=ctk.CTkFont(size=20, weight="bold"), text_color=accent1)
        self.ctx_lbl.grid(row=0, column=0, pady=10)
        
        self.int_lbl = ctk.CTkLabel(self.stats_frame, text="Interrupts: 0", font=ctk.CTkFont(size=20, weight="bold"), text_color=accent2)
        self.int_lbl.grid(row=0, column=1, pady=10)
        
        # Bottom Animation
        self.anim_card = ctk.CTkFrame(self.frame, fg_color=bg_card, corner_radius=20)
        self.anim_card.pack(fill="both", expand=True, pady=10)
        
        ctk.CTkLabel(self.anim_card, text="Live Target Execution (User <-> Kernel)", font=ctk.CTkFont(size=18, weight="bold"), text_color=text_color).pack(pady=10)
        
        self.canvas = tk.Canvas(self.anim_card, bg=bg_card, bd=0, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Draw User space and Kernel space domains using outlines for cleaner look
        self.canvas.create_rectangle(50, 40, 800, 160, fill="#313244", outline="", tags="bg")
        self.canvas.create_text(425, 100, text="USER MODE", fill="#cdd6f4", font=("Segoe UI", 24, "bold"))
        
        self.canvas.create_rectangle(50, 210, 800, 330, fill="#181825", outline="", tags="bg")
        self.canvas.create_text(425, 270, text="KERNEL MODE", fill="#f38ba8", font=("Segoe UI", 24, "bold"))
        
        # System Call Boundary
        self.canvas.create_line(50, 185, 800, 185, dash=(4,4), fill="#f9e2af", width=2)
        
        self.bullets = []
        self.accent1 = accent1
        self.accent3 = accent3
        self.animate_loop()

    def update_view(self, stats):
        self.ctx_lbl.configure(text=f"Ctx Switches: {stats['ctx_switches']:,}")
        self.int_lbl.configure(text=f"Hardware Interrupts: {stats['interrupts']:,}")
        
        for _ in range(random.randint(1, 4)):
            x = random.randint(100, 750)
            if random.random() < 0.5:
                # Kernel -> User (RET)
                b = self.canvas.create_oval(x, 210, x+10, 220, fill=self.accent1, outline="")
                self.bullets.append({"id": b, "dx": 0, "dy": -6, "target_y": 140})
            else:
                # User -> Kernel (SYSCALL)
                b = self.canvas.create_oval(x, 150, x+10, 160, fill=self.accent3, outline="")
                self.bullets.append({"id": b, "dx": 0, "dy": 6, "target_y": 230})
                
    def animate_loop(self):
        for b in self.bullets[:]:
            self.canvas.move(b["id"], b["dx"], b["dy"])
            coords = self.canvas.coords(b["id"])
            if not coords:
                self.bullets.remove(b)
                continue
                
            y1 = coords[1]
            if b["dy"] > 0 and y1 >= b["target_y"]:
                self.canvas.delete(b["id"])
                self.bullets.remove(b)
            elif b["dy"] < 0 and y1 <= b["target_y"]:
                self.canvas.delete(b["id"])
                self.bullets.remove(b)
                
        self.frame.after(30, self.animate_loop)