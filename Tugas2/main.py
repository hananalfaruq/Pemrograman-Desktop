import os
import tkinter as tk
from tkinter import font as tkfont
from PIL import Image, ImageDraw, ImageTk

#  DATA BIODATA
BIODATA = {
    "nama":       "Hanan Ahmad Alfaruqi",
    "inisial":    "HAA",
    "foto":       "hanan.jpg", 
    "peran":      "Mahasiswa Teknik Informatika",
    "data": [
        ("Tempat, Tgl Lahir", "Klaten, 05 Juni 2004"),
        ("Jenis Kelamin",     "Laki-laki"),
        ("Alamat",            "Jakarta, Indonesia"),
        ("Email",             "hananalfaruqi1@gmail.com"),
        ("Telepon",           "+62 812-1309-3451"),
        ("Hobi",              "Membaca, Coding, Musik"),
    ],
    "moto": "“Always Do My Best.”",
}

# ----- Palet warna minimalis -----
BG      = "#f4f6f8"   # latar belakang
CARD    = "#ffffff"   # warna kartu
ACCENT  = "#2d6cdf"   # warna aksen (biru)
TEXT    = "#1f2933"   # teks utama
MUTED   = "#7b8794"   # teks sekunder
LINE    = "#e4e7eb"   # garis pemisah

AVA_SIZE = 92         # diameter avatar (px)


def buat_foto_bulat(path, size):
    """Muat foto, potong jadi lingkaran rapi (anti-alias). None bila gagal."""
    if not path or not os.path.exists(path):
        return None
    try:
        ss = 4  # super-sampling agar tepi lingkaran halus
        big = size * ss

        img = Image.open(path).convert("RGBA")
        # crop kotak di tengah lalu resize
        w, h = img.size
        sisi = min(w, h)
        kiri = (w - sisi) // 2
        atas = (h - sisi) // 2
        img = img.crop((kiri, atas, kiri + sisi, atas + sisi))
        img = img.resize((big, big), Image.LANCZOS)

        mask = Image.new("L", (big, big), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, big, big), fill=255)
        img.putalpha(mask)

        img = img.resize((size, size), Image.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception:
        return None


def main():
    root = tk.Tk()
    root.title("Biodata Pribadi")
    root.geometry("420x700")
    root.configure(bg=BG)
    root.resizable(False, False)

    # ----- Font -----
    f_nama  = tkfont.Font(family="Segoe UI Semibold", size=18)
    f_peran = tkfont.Font(family="Segoe UI", size=11)
    f_label = tkfont.Font(family="Segoe UI", size=9)
    f_value = tkfont.Font(family="Segoe UI", size=11)
    f_moto  = tkfont.Font(family="Segoe UI", size=10, slant="italic")
    f_ava   = tkfont.Font(family="Segoe UI Semibold", size=30)

    # ----- Kartu utama -----
    card = tk.Frame(root, bg=CARD, highlightbackground=LINE,
                    highlightthickness=1)
    card.place(relx=0.5, rely=0.5, anchor="center", width=360, height=640)

    # ----- Header beraksen -----
    header = tk.Frame(card, bg=ACCENT, height=110)
    header.pack(fill="x")
    header.pack_propagate(False)

    # ----- Avatar: foto bulat bila ada, jika tidak pakai inisial -----
    ava = tk.Canvas(card, width=AVA_SIZE + 8, height=AVA_SIZE + 8, bg=CARD,
                    highlightthickness=0)
    ava.place(relx=0.5, y=110, anchor="center")
    c = (AVA_SIZE + 8) / 2  # titik tengah canvas

    foto = buat_foto_bulat(BIODATA.get("foto"), AVA_SIZE)
    if foto is not None:
        # ring putih sebagai bingkai lalu tempel foto di tengah
        ava.create_oval(0, 0, AVA_SIZE + 8, AVA_SIZE + 8, fill=CARD,
                        outline=CARD)
        ava.create_image(c, c, image=foto)
        ava.foto = foto  # cegah gambar di-garbage-collect
    else:
        r = AVA_SIZE / 2
        ava.create_oval(c - r, c - r, c + r, c + r, fill=ACCENT,
                        outline=CARD, width=4)
        ava.create_text(c, c, text=BIODATA["inisial"], fill="#ffffff",
                        font=f_ava)

    # ----- Nama & peran -----
    tk.Label(card, text=BIODATA["nama"], bg=CARD, fg=TEXT,
             font=f_nama).pack(pady=(58, 0))
    tk.Label(card, text=BIODATA["peran"], bg=CARD, fg=MUTED,
             font=f_peran).pack(pady=(2, 12))

    # ----- Garis pemisah -----
    tk.Frame(card, bg=LINE, height=1).pack(fill="x", padx=28, pady=(0, 8))

    # ----- Daftar data -----
    info = tk.Frame(card, bg=CARD)
    info.pack(fill="x", padx=28, pady=4)
    for label, value in BIODATA["data"]:
        row = tk.Frame(info, bg=CARD)
        row.pack(fill="x", pady=5)
        tk.Label(row, text=label.upper(), bg=CARD, fg=MUTED,
                 font=f_label, anchor="w").pack(fill="x")
        tk.Label(row, text=value, bg=CARD, fg=TEXT,
                 font=f_value, anchor="w").pack(fill="x")

    # ----- Moto -----
    tk.Frame(card, bg=LINE, height=1).pack(fill="x", padx=28, pady=(10, 8))
    tk.Label(card, text=BIODATA["moto"], bg=CARD, fg=ACCENT,
             font=f_moto, wraplength=300, justify="center").pack(
        padx=28, pady=(0, 12))

    root.mainloop()


if __name__ == "__main__":
    main()