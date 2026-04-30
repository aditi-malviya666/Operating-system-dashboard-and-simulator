import customtkinter as ctk
import tkinter as tk
import random

class IOView:
    def __init__(self, parent, bg_card="#1e1e2e", text_color="#cdd6f4"):
        self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        lbl = ctk.CTkLabel(self.frame, text="Live Network Topology & Packets", font=ctk.CTkFont(size=24, weight="bold"), text_color=text_color)
        lbl.pack(pady=(10, 30), anchor="w")
        
        self.card = ctk.CTkFrame(self.frame, fg_color=bg_card, corner_radius=20)
        self.card.pack(fill="both", expand=True, ipadx=20, ipady=20)
        
        self.canvas = tk.Canvas(self.card, bg=bg_card, bd=0, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        
        # Localhost Server
        self.canvas.create_rectangle(100, 150, 250, 300, fill="#313244", outline="#8caaee", width=3)
        self.canvas.create_text(175, 225, text="Local PC", fill="#cdd6f4", font=("Segoe UI", 16, "bold"))
        
        # The Internet / WWW
        self.canvas.create_oval(600, 150, 750, 300, fill="#313244", outline="#a6e3a1", width=3)
        self.canvas.create_text(675, 225, text="Internet", fill="#cdd6f4", font=("Segoe UI", 16, "bold"))
        
        # Connection Pipes
        self.canvas.create_line(250, 200, 600, 200, fill="#585b70", width=4) # UP line
        self.canvas.create_line(600, 250, 250, 250, fill="#585b70", width=4) # DOWN line
        
        self.canvas.create_text(425, 180, text="Upload (TX)", fill="#f38ba8", font=("Segoe UI", 12))
        self.canvas.create_text(425, 270, text="Download (RX)", fill="#89b4fa", font=("Segoe UI", 12))
        
        self.packets = []
        self.animate_loop()

    def update_view(self, stats):
        up_rate = stats['net_sent']
        dn_rate = stats['net_recv']
        
        spawn_up = min(int(up_rate / 10), 5) + (1 if up_rate > 0 else 0)
        spawn_dn = min(int(dn_rate / 10), 5) + (1 if dn_rate > 0 else 0)
        
        for _ in range(spawn_up):
            if random.random() < 0.3:
                p = self.canvas.create_rectangle(250, 195, 260, 205, fill="#f38ba8", outline="")
                self.packets.append({"id": p, "dx": random.randint(3, 7), "target": 600, "dir": "up"})
                
        for _ in range(spawn_dn):
            if random.random() < 0.3:
                p = self.canvas.create_rectangle(590, 245, 600, 255, fill="#89b4fa", outline="")
                self.packets.append({"id": p, "dx": -random.randint(3, 7), "target": 250, "dir": "down"})

    def animate_loop(self):
        for pkt in self.packets[:]:
            self.canvas.move(pkt["id"], pkt["dx"], 0)
            coords = self.canvas.coords(pkt["id"])
            if not coords:
                self.packets.remove(pkt)
                continue
                
            x1 = coords[0]
            if pkt["dir"] == "up" and x1 >= pkt["target"]:
                self.canvas.delete(pkt["id"])
                self.packets.remove(pkt)
            elif pkt["dir"] == "down" and x1 <= pkt["target"]:
                self.canvas.delete(pkt["id"])
                self.packets.remove(pkt)
                
        self.frame.after(30, self.animate_loop)
