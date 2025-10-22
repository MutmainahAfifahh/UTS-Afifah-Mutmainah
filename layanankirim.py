# Program RapidSend - Perhitungan Ongkir

def hitung_ongkir(berat_kg, kota, asuransi=False):
    """Menghitung ongkos kirim berdasarkan kota tujuan, berat barang, dan opsi asuransi."""
    
    # Tarif dasar untuk tiap kota
    tarif_dasar = {
        "Jakarta": 10000,
        "Bandung": 12000,
        "Surabaya": 15000,
        "Yogyakarta": 13000
    }

    # Pastikan kota ada dalam daftar
    if kota not in tarif_dasar:
        return "Kota tidak terdaftar"

    # Hitung total ongkir
    total = tarif_dasar[kota] + (2000 * berat_kg)
    if asuransi:
        total += 3000

    return total


# Contoh pemanggilan fungsi
print(f"Ongkir ke Jakarta (2 kg, tanpa asuransi): Rp {hitung_ongkir(2, 'Jakarta')}")
print(f"Ongkir ke Surabaya (3 kg, dengan asuransi): Rp {hitung_ongkir(3, 'Surabaya', True)}")
