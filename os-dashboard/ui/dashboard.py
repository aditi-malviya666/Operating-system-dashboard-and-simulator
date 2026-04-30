import customtkinter as ctk

from core.cpu_monitor import get_system_stats, get_histories
from core.process_monitor import get_process_list

from ui.graph import AnimatedGraph
from ui.process_table import ProcessTable
from ui.scheduler_view import SchedulerView
from ui.memory_view import MemoryView
from ui.pcb_view import PCBView
from ui.system_call_view import SystemCallView
from ui.hardware_view import HardwareView
from ui.io_view import IOView

# --- Premium Color Palette (Catppuccin Mocha Inspired) ---
BG_MAIN = "#11111b"
BG_SIDEBAR = "#181825"
BG_CARD = "#1e1e2e"
TEXT_MAIN = "#cdd6f4"
TEXT_SUB = "#a6adc8"
ACCENT1 = "#89b4fa"
ACCENT2 = "#f38ba8"
ACCENT3 = "#a6e3a1"
ACCENT4 = "#f9e2af"

class Dashboard(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("OS Resource Controller - Interactive Edition")
        self.geometry("1400x900") # slightly wider
        self.configure(fg_color=BG_MAIN)
        
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        
        # --- Sidebar ---
        self.sidebar = ctk.CTkFrame(self, width=280, corner_radius=0, fg_color=BG_SIDEBAR)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(9, weight=1)
        
        self.title_label = ctk.CTkLabel(self.sidebar, text="OS Controller", 
                                        font=ctk.CTkFont(family="Segoe UI", size=26, weight="bold"), 
                                        text_color=ACCENT1)
        self.title_label.grid(row=0, column=0, padx=20, pady=(40, 40))
        
        # --- Content Area ---
        self.content_frame = ctk.CTkFrame(self, corner_radius=0, fg_color=BG_MAIN)
        self.content_frame.grid(row=0, column=1, sticky="nsew", padx=30, pady=30)
        
        self.frames = {}
        
        self.setup_overview()
        self.setup_hardware()
        self.setup_io()
        self.setup_processes()
        self.setup_memory()
        self.setup_scheduler()
        self.setup_syscalls()
        
        self.nav_buttons = []
        self.create_nav_button("Overview", "overview", 1)
        self.create_nav_button("Multi-Core Map", "hardware", 2)
        self.create_nav_button("Network Topology", "io", 3)
        self.create_nav_button("Process Manager", "processes", 4)
        self.create_nav_button("Memory & Swap", "memory", 5)
        self.create_nav_button("Thread States", "scheduler", 6)
        self.create_nav_button("System Calls", "syscalls", 7)
        
        self.show_frame("overview")
        self.update_data()
        
    def setup_overview(self):
        frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.frames["overview"] = frame
        frame.grid_rowconfigure((1, 2), weight=1)
        frame.grid_columnconfigure((0, 1), weight=1)
        
        lbl = ctk.CTkLabel(frame, text="System Overview", font=ctk.CTkFont(size=28, weight="bold"), text_color=TEXT_MAIN)
        lbl.grid(row=0, column=0, columnspan=2, pady=(0, 20), sticky="w")
        
        self.cpu_card = ctk.CTkFrame(frame, fg_color=BG_CARD, corner_radius=20)
        self.cpu_card.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        self.cpu_graph = AnimatedGraph(self.cpu_card, title="CPU Usage (%)", colors=[ACCENT2], bg_color=BG_CARD, fg_color=TEXT_MAIN)
        
        self.mem_card = ctk.CTkFrame(frame, fg_color=BG_CARD, corner_radius=20)
        self.mem_card.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)
        self.mem_graph = AnimatedGraph(self.mem_card, title="Memory Usage (%)", colors=[ACCENT1], bg_color=BG_CARD, fg_color=TEXT_MAIN)
        
        self.net_card = ctk.CTkFrame(frame, fg_color=BG_CARD, corner_radius=20)
        self.net_card.grid(row=2, column=0, sticky="nsew", padx=10, pady=10)
        self.net_graph = AnimatedGraph(self.net_card, title="Network Load (KB/s)", colors=[ACCENT3, ACCENT1], bg_color=BG_CARD, fg_color=TEXT_MAIN, yrange=None)
        
        self.disk_card = ctk.CTkFrame(frame, fg_color=BG_CARD, corner_radius=20)
        self.disk_card.grid(row=2, column=1, sticky="nsew", padx=10, pady=10)
        self.disk_graph = AnimatedGraph(self.disk_card, title="Disk Operations (KB/s)", colors=[ACCENT4, ACCENT2], bg_color=BG_CARD, fg_color=TEXT_MAIN, yrange=None)

    def setup_hardware(self):
        frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.frames["hardware"] = frame
        self.hardware_view = HardwareView(frame, bg_card=BG_CARD, text_color=TEXT_MAIN, accent=ACCENT1)

    def setup_io(self):
        frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.frames["io"] = frame
        self.io_view = IOView(frame, bg_card=BG_CARD, text_color=TEXT_MAIN)

    def setup_processes(self):
        frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.frames["processes"] = frame
        lbl = ctk.CTkLabel(frame, text="Process Manager (Right-Click to Kill)", font=ctk.CTkFont(size=28, weight="bold"), text_color=TEXT_MAIN)
        lbl.pack(pady=(0, 20), anchor="w")
        self.process_table = ProcessTable(frame, bg_card=BG_CARD, text_color=TEXT_MAIN)
        self.pcb_view = PCBView(frame, bg_card=BG_CARD, text_color=TEXT_MAIN)

    def setup_memory(self):
        frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.frames["memory"] = frame
        lbl = ctk.CTkLabel(frame, text="Virtual Memory & Paging Cache", font=ctk.CTkFont(size=28, weight="bold"), text_color=TEXT_MAIN)
        lbl.pack(pady=(0, 20), anchor="w")
        self.memory_view = MemoryView(frame, bg_card=BG_CARD, text_color=TEXT_MAIN, accent1=ACCENT1, accent2=ACCENT2)

    def setup_scheduler(self):
        frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.frames["scheduler"] = frame
        lbl = ctk.CTkLabel(frame, text="Thread States & Hardware Scheduler", font=ctk.CTkFont(size=28, weight="bold"), text_color=TEXT_MAIN)
        lbl.pack(pady=(0, 20), anchor="w")
        self.scheduler_view = SchedulerView(frame, bg_card=BG_CARD, text_color=TEXT_MAIN, accent=ACCENT3)

    def setup_syscalls(self):
        frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.frames["syscalls"] = frame
        lbl = ctk.CTkLabel(frame, text="Kernel Mode Drivers & Interfacing", font=ctk.CTkFont(size=28, weight="bold"), text_color=TEXT_MAIN)
        lbl.pack(pady=(0, 20), anchor="w")
        self.syscall_view = SystemCallView(frame, bg_card=BG_CARD, text_color=TEXT_MAIN, accent1=ACCENT1, accent2=ACCENT2, accent3=ACCENT4)

    def create_nav_button(self, text, frame_name, row):
        btn = ctk.CTkButton(
            self.sidebar, text=f"  {text}", font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="transparent", text_color=TEXT_SUB, hover_color="#313244",
            anchor="w", height=45, corner_radius=10,
            command=lambda context=frame_name: self.show_frame(context)
        )
        btn.grid(row=row, column=0, sticky="ew", padx=15, pady=5)
        btn.frame_name = frame_name
        self.nav_buttons.append(btn)
        
    def show_frame(self, frame_name):
        for frame in self.frames.values():
            if frame.winfo_manager() == 'pack':
                frame.pack_forget()
            elif frame.winfo_manager() == 'grid':
                frame.grid_forget()
                
        self.frames[frame_name].pack(fill="both", expand=True) if frame_name != "overview" else self.frames[frame_name].grid(row=0, column=0, sticky="nsew")
        
        for btn in self.nav_buttons:
            if btn.frame_name == frame_name:
                btn.configure(fg_color="#313244", text_color=TEXT_MAIN)
            else:
                btn.configure(fg_color="transparent", text_color=TEXT_SUB)

    def update_data(self):
        stats = get_system_stats()
        hists = get_histories()
        
        # Overview
        self.cpu_graph.update_graph(hists['cpu'])
        self.mem_graph.update_graph(hists['memory'])
        self.net_graph.update_graph(list(zip(hists['net_recv'], hists['net_sent'])))
        self.disk_graph.update_graph(list(zip(hists['disk_read'], hists['disk_write'])))
        
        # New Hardware Maps
        self.hardware_view.update_view(stats)
        self.io_view.update_view(stats)
        
        # Legacy views
        processes = get_process_list()
        self.process_table.update_table(processes)
        if processes:
            self.pcb_view.update(processes[0])
            
        self.memory_view.update_view(stats)
        self.scheduler_view.update_view(processes)
        self.syscall_view.update_view(stats)
        
        self.after(1000, self.update_data)