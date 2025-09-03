import tkinter as tk
from tkinter import ttk

def apply_theme(root):
    root.configure(bg="#f1f2f6")  # soft background

    style = ttk.Style(root)
    style.theme_use('clam')

    # Tabs
    style.configure("TNotebook", background="#f1f2f6", borderwidth=0)
    style.configure("TNotebook.Tab", background="#3498db", foreground="white", padding=[10,5])
    style.map("TNotebook.Tab",
              background=[("selected","#2ecc71")],
              foreground=[("selected","white")])

    # Buttons
    style.configure("TButton", font=("Arial", 11, "bold"), background="#2ecc71", foreground="white")
    style.map("TButton",
              background=[("active","#27ae60")],
              foreground=[("active","white")])

    # Treeview
    style.configure("Treeview", background="white", foreground="black", rowheight=25, fieldbackground="white")
    style.map("Treeview", background=[("selected","#2ecc71")], foreground=[("selected","white")])

    return style

def add_hover(widget, color="#27ae60", default="#2ecc71"):
    def on_enter(e):
        widget['background'] = color
    def on_leave(e):
        widget['background'] = default
    widget.bind("<Enter>", on_enter)
    widget.bind("<Leave>", on_leave)
