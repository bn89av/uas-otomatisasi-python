import os
from datetime import datetime

# Konfigurasi
FOLDER_DATA = "data_otomatis"
FILE_LOG = "log_aktivitas.txt"
FILE_LAPORAN = "laporan_harian.txt"
FILE_COUNTER = "counter.txt"

def buat_folder():
    if not os.path.exists(FOLDER_DATA):
        os.mkdir(FOLDER_DATA)

def catat_log():
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(os.path.join(FOLDER_DATA, FILE_LOG), "a", encoding="utf-8") as file:
        file.write(f"[{waktu}] Program dijalankan\n")

def hitung_eksekusi():
    path = os.path.join(FOLDER_DATA, FILE_COUNTER)
    if os.path.exists(path):
        with open(path, "r") as file:
            count = int(file.read())
    else:
        count = 0

    count += 1

    with open(path, "w") as file:
        file.write(str(count))

    return count

def buat_laporan(jumlah_eksekusi):
    tanggal = datetime.now().strftime("%Y-%m-%d")
    waktu = datetime.now().strftime("%H:%M:%S")

    with open(os.path.join(FOLDER_DATA, FILE_LAPORAN), "w", encoding="utf-8") as file:
        file.write("LAPORAN OTOMATIS SISTEM\n")
        file.write("=======================\n")
        file.write(f"Tanggal           : {tanggal}\n")
        file.write(f"Waktu Eksekusi    : {waktu}\n")
        file.write(f"Jumlah Eksekusi   : {jumlah_eksekusi}\n")
        file.write("Status Sistem     : AKTIF & NORMAL\n")
        file.write("Keterangan        : Semua proses berjalan otomatis\n")

def main():
    print("Menjalankan sistem otomatisasi...")

    buat_folder()
    catat_log()
    total = hitung_eksekusi()
    buat_laporan(total)

    print("Otomatisasi selesai.")
    print("Data tersimpan secara otomatis.")

if __name__ == "__main__":
    main()
