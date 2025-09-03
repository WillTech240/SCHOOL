# main.py
import tkinter as tk
from login import LoginWindow
from styles import apply_theme, add_hover  

if __name__ == "__main__":
    root = tk.Tk()
    apply_theme(root)  
    LoginWindow(root)
    root.mainloop()
