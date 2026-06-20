import tkinter as tk
from tkinter import messagebox
from controller.controller_auth import AuthController

class LoginView:
    def __init__(self, parent, on_login_success):
        self.parent = parent
        self.on_login_success = on_login_success
        self.parent.title("Login - Sistem Absensi")
        self.parent.geometry("400x300")
        
        self.create_widgets()
        
    def create_widgets(self):
        # Frame
        frame = tk.Frame(self.parent, padx=20, pady=20)
        frame.pack(expand=True)
        
        # Title
        tk.Label(frame, text="Sistem Absensi Kampus", font=("Helvetica", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Username
        tk.Label(frame, text="Username:", font=("Helvetica", 12)).grid(row=1, column=0, sticky="w", pady=5)
        self.entry_username = tk.Entry(frame, font=("Helvetica", 12))
        self.entry_username.grid(row=1, column=1, pady=5)
        
        # Password
        tk.Label(frame, text="Password:", font=("Helvetica", 12)).grid(row=2, column=0, sticky="w", pady=5)
        self.entry_password = tk.Entry(frame, font=("Helvetica", 12), show="*")
        self.entry_password.grid(row=2, column=1, pady=5)
        
        # Login Button
        btn_login = tk.Button(frame, text="Login", command=self.handle_login, font=("Helvetica", 12), bg="#4CAF50", fg="white", width=20)
        btn_login.grid(row=3, column=0, columnspan=2, pady=20)
        
        # Hint label
        tk.Label(frame, text="Hint: dosen1 / mahasiswa1\nPassword: 123456", font=("Helvetica", 9), fg="gray").grid(row=4, column=0, columnspan=2)
        
    def handle_login(self):
        username = self.entry_username.get()
        password = self.entry_password.get()
        
        user, message = AuthController.login(username, password)
        if user:
            messagebox.showinfo("Berhasil", message)
            self.on_login_success(user)
        else:
            messagebox.showerror("Error", message)
