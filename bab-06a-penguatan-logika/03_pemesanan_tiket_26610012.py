jumlah_total = 0
total = 0
print("=== SISTEM PEMESANAN TIKET ===")
print("1. Regular - Rp25000")
print("2. Premium - Rp50000")
print("3. VIP - Rp75000")
print("0. Selesai")

while True:
    kode = int(input("Pilih tiket: "))
    if kode == 0:
        break
    elif kode == 1:
        harga = 25000
    elif kode == 2:
        harga = 50000
    elif kode == 3:
        harga = 75000
    else:
        print("Kode tiket tidak valid.")
        continue
    jumlah = int(input("Jumlah tiket: "))
    if jumlah < 1:
        print("Jumlah tiket minimal 1.")
        continue
    subtotal = harga * jumlah
    jumlah_total += jumlah
    total += subtotal
    print(f"Subtotal: Rp{subtotal}")

if total >= 150000:
    diskon = total * 10 // 100
else:
    diskon = 0

total_bayar = total - diskon
print("=== NOTA PEMBAYARAN ===")
print(f"Jumlah tiket: {jumlah_total}")
print(f"Total pembelian: Rp{total}")
print(f"Diskon: Rp{diskon}")
print(f"Total bayar: Rp{total_bayar}")
print("Program selesai.")