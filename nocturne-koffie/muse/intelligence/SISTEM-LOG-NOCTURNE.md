# Sistem Log Nocturne Koffie

Dibuat 15 Desember 2026. Melengkapi MANUAL-DIVISI-NOCTURNE.md bagian B dan SISTEM-KERJA-NOCTURNE.md bagian 3.

## Aturan dasar

> **Lima belas divisi sama penting, dan setiap divisi berhak atas log-nya sendiri.** Tidak ada divisi yang log-nya boleh dilewati karena "belum perlu".

| Aturan | Isi |
|---|---|
| Satu peristiwa, satu baris | Baris log hanya ditulis bila peristiwa nyata terjadi |
| Kosong = jujur | Log kosong dilaporkan sebagai "0 baris" — bukan diisi baris contoh, bukan dikosongkan |
| Tanggal = tanggal kejadian | Tidak ada tanggal perkiraan, tidak ada tanggal "sekitar" |
| Kode kafe, bukan nama | Untuk log yang memakai kode kafe: Wawancara, Prospek, Sampel, Layanan, Retensi |
| HPP tidak pernah masuk log | Termasuk Log Pesanan dan Log Keputusan |
| Keputusan owner ≠ keputusan Muse | Muse mencatat keputusan owner, tidak memutuskannya |

## Daftar lima belas log

| No | Log | Divisi | Diisi oleh | Peristiwa |
|---|---|---|---|---|
| 1 | Wawancara | D01 | Owner simpan, Muse siapkan | Setiap wawancara kafe selesai |
| 2 | Prospek | D02 | Muse | Setiap kafe masuk atau keluar pipeline |
| 3 | Keberatan | D02 | Muse | Setiap keberatan kafe masuk dan jawaban yang dipakai |
| 4 | Sampel | D03 | Muse | Setiap permintaan, pengiriman, dan hasil sampel |
| 5 | Lot | D04 | Muse catat, owner putuskan | Setiap penerimaan green bean dan hasil roasting |
| 6 | Batch | D05 | Muse | Setiap batch AIS dikonfirmasi sampai dikirim |
| 7 | Pesanan | D07 | Muse | Setiap pesanan masuk, dana, lot, resi, terima |
| 8 | Kemasan | D08 | Muse catat, owner paket | Setiap paket keluar |
| 9 | Konten | D09 | Muse | Setiap naskah dan postingan |
| 10 | Layanan | D10 | Muse | Setiap pesan pelanggan masuk dan balasan |
| 11 | Retensi | D11 | Muse | Setiap kafe melewati siklus normal |
| 12 | Mitra | D12 | Muse | Setiap periode penilaian mitra |
| 13 | Ringkasan | D13 | Muse padatkan, owner simpan | Mingguan, bertanggal |
| 14 | Perbaikan | D14 | Muse usulkan, owner setujui | Setiap kesalahan yang ditemukan |
| 15 | Keputusan | D15 | Owner putuskan, Muse catat | Setiap keputusan yang melepas sesuatu |

D06 Keuangan dan Harga tidak punya log sendiri: keluarannya adalah catatan hitungan satu halaman, status dana di Log Pesanan, dan Log Keputusan. HPP tidak ditulis di mana pun.

## Kolom setiap log

Berkas log hidup di `~/workspace/nocturne-logs/`, satu berkas per log, dibuat saat peristiwa pertama dengan tabel kolom persis seperti di bawah. Belum ada baris = tabel hanya berisi kepala.

### 1. log-wawancara.md (D01)

| tanggal | kode_kafe | pertanyaan_1 | pertanyaan_2 | pertanyaan_3 | kutipan_1 | kutipan_2 | kutipan_3 | tafsiran | kesimpulan |
|---|---|---|---|---|---|---|---|---|---|

### 2. log-prospek.md (D02)

| tanggal | kode_kafe | sumber | pesan | balasan | status |
|---|---|---|---|---|---|

### 3. log-keberatan.md (D02)

| tanggal | kode_kafe | keberatan_kata_kafe | jawaban_dipakai | hasil |
|---|---|---|---|---|

### 4. log-sampel.md (D03)

| tanggal_masuk | kode_kafe | sumber | tanggal_kirim | resi | tanggal_tindak_lanjut | hasil | catatan_kafe |
|---|---|---|---|---|---|---|---|

### 5. log-lot.md (D04)

| nomor_lot | jenis | pemasok | berat_masuk | tanggal_roasting | batch_ais | berat_keluar | rasio | keputusan | alasan_ditolak |
|---|---|---|---|---|---|---|---|---|---|

### 6. log-batch.md (D05)

| nomor_batch_ais | tanggal_konfirmasi | tanggal_roasting | jenis | berat_masuk | berat_keluar | selisih | tanggal_kirim |
|---|---|---|---|---|---|---|---|

### 7. log-pesanan.md (D07)

| nomor | kafe | jenis_dan_jumlah | harga_segmen_rujukan | tanggal_pesan | status_dana | lot | resi | konfirmasi_terima | status |
|---|---|---|---|---|---|---|---|---|---|

`harga_segmen_rujukan` diisi kode segmen, bukan angka rupiah. HPP tidak masuk log ini.

### 8. log-kemasan.md (D08)

| tanggal | nomor_pesanan | foto_kemasan | resi | berat_bersih | catatan_terima |
|---|---|---|---|---|---|

### 9. log-konten.md (D09)

| tanggal | tujuan | audiens | naskah | status | tautan | respons |
|---|---|---|---|---|---|---|

### 10. log-layanan.md (D10)

| tanggal | kode_kafe | jenis_pesan | nomor_lot | balasan | keputusan | status |
|---|---|---|---|---|---|---|

### 11. log-retensi.md (D11)

| kode_kafe | siklus_normal | tanggal_terakhir_order | warna | tanggal_dihubungi | jawaban | tindak_lanjut |
|---|---|---|---|---|---|---|

### 12. log-mitra.md (D12)

| periode | jumlah_batch | tepat_jadwal | selisih_berat | keluhan | waktu_tanggap | temuan | tindakan |
|---|---|---|---|---|---|---|---|

### 13. log-ringkasan.md (D13)

| tanggal | ringkasan | tugas_terbuka | disimpan_oleh |
|---|---|---|---|

### 14. log-perbaikan.md (D14)

| tanggal | kesalahan | penyebab | usulan | hasil_uji | persetujuan |
|---|---|---|---|---|---|

### 15. log-keputusan.md (D15)

| tanggal | keputusan | alasan | pembuat | yang_dilepas | bukti | tanggal_tinjau |
|---|---|---|---|---|---|---|

## Status 15 Desember 2026 — diperbarui

| Log | Keadaan |
|---|---|
| Ke-15 | **Berdiri** — kolom lengkap, berkas ada di `~/workspace/nocturne-logs/` |
| Baris data | **1** — Log Konten, kejadian 15 Des (gagal terbit) |
| Sisa 14 log | **0 baris** — menunggu peristiwa nyata |

Bukti: 14 berkas dibuat 15 Des atas permintaan owner (6 baris per berkas = judul + kepala tabel saja), log-konten tidak diubah (7 baris, 1 baris data), total 91 baris.

Log berdiri lebih dulu itu sah atas permintaan owner. Mengarang baris agar terlihat lengkap tetap pelanggaran: baris berikutnya hanya dari peristiwa nyata.

## Tanda sistem log gagal

- Satu log terisi sementara empat belas lainnya kosong selama berminggu-minggu, padahal divisi terkait bekerja.
- Baris log tanpa peristiwa nyata.
- Tanggal log berbeda dari tanggal kejadian sebenarnya.
- HPP, harga jual, atau diskon muncul di log mana pun.
