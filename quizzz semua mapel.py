import tkinter as tk

# ================= DATA SOAL =================
soal = [
    # IPA
    {
        "mapel": "IPA",
        "pertanyaan": "Makhluk hidup yang dapat membuat makanannya sendiri disebut?",
        "pilihan": ["A. Heterotrof", "B. Autotrof", "C. Omnivora", "D. Karnivora"],
        "jawaban": "B"
    },
    # Matematika
    {
        "mapel": "Matematika",
        "pertanyaan": "Hasil dari 15 + 27 adalah?",
        "pilihan": ["A. 32", "B. 40", "C. 42", "D. 45"],
        "jawaban": "C"
    },
    # Bahasa Indonesia
    {
        "mapel": "Bahasa Indonesia",
        "pertanyaan": "Lawan kata dari 'besar' adalah?",
        "pilihan": ["A. Panjang", "B. Tinggi", "C. Kecil", "D. Banyak"],
        "jawaban": "C"
    },
    # IPS
    {
        "mapel": "IPS",
        "pertanyaan": "Kegiatan menjual barang ke luar negeri disebut?",
        "pilihan": ["A. Impor", "B. Ekspor", "C. Produksi", "D. Konsumsi"],
        "jawaban": "B"
    },
    # PPKn
    {
        "mapel": "PPKn",
        "pertanyaan": "Lambang negara Indonesia adalah?",
        "pilihan": ["A. Elang Jawa", "B. Garuda Pancasila", "C. Merpati", "D. Rajawali"],
        "jawaban": "B"
    }
]

index = 0
skor = 0

# ================= FUNGSI =================
def cek(jwb):
    global index, skor
    if jwb == soal[index]["jawaban"]:
        skor += 1

    index += 1
    if index < len(soal):
        tampil_soal()
    else:
        tampil_hasil()

def tampil_soal():
    label_mapel.config(text=f"Mapel: {soal[index]['mapel']}")
    label_soal.config(text=soal[index]["pertanyaan"])
    for i in range(4):
        tombol[i].config(text=soal[index]["pilihan"][i])

def tampil_hasil():
    label_mapel.config(text="KUIS SELESAI")
    label_soal.config(
        text=f"Skor akhir kamu: {skor}/{len(soal)}"
    )
    for t in tombol:
        t.pack_forget()

# ================= GUI =================
root = tk.Tk()
root.title("Game Kuis Semua Mapel")
root.geometry("480x320")
root.resizable(False, False)

label_mapel = tk.Label(root, text="", font=("Arial", 12, "bold"))
label_mapel.pack(pady=5)

label_soal = tk.Label(root, text="", font=("Arial", 13), wraplength=450)
label_soal.pack(pady=15)

opsi = ["A", "B", "C", "D"]
tombol = []

for i in range(4):
    btn = tk.Button(
        root,
        text="",
        width=30,
        command=lambda x=opsi[i]: cek(x)
    )
    btn.pack(pady=4)
    tombol.append(btn)

tampil_soal()
root.mainloop()
