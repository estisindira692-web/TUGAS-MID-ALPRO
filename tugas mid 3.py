# NIM  : 22615079
# Nama : Esti Sindira
# Kelas: C
# # Soal 3 - Rekap Nilai Praktikum


def rekap(data):
    total = 0
    print(f"{'Nama':<10}{'Tugas':>10}{'Kuis':>10}{'Akhir':>10}")
    print("-" * 40)
    for nama, tugas, kuis in data:
        assert 0 <= tugas <= 100 and 0 <= kuis <= 100, "Nilai harus 0-100"
        akhir = 0.60 * tugas + 0.40 * kuis
        total = total + akhir
        print(f"{nama:<10}{tugas:>10.2f}{kuis:>10.2f}{akhir:>10.2f}")
    rata = total / len(data)
    print("-" * 40)
    print(f"{'Rata-rata nilai akhir kelas':<30}{rata:>10.2f}")


# Data uji
uji = [
    [("", 80, 90), ("Budi", 75, 85), ("Citra", 90, 88)],
    [("Dinda", 100, 90), ("Eko", 60, 70), ("Fani", 85, 75)],
]

for label, data in zip("AB", uji):
    print(f"--- Uji {label} ---")
    rekap(data)
    print()


    print("============================")
    print("   REKAM NILAI PRAKTIKUM ")
    print("============================")