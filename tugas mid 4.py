# NIM  : 22615079
# Nama : Esti Sindira
# Kelas: C
# Soal 4 - Antrean Konsultasi Mahasiswa


def kelola_antrean(antrean, nama_baru, nama_prioritas):
    antrean.append(nama_baru)
    antrean.insert(0, nama_prioritas)
    dilayani = antrean.pop(0)

    print("Dilayani        :", dilayani)
    print("Sisa antrean    :", antrean)
    print("Jumlah tersisa  :", len(antrean))
    print("Dua terdepan    :", antrean[:2])


# Data uji
print("--- Uji A ---")
kelola_antrean(["Andi", "Budi", "Citra"], "Dinda", "Eko")
print("\n--- Uji B ---")
kelola_antrean(["Fani", "Gilang", "Hana"], "Indra", "Joko")


print("==================================")
print("   ANTREAN KONSULTASI MAHASISWA")
print("==================================")