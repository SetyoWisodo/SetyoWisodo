# Instagram — kapabilitas alat dan proses prospek

Diperiksa 14 Desember 2026.

## 1 · Alat yang tersedia

| Alat | Fungsi menurut bantuannya |
|---|---|
| `instagram-cli` | Membaca data akun, tidak termasuk pesan |
| `instagram-messages-cli` | Membaca dan mengelola pesan |
| `threads-messages-cli` | Pesan Threads |
| `facebook-cli` | Facebook |

Contoh pemakaian dari bantuan: `posts --account-id <user_own_fbid> --username <name>`

## 2 · Akun Nocturne

Diperiksa lewat `instagram-cli accounts`:

| Bidang | Nilai |
|---|---|
| username | `nocturnekoffiebrand` |
| user_fbid | `17841433384133668` |
| user_igid | `33469344804` |
| **is_professional** | **false** |

### Akibat status bukan-profesional

| Yang hilang | Dampak untuk divisi prospek |
|---|---|
| Fitur pesan bisnis | Kemungkinan tidak bisa memulai percakapan |
| Insight audiens | Tidak ada data jangkauan |
| Alat kontak bisnis | Tidak ada tombol kontak |
| Batas kirim pesan | Jauh lebih ketat untuk akun pribadi |

Tindakan: ubah ke akun profesional (Business) di aplikasi Instagram. Pengaturan, Akun, Beralih ke akun profesional. Gratis, tidak mengubah nama pengguna, pengikut tetap.

Ini prasyarat sebelum DM otomatis dicoba.

## 3 · Batas `--help`

`instagram-cli --help` tidak menampilkan daftar perintah, hanya cara memakai. Sama seperti `threads-cli` yang menyembunyikan `publish-post`. Daftar perintah harus ditemukan dengan mencoba.

## 4 · Proses prospek (dari manual A.3c)

| Langkah | Isi |
|---|---|
| 1 | Kumpulkan akun kafe dari media sosial, catat kota dan tanggal unggahan terakhir |
| 2 | Saring: aktif dalam 90 hari, menjual kopi, bukan roastery, bukan pemasok green bean |
| 3 | Susun pesan pembuka, owner menyetujui templat sekali |
| 4 | Kirim maksimal satu tindak lanjut, hormati penolakan |
| 5 | Catat di register Peluang |

Bila ragu apakah sebuah akun roastery, jangan hubungi.

## 5 · Yang belum diketahui

| Pertanyaan | Kenapa penting |
|---|---|
| Apakah ada perintah pencarian | Menentukan apakah Muse bisa menemukan kafe sendiri |
| Apakah `instagram-messages-cli` punya perintah kirim | Menentukan apakah Muse bisa mengirim atau hanya membaca |
| Batas kirim DM akun baru | Mencegah akun dibatasi |
| Apakah akun profesional diperlukan untuk kirim | Menentukan urutan pekerjaan |

## 6 · Dua keputusan yang menunggu owner

| Keputusan | Pilihan |
|---|---|
| Siapa memutuskan "bukan roastery" | Muse sendiri, atau owner memeriksa 10 teratas per minggu |
| Berapa kafe per hari | Usulan 3 per hari, maksimal 15 per minggu |

DM tidak bisa ditarik setelah terkirim. Penyaringan adalah satu-satunya pengaman.
