saldo = 0
jumlah_transaksi = 0
print("=== APLIKASI TABUNGAN ===")
print("1. Cek saldo")
print("2. Tambah saldo")
print("3. Tarik Saldo")
print("0. Keluar")

while True:
    pilihan = int(input("Pilih menu: "))
    if pilihan ==  0:
        break
    elif pilihan == 1:
        print(f"Saldo saat ini: Rp{saldo}")
    elif pilihan == 2:
        nominal = int(input("Nominal: "))
        if nominal <= 0:
            print("Nominal harus lebih dari 0.")
            continue
        saldo += nominal
        jumlah_transaksi += 1
        print("Saldo berhasil ditambahkan.")
    elif pilihan == 3:
        nominal = int(input("Nominal: "))
        if nominal <= 0:
            print("Nominal harus lebih dari 0.")
            continue
        if nominal > saldo:
                print("Saldo tidak mencukupi.")
                continue
        saldo -= nominal
        jumlah_transaksi += 1
        print("Penarikan berhasil.")
    else:
        print("Pilihan tidak tersedia.")
        continue

print("=== REKAP AKHIR ===")
print(f"Saldo terakhir: Rp{saldo}")
print(f"Transaksi Berhasil: {jumlah_transaksi}")
print("Program selesai.")