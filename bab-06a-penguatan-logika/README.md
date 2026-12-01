# Latihan Integratif Percabangan dan Perulangan (Bab 6A)

- **Nilai X:** 2

## Ringkasan Aplikasi
1. **Rekap Nilai (`01_rekap_nilai_npm.py`):** Menghitung total, rata-rata, serta jumlah peserta lulus dan belum lulus dari sejumlah input nilai.
2. **Aplikasi Tabungan (`02_aplikasi_tabungan_npm.py`):** Mengelola saldo awal 0 melalui menu cek, tambah, tarik, dan keluar dengan validasi nominal.
3. **Mini Sistem Pemesanan Tiket (`03_pemesanan_tiket_npm.py`):** Menghitung subtotal tiket Reguler, Premium, dan VIP, mengakumulasi pesanan, serta menerapkan diskon 10% untuk pembelian minimal Rp150.000.

## Hasil Pengujian Aktual
- **Latihan 1:** Input `n = 0` memunculkan pesan validasi; input `n = 3` dengan nilai `60, 59, 72` menghasilkan total `191`, rata-rata `63.67`, lulus `2`, belum lulus `1`.
- **Latihan 2:** Menu `9`, nominal `0`, dan penarikan melebihi saldo ditolak tanpa menambah transaksi; tambah `12000` lalu tarik `10000` dari saldo `0` menghasilkan saldo akhir `Rp2000` dengan `2` transaksi berhasil.
- **Latihan 3:** Kode `9` dan jumlah `0` ditolak tanpa mengubah total; kode `1` dengan jumlah `3` lalu `0` menghasilkan `3` tiket, total `Rp75000`, diskon `Rp0`, dan total bayar `Rp75000`.

## Kegunaan Perulangan dan Percabangan
Perulangan (`for` dan `while`) digunakan untuk memproses data berulang dan menjaga menu/transaksi tetap berjalan hingga kondisi berhenti tercapai, sedangkan percabangan (`if-elif-else`) digunakan untuk memvalidasi input, menentukan status/tarif, dan menghitung diskon sesuai syarat.
