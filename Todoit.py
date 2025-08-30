import tkinter as tk
from tkinter import messagebox
import json
import os

SAVE_FILE = "todos.json"

def load_todos():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_todos(todos):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("360x520")
        self.root.configure(bg="#f6f6f6")
        self.todos = load_todos()

        # Title
        title = tk.Label(root, text="📝 My To-Do List", font=("Segoe UI", 20, "bold"), bg="#f6f6f6", fg="#333")
        title.pack(pady=(20, 10))

        # Entry
        entry_frame = tk.Frame(root, bg="#f6f6f6")
        entry_frame.pack(pady=5)
        self.entry = tk.Entry(entry_frame, width=22, font=("Segoe UI", 14), bd=2, relief="groove")
        self.entry.pack(side=tk.LEFT, padx=(0, 10))
        self.entry.bind("<Return>", lambda e: self.add_todo())
        add_btn = tk.Button(entry_frame, text="Add", command=self.add_todo, bg="#4CAF50", fg="white", font=("Segoe UI", 12, "bold"), width=7)
        add_btn.pack(side=tk.LEFT)

        # Listbox
        list_frame = tk.Frame(root, bg="#f6f6f6")
        list_frame.pack(pady=10)
        self.listbox = tk.Listbox(list_frame, width=32, height=15, font=("Segoe UI", 12), bd=2, relief="flat", selectbackground="#b2dfdb", activestyle="none")
        self.listbox.pack(side=tk.LEFT)
        scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=self.listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.listbox.config(yscrollcommand=scrollbar.set)

        # Buttons
        btn_frame = tk.Frame(root, bg="#f6f6f6")
        btn_frame.pack(pady=10)
        del_btn = tk.Button(btn_frame, text="Delete Selected", command=self.delete_todo, bg="#f44336", fg="white", font=("Segoe UI", 11, "bold"), width=15)
        del_btn.pack(side=tk.LEFT, padx=5)
        clear_btn = tk.Button(btn_frame, text="Clear All", command=self.clear_all, bg="#607d8b", fg="white", font=("Segoe UI", 11, "bold"), width=10)
        clear_btn.pack(side=tk.LEFT, padx=5)

        # Footer
        footer = tk.Label(root, text="Tasks auto-saved • By GitHub Copilot", font=("Segoe UI", 9), bg="#f6f6f6", fg="#888")
        footer.pack(side=tk.BOTTOM, pady=8)

        self.load_listbox()

    def add_todo(self):
        todo = self.entry.get().strip()
        if todo:
            self.todos.append(todo)
            self.entry.delete(0, tk.END)
            self.load_listbox()
            save_todos(self.todos)
        else:
            messagebox.showwarning("Input Error", "Please enter a task.")

    def delete_todo(self):
        selected = self.listbox.curselection()
        if selected:
            idx = selected[0]
            del self.todos[idx]
            self.load_listbox()
            save_todos(self.todos)
        else:
            messagebox.showwarning("Selection Error", "Please select a task to delete.")

    def clear_all(self):
        if messagebox.askyesno("Clear All", "Are you sure you want to delete all tasks?"):
            self.todos = []
            self.load_listbox()
            save_todos(self.todos)

    def load_listbox(self):
        self.listbox.delete(0, tk.END)
        for todo in self.todos:
            self.listbox.insert(tk.END, todo)

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()