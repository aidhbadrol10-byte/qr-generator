import qrcode

teks = input("Masukin teks atau link: ")
nama_file = input("Nama file (tanpa .png): ") or "qrcode"

img = qrcode.make(teks)
img.save(f"{nama_file}.png")
print(f"Berhasil! Tersimpan sebagai {nama_file}.png")