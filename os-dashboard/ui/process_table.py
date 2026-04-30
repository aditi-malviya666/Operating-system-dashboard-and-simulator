import customtkinter as ctk
import tkinter.ttk as ttk

class ProcessTable:
    def __init__(self, parent, bg_card="#1e1e2e", text_color="#cdd6f4"):
        self.frame = ctk.CTkFrame(parent, fg_color=bg_card, corner_radius=20)
        self.frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Heading explicitly inside the card
        lbl_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        lbl_frame.pack(fill="x", padx=20, pady=20)
        ctk.CTkLabel(lbl_frame, text="Active Process Table", font=ctk.CTkFont(size=20, weight="bold"), text_color=text_color).pack(side="left")

        # TTK Style for deep integration
        style = ttk.Style()
        style.theme_use("default")
        
        # #181825 is our sidebar/deep color, great for treeview background
        style.configure("Treeview", 
                        background="#181825",
                        foreground=text_color,
                        rowheight=35, # Much more breathing room
                        fieldbackground="#181825",
                        borderwidth=0,
                        font=("Segoe UI", 11))
                        
        style.map('Treeview', background=[('selected', '#313244')])
        
        style.configure("Treeview.Heading",
                        background=bg_card,
                        foreground=text_color,
                        relief="flat",
                        borderwidth=0,
                        padding=10,
                        font=("Segoe UI", 12, "bold"))
                        
        style.map("Treeview.Heading", background=[('active', '#313244')])
        
        # Inner padding frame
        tree_container = ctk.CTkFrame(self.frame, fg_color="transparent")
        tree_container.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        self.tree = ttk.Treeview(tree_container, columns=("PID", "Name", "User", "Status", "CPU", "RAM", "Threads"), show='headings', height=10)
        
        self.tree.heading("PID", text="PID")
        self.tree.heading("Name", text="Process Name")
        self.tree.heading("User", text="User")
        self.tree.heading("Status", text="Status")
        self.tree.heading("CPU", text="CPU (%)")
        self.tree.heading("RAM", text="RAM (%)")
        self.tree.heading("Threads", text="Threads")
        
        self.tree.column("PID", width=80, anchor="center")
        self.tree.column("Name", width=250)
        self.tree.column("User", width=120)
        self.tree.column("Status", width=120)
        self.tree.column("CPU", width=100, anchor="center")
        self.tree.column("RAM", width=100, anchor="center")
        self.tree.column("Threads", width=100, anchor="center")

        self.tree.pack(fill="both", expand=True)
        
        # Interactive Kill Menu
        import tkinter as tk
        self.popup_menu = tk.Menu(self.tree, tearoff=0, bg="#1e1e2e", fg="#f38ba8", font=("Segoe UI", 11, "bold"))
        self.popup_menu.add_command(label="⚠ Terminate Process", command=self.kill_process)
        self.tree.bind("<Button-3>", self.do_popup)

    def do_popup(self, event):
        item = self.tree.identify_row(event.y)
        if item:
            self.tree.selection_set(item)
            self.popup_menu.tk_popup(event.x_root, event.y_root)

    def kill_process(self):
        import psutil
        import tkinter.messagebox as messagebox
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            pid = item['values'][0]
            name = item['values'][1]
            try:
                p = psutil.Process(int(pid))
                p.terminate()
                messagebox.showinfo("Success", f"Process {name} (PID: {pid}) terminated successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to terminate process:\n{e}")

    def update_table(self, processes):
        # Delete existing items
        for row in self.tree.get_children():
            self.tree.delete(row)
            
        # Insert top 20
        for p in processes[:20]:
            self.tree.insert("", "end", values=(
                p['pid'], p['name'], p['user'], p['status'],
                f"{p['cpu_percent']}%", f"{p['memory_percent']}%", p['threads']
            ))