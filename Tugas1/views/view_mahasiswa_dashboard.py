import tkinter as tk
from tkinter import ttk, messagebox
from controller.controller_absensi import AbsensiController

class MahasiswaDashboard:
    def __init__(self, parent, user, on_logout):
        self.parent = parent
        self.user = user
        self.on_logout = on_logout
        
        self.parent.title(f"Dashboard Mahasiswa - {user['nama']}")
        self.parent.geometry("600x500")
        
        self.create_widgets()
        self.load_data()
        
    def create_widgets(self):
        # Top Frame
        top_frame = tk.Frame(self.parent, padx=10, pady=10)
        top_frame.pack(fill=tk.X)
        
        tk.Label(top_frame, text=f"Selamat datang, {self.user['nama']}", font=("Helvetica", 14, "bold")).pack(side=tk.LEFT)
        tk.Button(top_frame, text="Logout", command=self.on_logout, bg="#f44336", fg="white").pack(side=tk.RIGHT)
        
        # Action Frame
        action_frame = tk.Frame(self.parent, padx=10, pady=10)
        action_frame.pack(fill=tk.X)
        
        tk.Button(action_frame, text="Absen Masuk", command=self.absen_masuk, bg="#4CAF50", fg="white", font=("Helvetica", 12), width=15).pack(side=tk.LEFT, padx=5)
        tk.Button(action_frame, text="Absen Pulang", command=self.absen_pulang, bg="#2196F3", fg="white", font=("Helvetica", 12), width=15).pack(side=tk.LEFT, padx=5)
        
        # Table Frame
        table_frame = tk.Frame(self.parent, padx=10, pady=10)
        table_frame.pack(expand=True, fill=tk.BOTH)
        
        tk.Label(table_frame, text="Riwayat Absensi", font=("Helvetica", 12, "bold")).pack(anchor="w", pady=(0, 10))
        
        columns = ("tanggal", "masuk", "pulang", "status")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        
        self.tree.heading("tanggal", text="Tanggal")
        self.tree.heading("masuk", text="Jam Masuk")
        self.tree.heading("pulang", text="Jam Pulang")
        self.tree.heading("status", text="Status")
        
        self.tree.column("tanggal", anchor="center", width=100)
        self.tree.column("masuk", anchor="center", width=100)
        self.tree.column("pulang", anchor="center", width=100)
        self.tree.column("status", anchor="center", width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(expand=True, fill=tk.BOTH)
        
    def absen_masuk(self):
        success, msg = AbsensiController.catat_masuk(self.user['id'])
        if success:
            messagebox.showinfo("Sukses", msg)
            self.load_data()
        else:
            messagebox.showwarning("Peringatan", msg)

    def absen_pulang(self):
        success, msg = AbsensiController.catat_pulang(self.user['id'])
        if success:
            messagebox.showinfo("Sukses", msg)
            self.load_data()
        else:
            messagebox.showwarning("Peringatan", msg)
            
    def load_data(self):
        # Clear data
        for row in self.tree.get_children():
            self.tree.delete(row)
            
        # Load from controller
        riwayat = AbsensiController.get_riwayat_mahasiswa(self.user['id'])
        for item in riwayat:
            self.tree.insert("", tk.END, values=(
                item['tanggal'],
                item['jam_masuk'] or "-",
                item['jam_pulang'] or "-",
                item['status'].capitalize()
            ))
