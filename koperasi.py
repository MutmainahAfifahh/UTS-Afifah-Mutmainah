# 3 Input setoran mingguan
setoran1 = int(input("Masukkan setoran minggu ke-1: Rp "))
setoran2 = int(input("Masukkan setoran minggu ke-2: Rp "))
setoran3 = int(input("Masukkan setoran minggu ke-3: Rp "))

# Cek validitas input
if setoran1 <= 0 or setoran2 <= 0 or setoran3 <= 0:
    print("Input tidak valid")
else:
    # Hitung total setoran
    total = setoran1 + setoran2 + setoran3

    # Tentukan kategori total
    if total < 300000:
        print("Kategori: rendah")
    elif total <= 600000:
        print("Kategori: sedang")
    else:
        print("Kategori: tinggi")

    # Tampilkan total akhir dengan format dua desimal
    print(f"Total setoran: Rp {total = }")
