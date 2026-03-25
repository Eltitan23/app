import tkinter as tk
from tkinter import ttk


class AppWindow(tk.Tk):

    def __init__(self, task_service):
        super().__init__()
        self.service = task_service

        self.title("Tareas")

        tk.Label(self, text="Título").pack()
        self.title_input = tk.Entry(self)
        self.title_input.pack()

        tk.Label(self, text="Descripción").pack()
        self.description_input = tk.Entry(self)
        self.description_input.pack()

        tk.Button(self, text="Crear", command=self.create_task).pack()

        self.tree = ttk.Treeview(self, columns=("ID", "Título", "Descripción"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Título", text="Título")
        self.tree.heading("Descripción", text="Descripción")
        self.tree.pack()

    def create_task(self):
        title = self.title_input.get()
        desc = self.description_input.get()

        self.service.create_task(title, desc)

        self.refresh()

    def refresh(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for task in self.service.get_all_task():
            self.tree.insert("", "end", values=(task.id, task.title, task.description))