import os
import csv
import json
import logging

# --- Konfigurasi logging sederhana ---
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def main():
    try:
        # 1) Membuat folder 'data' jika belum ada
        os.makedirs("data", exist_ok=True)
        logging.info("Folder 'data' siap digunakan.")

        # 2) Menulis file CSV berisi data presensi
        csv_file = "data/presensi.csv"
        with open(csv_file, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["nim", "nama", "hadir_uts"])
            writer.writerow(["23001", "Ali", 1])
            writer.writerow(["23002", "Budi", 0])
            writer.writerow(["23003", "Citra", 1])
        logging.info("File CSV berhasil dibuat.")

        # 3) Membaca CSV dan hitung ringkasan
        with open(csv_file, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            data = list(reader)

        total = len(data)
        hadir = sum(int(row["hadir_uts"]) for row in data)
        persentase = (hadir / total) * 100

        ringkasan = {
            "total_mahasiswa": total,
            "hadir": hadir,
            "persentase_hadir": f"{persentase:.2f}%"
        }

        # Simpan ke JSON
        json_file = "data/ringkasan.json"
        with open(json_file, mode="w", encoding="utf-8") as f:
            json.dump(ringkasan, f, indent=4)
        logging.info("File JSON ringkasan berhasil dibuat.")

    except Exception as e:
        logging.error(f"Terjadi kesalahan: {e}")
        print("Gagal memproses data presensi.")

if __name__ == "__main__":
    logging.info("=== Mulai proses rekap presensi UTS ===")
    main()
    logging.info("=== Proses selesai ===")
