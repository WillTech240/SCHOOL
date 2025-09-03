# login.py
import tkinter as tk
from tkinter import messagebox
from styles import apply_theme, add_hover
from ui import SchoolApp  # your main GUI class
from auth import authenticate    # authentication logic

class LoginWindow:
    def __init__(self, master):
        self.master = master  # store master reference
        self.master.title("Login - OpenLabs School")
        self.master.geometry("450x300")
        self.master.resizable(False, False)

        apply_theme(self.master)  # apply styles

        # Labels & Entries
        tk.Label(master, text="OpenLabs School Login", font=("Arial", 16, "bold"), bg="#f1f2f6", fg="#2c3e50").pack(pady=20)
        tk.Label(master, text="Username:", font=("Arial", 12), bg="#f1f2f6").pack(pady=5)
        self.username_entry = tk.Entry(master, font=("Arial", 12))
        self.username_entry.pack(pady=5, ipadx=50, ipady=3)

        tk.Label(master, text="Password:", font=("Arial", 12), bg="#f1f2f6").pack(pady=5)
        self.password_entry = tk.Entry(master, show="*", font=("Arial", 12))
        self.password_entry.pack(pady=5, ipadx=50, ipady=3)

        # Login Button
        login_btn = tk.Button(master, text="Login", command=self.check_login)
        login_btn.pack(pady=20, ipadx=20, ipady=5)
        add_hover(login_btn)

    def check_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        if authenticate(username, password):
            messagebox.showinfo("Success", f"Welcome {username}!")
            self.master.destroy()  # close login window
            root = tk.Tk()
            SchoolApp(root, username)
            root.mainloop()
        else:
            messagebox.showerror("Error", "Invalid username or password")
