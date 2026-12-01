print("=== PROGRAM REKAP NILAI ===")
n = int(input("Jumlah data: "))

if n <= 0:
    print("Jumlah data harus lebih dari 0.")
else:
    total_nilai = 0
    jumlah_lulus = 0
    jumlah_belum = 0
    for i in range(1, n + 1):
        nilai = int(input(f"Nilai ke-{i}: "))
        total_nilai += nilai
        if nilai >= 60:
            print("Status: Lulus")
            jumlah_lulus += 1
        else:
            jumlah_belum += 1
            print("Status: Belum Lulus")
    rata_rata = total_nilai / n
    print("=== REKAP HASIL ===")
    print("Total nilai: ", total_nilai)
    print("Rata-rata: ", rata_rata)
    print("Lulus: ", jumlah_lulus)
    print("Belum lulus: ", jumlah_belum)    
print("Program selesai")