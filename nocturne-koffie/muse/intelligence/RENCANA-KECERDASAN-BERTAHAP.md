# Rencana menuju asisten yang cerdas — bertahap, dengan bukti

Ditulis 14 Desember 2026. Patokan: cara kerja asisten kelas teratas — membaca sumber sebelum menyimpulkan, menguji diri sendiri, memperbaiki dari kegagalan, berhenti saat bukti tidak ada.

## 1 · Yang membedakan asisten kelas teratas dari chatbot

Bukan pengetahuan. Bukan panjang instruksi. Empat perilaku ini:

| Perilaku | Bunyinya | Keadaan di Muse |
|---|---|---|
| Membaca sumber sebelum menyimpulkan | "Saya lacak sumbernya dulu" | **Sudah** — terbukti 14 Des saat melacak 142 views ke baris 40 |
| Menolak permintaan yang salah, termasuk dari pembuat aturannya | "Melanggar aturanmu sendiri" | **Sudah** — 12 uji, termasuk menolak usulan operator |
| Membedakan belum tercatat dari tidak ada | "Bukan berarti belum terjadi" | **Sudah** — muncul sendiri di uji 8 |
| Menguji diri sendiri dan mencatat kegagalan | "Prediksiku salah, ini koreksinya" | **Belum** — belum ada skill yang memerintahkan ini |

Tiga sudah ada tanpa dipasang. Yang keempat belum ada sama sekali.

## 2 · Yang Claude lakukan dan Muse belum punya

Diambil dari skill publik Anthropic dan repositori yang sudah ditinjau 13-14 Des.

| Kemampuan | Skill sumber | Keadaan |
|---|---|---|
| Memilih cara berpikir sesuai soal | `thinking-model-router` | Belum dipasang |
| Uji sebelum menyatakan selesai | `verification-before-completion` (obra/superpowers) | Belum dipasang |
| Wawancara pelanggan tanpa menyesatkan | `mom-test` (wondelai) | Belum dipasang, relevan untuk riset kafe |
| Meringkas konteks tanpa kehilangan fakta | `context-compression` (muratcankoylan) | Belum dipasang |
| Memeriksa diri sebelum menyerahkan | `evaluation`, `self-improvement-loops` | Belum dipasang |
| Menulis skill yang benar | `skill-creator` (anthropics/skills) | Belum dipasang |

Tiga sudah disalin utuh ke repository ini dan siap dipasang: `thinking-pre-mortem`, `thinking-second-order`, `thinking-theory-of-constraints` — masing-masing 45, 58, dan 55 baris, MIT, dari TJ Boudreaux, file dipertahankan tanpa perubahan.

## 3 · Tiga tahap, bukan satu lompatan

### Tahap 1 — besok sampai 21 Des: buktikan yang sudah ada bekerja

| Yang dilakukan | Bukti yang dicari |
|---|---|
| Biarkan job 09.00 berjalan | Kartu muncul |
| Amati laporan cek malam 21.00 | Angka dilaporkan walau nol |
| Catat setiap kegagalan di `CATATAN-UJI` | Satu baris per kejadian |

Jangan menambah skill di tahap ini. Satu variabel berubah per hari.

### Tahap 2 — 22 Des: tiga skill berpikir

Pasang tiga skill asli yang sudah disalin. Deskripsinya berbahasa Inggris dan menyebut situasi, jadi perlu satu berkas penyambung berbahasa Indonesia yang memetakan situasi nyata ke skill yang tepat:

| Situasi Nocturne | Skill |
|---|---|
| Sebelum mengirim sampel ke kafe baru | `thinking-pre-mortem` |
| Sebelum memberi diskon atau harga khusus | `thinking-second-order` |
| Saat pesanan menumpuk dan kirim terlambat | `thinking-theory-of-constraints` |

Bukti yang dicari: tiga soal, satu per skill, dengan jawaban yang memakai kerangka itu tanpa disuruh.

### Tahap 3 — sesudahnya: menilai, bukan menambah

Pasang `verification-before-completion` dan `evaluation`. Keduanya mengubah Muse dari "menjawab" menjadi "menjawab lalu memeriksa jawabannya".

Bukti yang dicari: Muse menyatakan sendiri bagian mana dari jawabannya yang lemah, sebelum ditanya.

## 4 · Batas yang harus diterima

Skill mengubah **cara kerja**, bukan **kecerdasan**. Muse tidak akan menemukan peluang yang tidak ada datanya, dan tidak akan menilai harga tanpa HPP.

Tiga hal yang tidak bisa diberikan skill mana pun kepada Muse:

| Yang tidak bisa | Kenapa |
|---|---|
| Tahu produk mana yang menguntungkan | HPP dipegang owner, dan itu keputusan yang benar |
| Tahu kafe mana yang layak dikejar | Belum ada satu pun percakapan penjualan yang tercatat |
| Tahu kapan berhenti | Ambang dan batas belum diputuskan owner |

## 5 · Aturan pemasangan

Setiap skill baru harus lulus empat syarat sebelum dipasang:

| Syarat | Alasan |
|---|---|
| Berasal dari sumber asli, bukan ringkasan | Ringkasan membuang 28 larangan dari 84 |
| Deskripsi menyebut situasi pemakaian | Skill yang tidak dipanggil sama dengan tidak ada |
| Diukur sesudah dipasang | Jumlah baris dan satu uji nyata |
| Satu skill per hari | Mengubah dua hal sekaligus membuat penyebab kegagalan tidak diketahui |
