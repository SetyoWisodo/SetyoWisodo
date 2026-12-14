# Threads — kapabilitas alat dan rancangan jadwal

Diperiksa 14 Desember 2026. Versi pertama berkas ini menyimpulkan hal yang salah dan sudah diganti.

## 1 · Dua permukaan alat yang berbeda

| Alat | Lokasi | Bisa menerbitkan? |
|---|---|---|
| `threads-cli` | shell | Tidak. Baca dan moderasi saja |
| Konektor Threads | `/opt/hatch/connectors/threads/CONNECTOR.md`, `publish-post` | **Ya** |

Kesalahan yang harus dihindari: memeriksa `threads-cli --help`, tidak menemukan perintah menerbitkan, lalu menyimpulkan seluruh sistem baca-saja. Dua permukaan, dua kemampuan.

## 2 · Yang diterima publish-post

Dari `custom.threads/connector.yaml`, bagian rationale:

| Flag | Fungsi |
|---|---|
| `--account-id` | Akun mana |
| `--text` | Isi tulisan |
| `--media-item` | Lampiran gambar |
| `--reply-to-post-fbid` | **Membalas postingan lain** |
| `--reply-control` | Siapa yang boleh membalas |
| `--enable-reply-approvals` | Persetujuan balasan |

Tidak ada flag topic tag.

## 3 · Konsekuensi: topic tag tidak bisa dipasang lewat publish-post

Ini pertentangan teknis, bukan pilihan gaya:

| Yang dikehendaki | Lewat publish-post |
|---|---|
| Tag topik "Coffee Threads" di setiap postingan | **Tidak bisa** |
| Jadwal tayang | Tidak ada flag jadwal |
| Balasan ke postingan orang | **Bisa**, lewat `--reply-to-post-fbid` |

Jalur browser bisa memasang tag topik, tapi tidak bisa membalas otomatis. Jalur konektor bisa membalas, tapi tidak bisa memasang tag topik.

## 4 · Aturan dari konektor

Disalin dari `custom.threads/CONNECTOR.md`:

- `publish-post` tidak punya flag topic tag.
- Jangan pernah menyatakan topic tag akan terpasang lewat `publish-post`.
- **Jangan menambahkan hashtag sebagai pengganti topic tag.**
- Nama tag harus diverifikasi di halaman tag langsung sebelum disebut dalam rencana, draf, atau pekerjaan terjadwal.
- Kalau halaman tag tidak bisa dibuka, sebut tag belum terverifikasi.

Akibat untuk konten: draf yang diakhiri `#TerjagaBersama` adalah hashtag yang dipakai sebagai pengganti topic tag yang tidak bisa dipasang lewat konektor. Ini perlu keputusan owner, karena memori menyebut "closing hashtag each post from week 2" sedangkan konektor melarangnya sebagai pengganti.

## 5 · Rancangan tiga sesi

| Jam | Sesi | Balasan per sesi |
|---|---|---|
| 09.00 atau 10.00 | Pagi | 1 sampai 2 |
| 15.30 | Siang, dipertahankan | 1 sampai 2 |
| 20.00 | Malam | 1 sampai 2 |

Tanpa ketukan persetujuan hanya mungkin lewat `publish-post`. Bila jalur itu dipakai, topic tag tidak bisa dipasang, dan hashtag tidak boleh ditambahkan sebagai gantinya.

## 6 · Yang harus diputuskan owner

| Pertanyaan | Pilihan |
|---|---|
| Balasan tanpa ketukan, tapi tanpa topic tag? | Ya, otomatis penuh |
| Balasan dengan ketukan, topic tag bisa dipasang? | Tidak otomatis |
| Hashtag `#TerjagaBersama` di teks | Dipertahankan, atau dihapus karena melanggar aturan konektor |

## 7 · Yang tetap berlaku

| Aturan | Sumber |
|---|---|
| Kata waktu mengikuti postingan asal | Panduan bahasa, 30 Nov |
| Jangan mengejar percakapan | Panduan bahasa, 30 Nov |
| Jangan mengarang handle komunitas | Memori |
| Balasan kena semua larangan konten | Memori, panduan bahasa |
| Dua komentar dihapus sebagai spam 11 Des 16.13-16.14 | Memori |

## 8 · Konfirmasi dari dokumen konektor (14 Des 2026)

Dibaca dari `/opt/hatch/connectors/threads/CONNECTOR.md`, bagian "Publish a post".

### publish-post tetap butuh satu persetujuan

Kalimat sumber: "publishes one normal Threads post in a single approved operation". Setiap penerbitan melewati satu kartu. **Tidak ada jalan menuju nol ketukan.** Yang bisa dikurangi jumlahnya, bukan menghilangkannya.

### Yang diterima

| Hal | Nilai |
|---|---|
| Biner | `/opt/hatch/bin/threads-cli publish-post` |
| `--text` | Maksimal 500 karakter, setiap byte dipertahankan |
| `--reply-to-post-fbid` | FBID numerik, dari `posts[].post_id`, `posts[].media_id`, atau `comment_id` |
| `--media-item` | 1 sampai 20 objek JSON, berkas harus di dalam workspace |
| `--reply-control` | everyone, accounts_you_follow, mentioned_only, parent_post_author_only, followers_only |
| `--retries` | Harus 0 untuk publish-post, karena percobaan ulang bisa mengulang perubahan |
| Jadwal | **Tidak ada flag jadwal** |
| Topic tag | **Tidak ada flag topic tag** |

### Batas laju

| Aturan | Akibat untuk rancangan |
|---|---|
| Batas tulis harian per jenis | Kalau kena, balasan berhenti sampai besok. Angka batasnya belum diketahui |
| 429 final, tidak diulang | Satu penolakan menghentikan sesi |
| Jangan mengulang pembacaan konten yang sama | Tiga sesi membaca feed wajar; membaca postingan sama berulang berbahaya |
| Gunakan `--since` pada pembacaan yang mendukungnya | Menghindari pengambilan ulang |

### Aturan pemakaian yang dilanggar sepanjang 14 Des 2026

Perintah baca harus dijalankan sendiri: "no pipe, redirect or command substitution, such as `| python3`, `| head` or `> file`". Semua perintah pemeriksaan yang kususun hari ini memakai `| head`. Keluaran yang diterima tetap sah, tetapi cara pemanggilannya melanggar aturan connector.

### Bentuk hari yang bisa dijalankan

| Jam | Sesi | Balasan | Ketukan |
|---|---|---|---|
| 09.00 | Pagi | 1 | 1 |
| 15.30 | Siang | 1 | 1 |
| 20.00 | Malam | 1 | 1 |
| | | **3 balasan** | **3 ketukan** |

Jumlah ketukan sama dengan bentuk sekarang (satu sesi 15.30, tiga balasan). Yang berubah hanya sebaran waktunya. Menaikkan ke dua balasan per sesi menjadi enam ketukan dan dua kali lipat volume tulis.

### Yang masih belum ada

Pemicu jam. `publish-post` tidak punya flag jadwal, `cron.d/daily` kosong, dan `scheduler/` kosong. Sampai salah satunya diisi, sesi hanya berjalan bila Muse dipanggil pada jam itu oleh pemilik.

## 9 · Sistem cron yang ternyata kosong

Ditemukan 14 Desember 2026 dari daftar `~/workspace/cron.d/`.

| Folder | Keadaan |
|---|---|
| `daily/`, `hourly/`, `weekly/`, `monthly/`, `yearly/`, `runonce/`, `_invalid/` | Kosong |
| `_archive/` | 39 berkas, seluruhnya diarsipkan 11 Des 2026 16.23 |

### Akibat

Dua pekerjaan berulang yang dicatat memori tidak ada lagi di `daily/`:

| Pekerjaan | Jadwal | Keadaan |
|---|---|---|
| `rekap-harian-pagi` | 07.19 WIB | Hilang dari `daily/` |
| Cek malam | 21.00 WIB | Hilang dari `daily/` |

Seluruh isi cron diarsipkan 11 Des 2026 16.23 dan tidak ada yang dibuat ulang. Laporan pagi dan cek malam berhenti sejak tanggal itu tanpa pemberitahuan.

### Pola nama berkas

```
<slug-pekerjaan>__<jenis>@<waktu>.md
```

| Bagian | Contoh | Aturan |
|---|---|---|
| Slug | `nocturne-engagement-list-nov30-1930` | Huruf kecil, tanda hubung |
| Jenis | `runonce`, `daily` | `runonce` sekali jalan, `daily` berulang |
| Waktu | `2026-11-30T19:30:00` atau `14:37:00` | `runonce` pakai tanggal penuh, `daily` pakai jam saja |

Contoh nyata dari arsip:

- `nocturne-engagement-list-nov30-1930__runonce@2026-11-30T19:30:00.md`
- `agentic-feature-tour__daily@14:37:00.md`

### Yang belum diketahui

Isi di dalam berkas job. Tanpa itu, nama dan waktu bisa dibuat tetapi perintahnya belum.
