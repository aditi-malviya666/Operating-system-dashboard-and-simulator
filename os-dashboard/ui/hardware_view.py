import customtkinter as ctk

class HardwareView:
    def __init__(self, parent, bg_card="#1e1e2e", text_color="#cdd6f4", accent="#f38ba8"):
        self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        lbl = ctk.CTkLabel(self.frame, text="Real-Time CPU Multi-Core Hardware Map", font=ctk.CTkFont(size=24, weight="bold"), text_color=text_color)
        lbl.pack(pady=(10, 30), anchor="w")
        
        self.card = ctk.CTkFrame(self.frame, fg_color=bg_card, corner_radius=20)
        self.card.pack(fill="both", expand=True, ipadx=20, ipady=20)
        
        self.core_boxes = []
        self.accent = accent
        self.initialized = False

    def init_grid(self, core_count):
        # Dynamically create grid based on OS logical processors
        import math
        cols = math.ceil(math.sqrt(core_count))
        
        self.grid = ctk.CTkFrame(self.card, fg_color="transparent")
        self.grid.pack(expand=True)
        
        for i in range(core_count):
            r = i // cols
            c = i % cols
            
            box = ctk.CTkFrame(self.grid, width=120, height=140, fg_color="#313244", corner_radius=15)
            box.grid(row=r, column=c, padx=15, pady=15)
            box.grid_propagate(False) # lock size
            
            title = ctk.CTkLabel(box, text=f"Core {i}", font=ctk.CTkFont(size=14, weight="bold"), text_color="#a6adc8")
            title.pack(pady=(10, 5))
            
            # The liquid fill bar (vertical)
            prog = ctk.CTkProgressBar(box, width=30, height=60, orientation="vertical", progress_color=self.accent, fg_color="#181825")
            prog.pack(pady=5)
            prog.set(0)
            
            val = ctk.CTkLabel(box, text="0%", font=ctk.CTkFont(size=14, weight="bold"))
            val.pack(pady=(0, 5))
            
            self.core_boxes.append((prog, val))
            
        self.initialized = True

    def update_view(self, stats):
        cores = stats.get('cpu_cores', [])
        
        if not self.initialized and len(cores) > 0:
            self.init_grid(len(cores))
            
        for i, usage in enumerate(cores):
            if i < len(self.core_boxes):
                prog, val = self.core_boxes[i]
                prog.set(usage / 100.0)
                val.configure(text=f"{usage:.1f}%")
