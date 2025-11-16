import tkinter as tk
from tkinter import ttk, messagebox, font
import json
import os

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern To-Do List")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        
        self.bg_color = "#f5f5f5"
        self.primary_color = "#6200ee"
        self.secondary_color = "#03dac6"
        self.text_color = "#333333"
        
        self.custom_font = font.Font(family="Segoe UI", size=10)
        self.title_font = font.Font(family="Segoe UI", size=14, weight="bold")
        
        self.setup_ui()
        self.load_tasks()
        
    def setup_ui(self):
        
        self.root.configure(bg=self.bg_color)
        
        header_frame = tk.Frame(self.root, bg=self.primary_color)
        header_frame.pack(fill="x", padx=10, pady=(10, 5))
        
        title_label = tk.Label(
            header_frame,
            text="To-Do List",
            font=self.title_font,
            bg=self.primary_color,
            fg="white"
        )
        title_label.pack(pady=10)
        
        # Input frame
        input_frame = tk.Frame(self.root, bg=self.bg_color)
        input_frame.pack(fill="x", padx=10, pady=5)
        
        self.task_entry = tk.Entry(
            input_frame,
            font=self.custom_font,
            bd=0,
            highlightthickness=1,
            highlightbackground="#cccccc",
            highlightcolor=self.primary_color,
            relief=tk.FLAT
        )
        self.task_entry.pack(side="left", expand=True, fill="x", ipady=5)
        
        add_button = tk.Button(
            input_frame,
            text="Add",
            bg=self.primary_color,
            fg="white",
            activebackground=self.primary_color,
            activeforeground="white",
            bd=0,
            relief=tk.FLAT,
            font=self.custom_font,
            command=self.add_task
        )
        add_button.pack(side="right", padx=(5, 0), ipadx=10)
        
        
        list_frame = tk.Frame(self.root, bg=self.bg_color)
        list_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
       
        self.task_tree = ttk.Treeview(
            list_frame,
            columns=("status", "task"),
            show="headings",
            selectmode="browse",
            style="Custom.Treeview"
        )
        
        
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Custom.Treeview", 
                       background=self.bg_color,
                       fieldbackground=self.bg_color,
                       foreground=self.text_color,
                       borderwidth=0,
                       font=self.custom_font)
        style.configure("Custom.Treeview.Heading", 
                       background=self.primary_color,
                       foreground="white",
                       relief="flat",
                       font=self.custom_font)
        style.map("Custom.Treeview", 
                 background=[("selected", self.primary_color + "80")])
        
    
        self.task_tree.column("status", width=50, anchor="center")
        self.task_tree.column("task", width=400, anchor="w")
        
        self.task_tree.heading("status", text="✓")
        self.task_tree.heading("task", text="Task")
        
        self.task_tree.pack(fill="both", expand=True)
        
      
        self.task_tree.bind("<Double-1>", self.toggle_task_status)
        
        
        button_frame = tk.Frame(self.root, bg=self.bg_color)
        button_frame.pack(fill="x", padx=10, pady=(5, 10))
        
        delete_button = tk.Button(
            button_frame,
            text="Delete",
            bg="#ff4444",
            fg="white",
            activebackground="#cc0000",
            activeforeground="white",
            bd=0,
            relief=tk.FLAT,
            font=self.custom_font,
            command=self.delete_task
        )
        delete_button.pack(side="left", expand=True, fill="x", ipady=5)
        
        clear_button = tk.Button(
            button_frame,
            text="Clear All",
            bg="#666666",
            fg="white",
            activebackground="#444444",
            activeforeground="white",
            bd=0,
            relief=tk.FLAT,
            font=self.custom_font,
            command=self.clear_tasks
        )
        clear_button.pack(side="left", expand=True, fill="x", ipady=5, padx=5)
        
        self.root.bind("<Return>", lambda event: self.add_task())
        
    def add_task(self):
        task_text = self.task_entry.get().strip()
        if task_text:
            self.task_tree.insert("", "end", values=("", task_text))
            self.task_entry.delete(0, "end")
            self.save_tasks()
        
    def delete_task(self):
        selected_item = self.task_tree.selection()
        if selected_item:
            self.task_tree.delete(selected_item)
            self.save_tasks()
        
    def clear_tasks(self):
        if messagebox.askyesno("Confirm", "Clear all tasks?"):
            for item in self.task_tree.get_children():
                self.task_tree.delete(item)
            self.save_tasks()
        
    def toggle_task_status(self, event):
        item = self.task_tree.selection()[0]
        current_status, current_task = self.task_tree.item(item, "values")
        new_status = "✓" if current_status == "" else ""
        self.task_tree.item(item, values=(new_status, current_task))
        self.save_tasks()
        
    def save_tasks(self):
        tasks = []
        for item in self.task_tree.get_children():
            status, task = self.task_tree.item(item, "values")
            tasks.append({"task": task, "completed": status == "✓"})
        
        with open("tasks.json", "w") as f:
            json.dump(tasks, f)
            
    def load_tasks(self):
        if os.path.exists("tasks.json"):
            with open("tasks.json", "r") as f:
                tasks = json.load(f)
                for task in tasks:
                    status = "✓" if task["completed"] else ""
                    self.task_tree.insert("", "end", values=(status, task["task"]))

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()