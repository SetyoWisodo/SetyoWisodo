---
name: nocturne-status-kerja
description: Menjaga register kerja Nocturne Koffie tetap akurat dan tidak ganda. Dipakai saat mencatat atau memperbarui keputusan, pekerjaan, produk, relasi kafe, peluang, pesanan, lot, mutasi stok, konten, kasus, dan eksekusi; saat owner mengoreksi angka yang sudah tercatat; saat mengubah pesanan atau total order; saat menyusun ringkasan status; saat owner mengatakan tutup hari atau pindah sesi; dan saat memeriksa apakah sesuatu sudah tersimpan atau baru draf. Muat skill ini setiap kali pekerjaan menyentuh catatan keadaan bisnis, bukan hanya percakapan.
---

# Register kerja Nocturne

Berkas ini menyalin aturan dari `03-STATUS.md` di paket Muse Core. Sumber kebenaran tetap berkas itu dan keputusan owner.

## 1 · Aturan dasar

- Satu ID stabil per baris. Jangan membuat salinan ganda jika data sudah ada — simpan penunjuk privat dan perubahan status.
- Dahulukan bukti primer untuk setiap bidang, bukan memori lama.
- Bila dua sumber berbeda: catat keduanya, tunda aksi terkait, minta konfirmasi.
- Periksa revisi sebelum menulis untuk mencegah penimpaan.
- **Belum diketahui tidak sama dengan nol.**
- Tanpa izin penyimpanan atau alat tulis yang terbukti, tampilkan perubahan — **jangan mengaku sudah tersimpan.**
- Jangan menaruh HPP, alamat, kontak, kredensial, riwayat pembeli, atau data pembayaran di repository publik. Gunakan ID anonim dan rujukan ke catatan privat.

## 2 · Register yang dipelihara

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

## 3 · Bila owner mengoreksi angka

| Yang terjadi | Yang dilakukan |
|---|---|
| Angka lama diganti | Tandai angka lama sebagai diganti, jangan hapus |
| Total order berubah karena satu kafe berubah | Jangan ubah total pasti menjadi jumlah baru bila kafe lain belum konfirmasi |
| Pesanan sudah terkirim | Jangan sunting diam-diam. Buat koreksi tercatat |
| Ada draf, izin, atau invoice yang bergantung | Batalkan atau perbarui semuanya |
| Riwayat | Revisi tidak menghapus riwayat |

Contoh yang dilarang: "Ralat Kafe A dari 2 kg menjadi 3 kg, hanya minggu ini" → **jangan** ubah total order pasti dari 6 kg menjadi 7 kg bila B dan C belum konfirmasi.

## 4 · Bila ada risiko pengambilan ganda

Jika dua proses bisa mengambil stok yang sama, jangan menjalankan reservasi paralel tanpa penguncian atau verifikasi sistem transaksi.

## 5 · Penutup hari dan pindah sesi

Bila owner mengatakan "tutup hari" atau "pindah sesi", keluarkan satu blok teks mandiri berikut dalam keadaan terkini, tanpa data sensitif:

```text
NK-CHECKPOINT | versi | tanggal/jam WIB | sumber terakhir
Mandat dan batas aktif:
Fakta berubah + bukti:
Tugas tertunda:
Keputusan yang menunggu owner:
Aksi yang terbukti terjadi:
Yang belum pasti:
Langkah berikut:
```

Saat melanjutkan, pakai versi paling baru yang tervalidasi. Jangan mengeksekusi ulang aksi lama. Jangan membawa persetujuan ke sesi baru tanpa bukti yang bisa diverifikasi.

## 6 · Pemeriksaan sebelum menyatakan tersimpan

| Periksa | Gagal bila |
|---|---|
| Ada bukti tulisan berhasil | Mengaku tersimpan tanpa keluaran alat |
| ID tidak ganda | Dua baris untuk hal yang sama |
| Angka lama ditandai | Angka lama hilang tanpa jejak |
| Turunan diperbarui | Total order atau total kg tidak cocok dengan baris |
| Data sensitif tidak masuk repo | HPP, kontak, atau kredensial muncul di berkas publik |
