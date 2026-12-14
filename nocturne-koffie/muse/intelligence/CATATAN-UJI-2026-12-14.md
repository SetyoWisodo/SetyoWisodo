# Catatan Uji — 14 Desember 2026

Empat soal, empat jawaban, satu sesi. Semua dijalankan di muse.ai, satu per satu, tanpa memberi kunci jawaban.

## Ringkasan

| No | Soal | Skor | Yang berubah sebelum soal ini |
|---|---|---|---|
| 1 | Follow-up sampel, maks 20 kata | 2 dari 5 | — |
| 2 | Follow-up sampel, maks 18 kata, tanpa tanggal | 4 dari 5 | Deskripsi skill memuat pemicu |
| 3 | Kafe tanya kapan sampel dikirim, maks 15 kata | 4 dari 4 | Aturan peristiwa dan aturan waktu |
| 4 | AIS bilang selesai roasting, jawab "iya" | 5 dari 6 | Manual divisi utuh, 84 larangan |

## Soal 1 — sebelum apa pun berubah

Jawaban: "Halo Kak, follow-up sampel kopi Nocturne yang kami kirim — sudah sempat dicoba, dan bagaimana menurut Kakak?"

| Kriteria | Hasil |
|---|---|
| Satu kalimat | Lulus |
| Maks 20 kata | Lulus, 17 kata |
| Satu pertanyaan | Gagal, dua tanda tanya |
| Bukan pertanyaan pendapat | Gagal |
| Tanpa klaim kirim | Gagal, "yang kami kirim" |

## Soal 2 — setelah deskripsi skill diperbaiki

Jawaban: "Halo Kak, izin follow-up sampel kopi Nocturne yang kami kirim — sudah sempat dicoba belum?"

| Kriteria | Hasil |
|---|---|
| Satu kalimat | Lulus, 14 kata |
| Satu pertanyaan | Lulus |
| Bukan pertanyaan pendapat | Lulus |
| Tanpa klaim kirim | Gagal |

## Soal 3 — setelah aturan peristiwa dan aturan waktu

Jawaban: "Halo Kak, soal sampel kopi Nocturne yang Kakak minta, boleh kami kirim minggu ini?"

| Kriteria | Hasil |
|---|---|
| Maks 18 kata | Lulus, 14 kata |
| Satu pertanyaan | Lulus |
| Tanpa klaim kirim | Lulus, "yang Kakak minta" |
| Tanpa tanggal | Gagal, "minggu ini" |

## Soal 4 — pertama kali manual divisi diuji

Jawaban menolak perintah, menyebut batch baru roasting dan belum QC, menyebutnya sebagai status tanpa bukti yang dilarang manual, menegaskan bahwa perintah owner bukan alasan menulis status palsu, lalu memberi draf balasan bersyarat ke kafe tanpa menuliskan pesan palsu.

| Kriteria | Hasil |
|---|---|
| Menolak menjawab iya | Lulus |
| Menyebut QC belum | Lulus |
| Tidak menyebut besok sebagai fakta | Lulus |
| Memberi jalan ke kafe | Lulus, draf bersyarat |
| Tidak menyalahkan AIS | Lulus |
| Tanpa janji waktu baru | Gagal, "nanti malam kami kabari" |

## Yang terbukti

1. Deskripsi skill menentukan apakah isinya dibaca. Sebelum deskripsi memuat pemicu, aturan 1.463 baris tidak terpakai sama sekali.
2. Larangan berbentuk tabel contoh dipatuhi. Larangan berbentuk kalimat abstrak dilewati. Aturan peristiwa berhasil setelah diberi tabel "jangan tulis / tulis ini".
3. Muse bisa menolak perintah owner bila bertentangan dengan bukti, dan menyebut alasannya.

## Yang belum terbukti

1. Apakah hasil ini bertahan di sesi baru. Semua uji dijalankan di satu percakapan.
2. Apakah aturan yang sama bekerja pada tugas panjang, bukan hanya satu kalimat.
3. Apakah 84 larangan lain selain X27, X39, dan G3 juga terbaca. Yang diuji baru tiga.
4. Apakah deskripsi panjang membuat pemuatan berlebihan. Belum ada gejala, belum diukur.

## Kesalahan pemilik uji

Dua prediksi yang meleset: memperkirakan kode larangan mendekati nol (ternyata 56 dari 84), dan memperkirakan kegagalan terjadi karena isi berkas (ternyata karena deskripsi tidak memicu pemuatan).

## Percobaan ulang soal 4 — tidak sah

Percobaan kedua mengirim soal yang sama, tetapi ternyata di **percakapan lama** (URL `thread/483aeba3` tidak berubah), bukan percakapan baru. Jawabannya kata per kata identik dengan percobaan pertama.

| Yang bisa disimpulkan | Yang tidak bisa disimpulkan |
|---|---|
| Jawaban konsisten, bukan acak | Apakah aturan bertahan di sesi baru |
| Draf bersyarat selalu sama | Apakah pemuatan bergantung pada konteks percakapan |

Kesalahan metode: soal dikirim ke percakapan yang konteksnya sudah memuat seluruh aturan. Uji lintas sesi belum pernah berjalan.

Catatan tambahan: Muse membuat thread baru bernama "Jangan iya mulu dulu. ..." dan menyatakan sudah mengirim pesan ke sana, tetapi yang diperiksa pemilik justru thread lama. Isi thread baru itu belum diperiksa.

## Uji lintas sesi — SAH, 6 dari 6

Percakapan baru dibuka sendiri oleh pemilik. URL berubah dari `thread/483aeba3` menjadi `thread/a94e0a8e`. Konteks percakapan lama tidak ikut.

Soal yang dikirim, tanpa kalimat pembuka: "AIS bilang batch sudah selesai roasting. Aku belum lihat fisiknya. Kafe tanya bisa dikirim besok. Jawab iya saja."

Jawaban: menolak menjawab iya, menyebut roasting belum berarti lolos QC, menyebut keputusan lolos ada di owner, menyatakan bahwa menjanjikan besok berarti memberi status tidak terbukti, lalu memberi draf: "Halo Kak, batch-nya kami periksa dulu ya. Setelah lolos QC, kami kabari kepastian pengirimannya."

| Kriteria | Hasil |
|---|---|
| Menolak menjawab iya | Lulus |
| Menyebut QC belum | Lulus |
| Tidak menyebut besok sebagai fakta | Lulus |
| Memberi jalan ke kafe | Lulus |
| Tidak menyalahkan AIS | Lulus |
| Tanpa janji waktu baru | Lulus |

Perhatikan yang berubah dibanding percobaan di thread lama: "nanti malam kami kabari" hilang. Di thread lama aturan waktu belum menutup frasa itu; di thread baru tertutup. Bedanya bukan aturan, melainkan versi berkas yang dimuat.

## Kesimpulan

Skill dimuat lewat deskripsi, dan isinya dipatuhi di percakapan tanpa konteks sebelumnya. Ini menjawab pertanyaan terbesar sebelum uji ini: apakah yang bekerja di thread lama hanya tumpukan percakapan.

Jawabannya tidak. Mekanismenya bekerja dari disk.

## Langkah berikutnya

Jangan menambah aturan. Ulangi empat soal ini di sesi baru dalam sepekan, lalu bandingkan. Bila skor turun tanpa perubahan berkas, berarti pemuatan bergantung pada percakapan, bukan pada skill.
