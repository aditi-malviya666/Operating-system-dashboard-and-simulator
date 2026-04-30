import customtkinter as ctk

class PCBView:
    def __init__(self, parent, bg_card="#1e1e2e", text_color="#cdd6f4"):
        self.frame = ctk.CTkFrame(parent, fg_color=bg_card, corner_radius=20)
        self.frame.pack(fill="x", padx=20, pady=10)
        
        lbl = ctk.CTkLabel(self.frame, text="Active Process Control Block (PCB) Stats", font=ctk.CTkFont(size=20, weight="bold"), text_color=text_color)
        lbl.grid(row=0, column=0, columnspan=4, pady=(20, 20), padx=30, sticky="w")
        
        # Grid parameters
        self.labels = {}
        fields = [
            ("PID", 1, 0), ("Name", 1, 2),
            ("Status", 2, 0), ("User", 2, 2),
            ("CPU Usage", 3, 0), ("RAM Usage", 3, 2),
            ("Active Threads", 4, 0)
        ]
        
        for name, r, c in fields:
            # Key label
            ctk.CTkLabel(self.frame, text=f"{name}:", font=ctk.CTkFont(size=14, weight="bold"), text_color="#a6adc8").grid(row=r, column=c, padx=(30, 10), pady=10, sticky="e")
            
            # Value label
            vlbl = ctk.CTkLabel(self.frame, text="-", font=ctk.CTkFont(size=14), text_color=text_color)
            vlbl.grid(row=r, column=c+1, padx=10, pady=10, sticky="w")
            self.labels[name] = vlbl
            
        # Extra padding at bottom
        ctk.CTkFrame(self.frame, fg_color="transparent", height=10).grid(row=5, column=0)

    def update(self, p_dict):
        if not p_dict: return
        self.labels["PID"].configure(text=str(p_dict.get("pid", "-")))
        self.labels["Name"].configure(text=p_dict.get("name", "-"))
        self.labels["Status"].configure(text=str(p_dict.get("status", "-")).upper())
        self.labels["User"].configure(text=p_dict.get("user", "-"))
        self.labels["CPU Usage"].configure(text=f"{p_dict.get('cpu_percent', 0)}%")
        self.labels["RAM Usage"].configure(text=f"{p_dict.get('memory_percent', 0)}%")
        self.labels["Active Threads"].configure(text=str(p_dict.get("threads", "-")))