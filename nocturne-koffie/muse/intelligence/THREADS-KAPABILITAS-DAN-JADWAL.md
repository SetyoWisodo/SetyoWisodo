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

## 10 · Anatomi berkas job cron (dari arsip 30 Nov 2026)

Dibaca dari `nocturne-engagement-list-nov30-1930__runonce@2026-11-30T19:30:00.md`, 28 baris.

### Frontmatter

| Kunci | Contoh | Fungsi |
|---|---|---|
| `id` | `nocturne-engagement-list-nov30-1930` | Sama dengan nama berkas tanpa sufiks |
| `title` | `Daftar engagement 20.00 — Senin 30 Nov` | Judul yang tampil |
| `enabled` | `true` | Job aktif |
| `owner` | `goal:nocturne-koffie-brand-marketing` | Terikat ke satu goal |
| `mode` | `task` | Jenis job |
| `schedule.kind` | `runonce` | Atau `daily` |
| `schedule.timezone` | `Asia/Jakarta` | Zona waktu tetap |
| `schedule.at` | `2026-11-30T19:30:00` | Waktu jalan |
| `delivery[].chat_id` | `453154ce-80a5-41d0-8709-1572d68f0eb9` | Ke mana laporan dikirim |
| `metadata.tags` | `[cron:exact-time]` | Penanda jenis |
| `originating_chat_context_json` | chat_id yang sama | Konteks asal job |
| `presentation_locale` | `en-US` | Tetap |

### Badan

Prosa berbahasa Indonesia, bukan kode. Berisi konteks, keputusan yang sudah diambil, lalu langkah bernomor. Bukan perintah shell.

### Pola dua job berpasangan

| Job | Jam | Tugas |
|---|---|---|
| `...-list-nov30-1930` | 19.30 | Menyiapkan daftar. Tertulis tegas: "job ini HANYA menyiapkan daftar, JANGAN memposting apa pun" |
| `...-post-nov30-2000` | 20.00 | Memposting 3 balasan terpilih, satu kartu persetujuan per balasan |

### Dua aturan di dalam template yang sudah tidak berlaku

Ini alasan utama mengapa template November tidak boleh disalin apa adanya.

| Di berkas job | Keadaan sekarang |
|---|---|
| Langkah 3: sapaan "Warga/wargi" | **Dilarang sejak 29 Nov 2026 18.40 WIB.** Berkas dibuat 29 Nov 11.49, jadi penulisnya belum tahu |
| Langkah 3: pertanyaan di akhir untuk balasan | Diubah 30 Nov: balasan cukup nimbrung, tidak perlu bertanya |
| Langkah 3: "1 emoji maksimal" | Tidak bertentangan, tetap berlaku |

Berkas job adalah potret aturan pada hari ia ditulis. Menyalinnya berarti membekukan aturan lama.

### Yang terlihat dari kartu persetujuan 14 Des 2026 16.00

Dari tangkapan layar pemilik, bukan dari berkas:

- Job bernama `Nocturne Engagement Post Dec14 1600` ada dan berjalan hari ini.
- Satu balasan **Allowed** 32 menit sebelum 16.34, ke postingan FBID 18227637076355333.
- Satu balasan lain **menunggu** ketukan.
- Keduanya memakai sapaan "Sobat kopi" — aturan baru sudah diterapkan, bukan "wargi".

Berarti job engagement hari ini sudah memakai aturan yang benar, meski berkasnya tidak ada di `cron.d/`.

## 11 · Lokasi sebenarnya sistem cron (14 Des 2026)

Cron tidak tinggal di `~/workspace/cron.d/`. Ia tinggal di dalam tiap goal.

### Struktur

```
~/workspace/goals/<nama-goal>/crons/
  daily/
  runonce/
  weekly/
```

Goal yang ada di `~/workspace/goals/`: 19, termasuk `nocturne-koffie-brand-marketing`, `nocturne-koffie-brand-website`, `nocturne-division-manual-rollout`, `rekap-harian-pagi`, `surviving-the-future-book-sales-push`.

### Isi goal marketing

| Folder | Isi |
|---|---|
| `crons/daily/` | `nocturne-cek-malam-2100__daily@21:00:00.md` |
| `crons/runonce/` | 8 berkas |
| `crons/weekly/` | Kosong |
| `agent_notes/`, `briefs/`, `references/` | Kosong |
| `hidden_files/` | Tempat draf engagement |

### Yang benar-benar berhenti

Job di `runonce`:

| Job | Waktu |
|---|---|
| engagement-list-dec01-1530 | 1 Des 15.30 |
| engagement-list-dec02-1530 | 2 Des 15.30 |
| engagement-list-dec04-1530 | 4 Des 15.30 |
| engagement-list-dec07-1530 | 7 Des 15.30 |
| engagement-list-dec08-1530 | 8 Des 15.30 |
| check-dec07-2100 | 7 Des 21.00 |
| check-dec08-2100 | 8 Des 21.00 |
| check-dec09-2100 | 9 Des 21.00 |

Sesi engagement terakhir 8 Des 2026. Tidak ada untuk 9 sampai 14 Des.

Sebabnya bukan kerusakan: semua job engagement dibuat sebagai `runonce`, satu per satu. Tidak pernah ada jadwal berulang yang bisa hilang. Setiap hari harus dibuatkan job baru, dan pembuatannya berhenti.

### Koreksi atas klaim sebelumnya

Dua kali berkas ini menyimpulkan pekerjaan "berhenti" dari folder yang salah:

1. "`threads-cli` baca-saja" — yang benar: `publish-post` ada di jalur lain
2. "Laporan pagi dan cek malam berhenti sejak 11 Des" — yang benar: cek malam 21.00 berulang dan masih ada; yang berhenti hanya job engagement

Pelajaran: folder kosong bukan bukti pekerjaan berhenti. Yang membuktikan adalah berkas job yang ada atau tidak ada di lokasi yang benar.

## 12 · Format job daily (dari nocturne-cek-malam-2100)

Dibaca 14 Des 2026, 21 baris.

### Tiga perbedaan dari job runonce

| Bagian | runonce | daily |
|---|---|---|
| Waktu | `at: 2026-11-30T19:30:00` | `time: 21:00:00` |
| Percobaan ulang | Tidak ada | `retry: on_failure: true, max_retries: 2` |
| delivery chat_id | `453154ce-80a5-41d0-8709-1572d68f0eb9` | `6a363d7b-285e-43f6-9bcf-779c5cea8edf` |

`originating_chat_context_json` pada kedua job tetap `453154ce-...`, berbeda dari `delivery`. Berarti asal pembuatan job dan tujuan laporan boleh berbeda.

### Tiga kalimat pengaman di badan job

Disalin apa adanya:

- "Laporkan singkat dalam Bahasa Indonesia ke pengguna SETIAP malam, walau angkanya masih 0 — jangan diam karena nol."
- "Kalau data live tidak bisa diakses, laporkan itu apa adanya malam ini juga, jangan mengarang angka."
- "Ini hanya pengecekan dan laporan: jangan memposting, membalas, atau mengubah apa pun."

Kalimat pertama mencegah kegagalan 14 Des (postingan 12.00 tidak tayang, tidak ada pemberitahuan sampai pemilik memeriksa sendiri). Kalimat kedua adalah aturan peristiwa dalam bentuk operasional, ditulis sebelum aturan itu masuk INTI.

### Job yang dibuat 14 Des 2026

`crons/daily/nocturne-engagement-pagi-0900__daily@09:00:00.md`, 42 baris.

| Bagian | Isi |
|---|---|
| Waktu | `time: 09:00:00`, Asia/Jakarta |
| Retry | `on_failure: true`, `max_retries: 2` |
| Delivery | `6a363d7b-...` (sama dengan cek malam) |
| Tugas | Satu balasan per sesi, terbitkan lewat publish-post |
| Larangan | Wargi, taste note, AIS, harga, jualan, lebih dari satu balasan |
| Aturan waktu | Mengikuti waktu postingan asal |
| Penutup balasan | Tidak perlu pertanyaan, cukup nimbrung |
| Gagal | Laporkan apa adanya, jangan mengarang, jangan ulang publish-post |

Sesi 15.30 dan 20.00 belum dibuat. Menunggu bukti job 09.00 benar-benar berjalan.

## 13 · Verifikasi berkas job (14 Des 2026 16.39)

Berkas `nocturne-engagement-pagi-0900__daily@09:00:00.md` tertulis di `crons/daily/`: **37 baris, 2.304 byte**.

Isinya dibandingkan baris demi baris dengan teks asli di workspace: identik, 37 baris 2.304 byte. Tidak ada karakter yang berubah selama penulisan.

### Yang belum terbukti

Berkas ada belum berarti job terdaftar dan berjalan. Muse menyebut jadwal yang dibuatnya selama ini lewat alat cron, bukan berkas manual.

Catatan penting dari Muse: "kalau tidak terbaca, saya daftarkan lewat alat cron dengan isi yang sama persis".

Verifikasi menunggu daftar job aktif. Yang harus terlihat: nama job, jam 09.00, zona Asia/Jakarta, status aktif.

### Risiko pendaftaran ganda

Bila berkas sudah terbaca **dan** didaftarkan lewat alat cron, akan ada dua job di jam yang sama dan dua kartu persetujuan muncul bersamaan. Bila itu terjadi, salah satu harus dihapus.

### Isi job daily yang berjalan

| Folder | Berkas | Baris | Byte | Sifat |
|---|---|---|---|---|
| `crons/daily/` | `nocturne-cek-malam-2100__daily@21:00:00.md` | 21 | 1.257 | Baca dan lapor saja |
| `crons/daily/` | `nocturne-engagement-pagi-0900__daily@09:00:00.md` | 37 | 2.304 | Menerbitkan satu balasan |

## 14 · Berkas bukan pendaftaran — terbukti, dan tabrakan yang ditemukan

### Bukti

Berkas 37 baris 2.304 byte identik, tertulis di `crons/daily/`, tetapi **tidak terdaftar**. Daftar job aktif tidak memuatnya.

Muse mendaftarkannya lewat alat cron. Jalan pertama: Selasa 15 Des 2026 09.00 WIB.

**Pelajaran: menulis berkas job tidak mendaftarkan job.** Berkas adalah catatan; alat cron adalah pendaftaran. Keduanya terpisah, dan berkas bisa ada tanpa job, atau job bisa ada tanpa berkas.

Bukti kedua: job `dec15-1530` sampai `dec22-1600` aktif tetapi tidak punya berkas di `crons/runonce/` (isi folder hanya sampai `dec09`). Job-job itu diketik langsung ke alat cron.

### Daftar job aktif 14 Des 2026 (20 job)

| Job | Jadwal |
|---|---|
| `nocturne-cek-malam-2100` | harian 21.00 |
| `nocturne-pantau-roastery-mingguan` | Senin 10.00 |
| `nocturne-w3-5-selfreply-dec15-1215` | 15 Des 12.15 |
| `nocturne-engagement-list-dec15-1530` | 15 Des 15.30 |
| `nocturne-engagement-post-dec15-1600` | 15 Des 16.00 |
| self-reply minggu ke-4 | 16, 17, 18, 21, 22 Des 12.15 |
| engagement list minggu ke-4 | 16, 17, 18, 21, 22 Des 15.30 |
| engagement post minggu ke-4 | 16, 17, 18, 21, 22 Des 16.00 |
| `nocturne-engagement-pagi-0900` | harian 09.00 (baru, 14 Des) |

### Tabrakan

Pola lama berjalan untuk 15-22 Des dengan dua job per hari:

| Job | Jam | Isi |
|---|---|---|
| list | 15.30 | Menyiapkan 3 balasan |
| post | 16.00 | Menerbitkan 3 balasan |

Menambah job harian 15.30 sekarang akan menghasilkan dua job di jam yang sama: satu menyiapkan 3 balasan, satu menyiapkan 1. Dua kartu, dua sistem.

Pola lama juga menerbitkan 3 balasan per sesi, sedangkan keputusan owner 14 Des adalah 1 sampai 2 balasan per sesi.

### Urutan yang harus diikuti

1. Biarkan 09.00 berjalan sendirian pada 15 Des sebagai uji format.
2. Putuskan nasib job lama 15-22 Des sebelum menambah job harian 15.30.
3. Daftarkan 15.30 dan 20.00 setelah jam itu bersih.

### Yang belum diketahui

Isi teks job `dec15-1530` sampai `dec22-1600`. Tidak ada berkasnya, jadi isinya tidak pernah dibaca. Bila memuat kata "wargi" atau instruksi pertanyaan di akhir balasan, job itu menjalankan aturan yang sudah dibatalkan sejak 29-30 Nov.
