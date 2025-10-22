# Input 3 harga barang
angka1 = float(input("Masukkan angka1: "))
angka2 = float(input("Masukkan angka2: "))
angka3 = float(input("Masukkan angka3: "))

# Hitung total belanja
total = angka1 + angka2 + angka3

# Cek apakah mendapat diskon
if total >= 100_000:
    total *= 0.95  # Diskon 5%

# Tampilkan total akhir dengan format 2 desimal
print(f"Total yang harus dibayar: Rp {total:.2f}")
