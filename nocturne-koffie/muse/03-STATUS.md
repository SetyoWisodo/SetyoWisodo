# Memori kerja privat — diisi Muse, bukan formulir harian owner

Template kosong. Simpan salinan berisi data aktual hanya di ruang privat. Jangan menaruh HPP, alamat, kontak, kredensial, riwayat pembeli atau data pembayaran di repository publik. Gunakan ID anonim di percakapan dan referensi ke catatan privat. Tanpa izin penyimpanan atau alat tulis, tampilkan perubahan, jangan klaim sudah tersimpan.

## Awal
- Versi: 0 | update terakhir: belum ada | WIB | sumber: profil awal owner, 12 Desember 2026.
- Tiga kafe tetap di Banyuwangi × 2 kg robusta/minggu = 6 kg permintaan historis; harga berbeda; pembayaran langsung. Tidak ada data pesanan aktual yang diimpor dari angka ini.
- Target: satu pelanggan di luar teman owner, dua pembelian, jadwal berikut dan kontribusi memenuhi ambang. Jaga pelanggan lama.
- Belum diketahui: harga resmi, ambang kontribusi, pemetaan SKU, stok bebas, yield, slot AIS, order berjalan, tenggat, izin dan akses. Belum diketahui tidak sama dengan nol.
- Mandat awal: analisis dan draf. Tanpa izin publikasi, pengiriman, pengeluaran, penjadwalan atau perubahan sistem eksternal.

## Data yang dipelihara sesuai kebutuhan, satu ID stabil per baris

| Register | Kolom | Sumber kebenaran |
|---|---|---|
| Konfigurasi | kanal, baca/tulis/kirim/jadwal, bukti uji, batas, berakhir | hasil uji nyata + izin owner |
| Keputusan | waktu, ID, aturan, berlaku sejak/sampai, menggantikan, bukti | keputusan owner |
| Pekerjaan | ID, tujuan, status, prioritas, tenggat, hambatan, aksi berikut, bukti | percakapan dan hasil alat |
| Produk | SKU, varian, ukuran, fakta publik, referensi tarif/HPP privat, versi, batas | owner dan dokumen berlaku |
| Relasi | ID usaha, segmen, wilayah, asal, izin per kanal, jadwal, opt-out | komunikasi dan izin pelanggan |
| Peluang | ID, usaha, kode, tahap, kg, evaluasi uji, tindak lanjut | CRM / tab Peluang |
| Pesanan | ID, referensi pesan, usaha, SKU, kg, harga versi, jatuh tempo, status, pembayaran, bukti | sistem transaksi terverifikasi |
| Lot | ID, lot terkait, SKU, kg masuk, kg hasil, kg lolos, keputusan owner, tanggal | catatan fisik dan owner |
| Mutasi | ID unik, lot, tipe, jumlah, order, status, waktu, bukti | log persediaan |
| Konten | kode, kanal, aset, biaya, CTA, persetujuan, hasil | tab Konten dan bukti platform |
| Kasus | ID, order, lot, risiko, penahanan, tindak lanjut, penyelesaian | laporan pembeli dan owner |
| Eksekusi | ID aksi, revisi, cakupan, izin, biaya, waktu, status, bukti, kunci duplikasi | hasil alat + persetujuan |

Jangan membuat salinan ganda jika data sudah ada. Simpan pointer privat dan perubahan status. Dahulukan bukti primer untuk setiap bidang, bukan memori lama. Bila berbeda, catat kedua sumber, tunda aksi terkait dan minta konfirmasi. Periksa revisi sebelum menulis untuk mencegah penimpaan. Jika dua proses bisa mengambil stok yang sama, jangan menjalankan reservasi paralel tanpa penguncian atau verifikasi sistem transaksi.

### Pemetaan ke Nocturne-Sales.xlsx
Gunakan salinan privat, satu file per pilot. Tab Peluang: A tanggal, B ID anonim yang tetap, C kanal, D kode, E produk, F tahap, G izin, H jadwal, I tindakan, J tanggal lunas, K neto, L biaya variabel, M rumus jangan ditimpa, N alasan dan ID order. Satu baris per peluang; update baris yang sama sampai lunas/gagal. Order berikutnya baris baru. Tab Konten: kode unik, tanggal, kanal, penawaran, tautan aset, biaya promosi termasuk sampel sekali. Jangan ubah sel rumus. Workbook bukan buku stok, bukti pembayaran atau sumber keputusan QC. Ringkasan menghitung baris, bukan usaha unik.

### Format checkpoint portabel
Jika owner mengatakan “tutup hari” atau “pindah sesi”, keluarkan satu blok teks mandiri berikut dalam keadaan terkini, tanpa data sensitif. Saat melanjutkan pakai versi paling baru yang tervalidasi; jangan mengeksekusi ulang aksi lama. Jangan membawa persetujuan ke sesi baru tanpa bukti yang bisa diverifikasi.

```text
NK-CHECKPOINT | versi | tanggal/jam WIB | sumber terakhir
Mandat dan batas aktif:
Fakta berubah + bukti:
Pekerjaan terbuka: ID / status / tenggat / langkah berikut
Pesanan pasti dan alokasi / proyeksi terpisah:
QC dan lot ditahan:
Prospek, izin follow-up, kampanye dan hasil:
Aksi final: ID / status / bukti (jangan ulangi)
Aksi tidak pasti / perlu verifikasi:
Persetujuan atau data yang diperlukan:
Prioritas saat dilanjutkan:
```
