# Threads — kapabilitas alat dan rancangan jadwal

Diperiksa 14 Desember 2026 dari keluaran `threads-cli --help` dan `threads-cli post --help`.

## 1 · Temuan: threads-cli tidak bisa menerbitkan apa pun

Daftar perintah lengkap hanya memuat dua jenis pekerjaan: membaca dan moderasi.

| Jenis | Perintah |
|---|---|
| Membaca | `accounts`, `profile`, `activity-feed`, `liked-media`, `saved-posts`, `insights-overview`, `post-insights`, `top-posts`, `user-profile`, `profile-threads`, `profile-replies`, `profile-media`, `followers`, `following`, `fetch-post-comments`, `fetch-post-likers`, `fetch-post-reposts`, `fetch-post-quotes`, `search`, `feed`, `trends`, `feedback-hub-*` |
| Moderasi postingan sendiri | `pending-replies`, `review-pending-reply`, `hide-reply`, `remove-quote` |
| Diduga menerbitkan | `post` |

`threads-cli post --help` hanya menampilkan opsi pembacaan balasan: `--post-id`, `--url`, `--first`, `--after`, `--sort-order`, `--retries`, `--account-id`.

Tidak ada `--text`, tidak ada `--reply-to`, tidak ada `--publish`. Artinya perintah `post` berarti *mengambil balasan dari sebuah postingan*, bukan *menerbitkan postingan*.

Kesimpulan: **threads-cli bersifat baca-saja.** Tidak bisa membuat postingan, tidak bisa membalas postingan orang lain.

## 2 · Yang membatalkan catatan lama

Catatan memori 30 Nov menyebut "3 replies via threads-cli, one approval card per reply". Itu tidak mungkin lewat CLI.

Tiga kemungkinan, dan yang mana pun berlaku, rancangan jadwal berubah:

| Kemungkinan | Akibat |
|---|---|
| Balasan dikirim lewat browser, bukan CLI | Penerbitan bergantung pada otomasi browser |
| Yang dibalas adalah komentar di postingan sendiri | "Nimbrung" tidak pernah terjadi lewat alat ini |
| Balasan tidak pernah benar-benar terkirim otomatis | Laporan "3/3 bersih" perlu diverifikasi ulang |

## 3 · Konsekuensi untuk tiga sesi

Karena tidak ada jalur CLI untuk menerbitkan, setiap balasan memerlukan tindakan di browser. Jumlah sesi tidak lagi ditentukan oleh jumlah kartu persetujuan, melainkan oleh **berapa kali browser harus dijalankan**.

| Rancangan | Ketukan per hari | Bergerak sendiri? |
|---|---|---|
| 3 sesi, isi sendiri | 3 | Ya, bila otomasi browser berjalan |
| 3 sesi, satu kartu per sesi | 3 | Setelah owner menyetujui tiap sesi |
| 3 sesi, satu kartu per balasan | 8 | Tidak, bergantung kehadiran owner |

Risiko yang harus ditimbang: dua komentar Nocturne dihapus sebagai spam pada 11 Des 16.13-16.14 WIB, tepat pada jam sesi engagement. Menaikkan volume balasan tanpa menaikkan mutu berisiko mengulanginya.

## 4 · Usulan bentuk hari (menunggu keputusan owner)

| Jam | Sesi | Isi |
|---|---|---|
| 09.00 | Balasan pagi | Jam terkuat menurut riset 16 Nov, dipilih owner 14 Des |
| 12.00 | Postingan sendiri | Tetap, sudah terjadwal |
| 15.30 | Balasan siang | Dipertahankan, sudah bersih tiga hari berturut |
| 20.00 | Balasan malam | Jam terkuat kedua, 18.00-23.00 |

Sesi 15.30 dipertahankan, bukan diganti. Yang ditambah hanya 09.00 dan 20.00.

## 5 · Yang tetap berlaku

| Aturan | Sumber |
|---|---|
| Kata waktu mengikuti postingan asal, bukan jam membalas | Panduan bahasa, 30 Nov |
| Jangan mengejar percakapan, balas lagi hanya bila ditanya | Panduan bahasa, 30 Nov |
| Jangan mengarang handle komunitas | Memori |
| Balasan kena semua larangan konten | Memori dan panduan bahasa |
