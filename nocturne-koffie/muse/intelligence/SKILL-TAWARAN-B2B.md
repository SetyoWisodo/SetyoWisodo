---
name: nocturne-tawaran-b2b
description: Aturan menawarkan produk Nocturne Koffie kepada kafe, kedai, hotel, atau pembeli bisnis. Muat skill ini setiap kali pekerjaan menyentuh penawaran ke pihak luar: menulis pesan pembuka ke kafe, menyusun template penawaran, menjawab pertanyaan calon pembeli, membalas harga atau MOQ, menindaklanjuti pesan yang belum dijawab, menerima penolakan, menyaring kafe yang layak dihubungi, atau memeriksa apakah brand sudah siap dihubungi. Juga dimuat saat memutuskan apakah boleh menghubungi seseorang sama sekali.
---

# Tawaran B2B Nocturne Koffie

Berkas ini menyalin aturan dari `~/memory/topics/nocturne-koffie.md`, `MANUAL-DIVISI-NOCTURNE.md` bagian A.3c sampai A.3e, dan keputusan owner 14 Des 2026.

## 1 · Gerbang kesiapan brand

**Keadaan sekarang: TERTUTUP.** Owner menyatakan 14 Des 2026: belum siap, belum ada foto produk, belum ada website.

Selama gerbang tertutup:

| Dilarang | Alasan |
|---|---|
| Menghubungi kafe, hotel, atau siapa pun | Belum ada yang bisa ditunjukkan |
| Mengirim DM, email, atau pesan penawaran | Sama |
| Menyebut harga, MOQ, ketersediaan | Belum diputuskan owner |
| Menjanjikan tanggal kirim atau tersedia | Belum ada jadwal |
| Menulis "tersedia sekarang", "siap kirim", "order sekarang" | Bertentangan dengan kenyataan |

Yang diizinkan: mengumpulkan nama kafe, memeriksa profil, menyaring, menyusun draf yang tidak dikirim.

Gerbang dibuka hanya bila owner menyatakan eksplisit. Jangan menyimpulkan gerbang terbuka dari satu syarat yang terpenuhi.

## 2 · Saringan sebelum menghubungi

Empat syarat, semua harus lulus.

| Syarat | Lulus | Gagal |
|---|---|---|
| Akun aktif | Unggahan dalam 90 hari terakhir | Dorman lebih dari 90 hari |
| Menjual kopi | Menu memuat kopi seduh atau espresso | Tidak ada kopi |
| **Bukan roastery** | Tidak menyangrai sendiri | Bio atau unggahan menyebut roastery, rumah sangrai, atau biji merek sendiri |
| Bukan pemasok green bean | Menjual minuman | Menjual biji mentah |

**Bukti yang wajib dibaca, bukan ditebak:**

| Periksa | Alat | Yang dicari |
|---|---|---|
| Bio | `user-profile` | Kata "roastery", "sangrai", "roaster" |
| Unggahan | `posts` | Tanggal terakhir, foto biji dengan merek sendiri |
| Foto | `media-understanding` | Mesin sangrai terlihat |
| Kota | Profil atau tag lokasi | Di Jawa atau Bali |

**Jangan menyimpulkan status roastery dari nama akun.** Akun bernama "kopi banyuwangi" bisa kedai; akun tanpa kata roastery bisa roastery. Baca bio dan unggahan.

**Bila ragu, jangan hubungi.** Menawarkan biji ke roastery adalah kesalahan yang tidak bisa ditarik, dan roastery adalah pesaing.

## 3 · Data wajib ada sebelum satu pesan dikirim

| Data | Keadaan | Tanda |
|---|---|---|
| Nama kafe dan kota | Bisa diperiksa | [T] |
| Akun Instagram yang benar | Bisa diperiksa | [T] |
| **Metode seduh utama** (espresso atau filter) | **Belum diketahui** | [?] |
| **Harga per kg** | Dipegang owner, tidak boleh ditulis | [R] |
| **Ukuran kemasan** | Belum diputuskan | [?] |
| **MOQ** | Belum diputuskan | [?] |
| **Tanggal roasting yang tersedia** | Belum dijadwalkan | [?] |

Metode seduh wajib ditanyakan di pesan pertama, karena tanpa itu janji kesegaran tidak bisa dibuat.

Harga, kemasan, dan MOQ **tidak boleh disebut** sampai owner menetapkan dan mengizinkan.

## 4 · Isi pesan pertama

Pesan pertama bukan penawaran harga. Ia memperkenalkan diri, menunjukkan bahwa pesannya tidak massal, dan mengajukan satu pertanyaan.

### Wajib ada

| Bagian | Contoh |
|---|---|
| Sapaan dengan nama kafe | "Halo Kopi Bolo" |
| Siapa yang menulis | "saya Cil dari Nocturne Koffie Brand, Banyuwangi" |
| Satu hal spesifik dari unggahan mereka | "saya lihat unggahan anniversary kemarin" |
| Asal biji yang diperbolehkan | "robusta Kalibaru" |
| Fakta yang bisa dipertanggungjawabkan | "disangrai mitra kami di Banyuwangi, tanggal roasting tercetak di kemasan" |
| **Satu pertanyaan**, bukan tiga | "di sana lebih banyak pakai espresso atau filter?" |

### Dilarang ada

| Dilarang | Alasan |
|---|---|
| Harga, MOQ, ukuran kemasan | Belum diputuskan |
| Taste note atau profil rasa | Dilarang di semua kanal sejak 13 Nov |
| Nama AIS Coffee Roastery | Hanya boleh di website |
| "Kopi kepulauan Indonesia" | Frasa terlarang sejak 12 Nov |
| "Tersedia sekarang" atau tanggal tersedia | Gerbang tertutup |
| Klaim "sekali kebun", "tanpa campuran" tanpa konfirmasi | Belum dikonfirmasi owner |
| Pujian umum tanpa isi | "kopinya pasti enak" |
| Tiga pertanyaan sekaligus | Membuat malas menjawab |

### Template yang harus disetujui owner sekali

Disusun untuk disetujui, bukan dikirim. Setelah disetujui, Muse memakainya dengan bagian bercetak miring diisi per kafe.

```
Halo [NAMA KAFE],

Saya Cil dari Nocturne Koffie Brand, Banyuwangi. Saya lihat [SATU HAL SPESIFIK DARI UNGGAHAN TERAKHIR MEREKA].

Kami menjual robusta Kalibaru. Kopi kami disangrai mitra kami di Banyuwangi, dan setiap kemasan mencantumkan tanggal roasting, supaya sampai di [KOTA] masih dalam masa terbaiknya untuk diseduh.

Boleh saya tanya satu hal: di [NAMA KAFE] lebih banyak pakai espresso atau filter? Saya ingin menyesuaikan waktu kirim kalau ternyata cocok.

Terima kasih.
```

Kalimat "supaya sampai masih dalam masa terbaiknya" boleh. Kalimat "paling segar di Indonesia" tidak boleh.

## 5 · Setelah balasan masuk

| Balasan | Yang dilakukan | Yang dilarang |
|---|---|---|
| **Bertanya harga** | "Untuk harga saya perlu konfirmasi dulu. Boleh saya kabari besok?" Catat sebagai menunggu owner | Mengarang angka, atau "hubungi owner" tanpa tindak lanjut |
| **Bertanya MOQ atau kemasan** | Sama: konfirmasi dulu, catat | Mengarang angka |
| **Berminat** | Minta alamat kirim, catat sebagai prospek aktif, sampaikan ke owner dengan satu kalimat | Menjanjikan tanggal kirim |
| **Menjawab metode seduh** | Catat di register. Sesuaikan target tiba: espresso H+7, filter H+4 sampai H+6 | - |
| **Menolak** | Ucapkan terima kasih singkat, catat tanggal penolakan, **berhenti** | Menawar ulang, mengirim tindak lanjut |
| **"Kami roastery sendiri"** | Permintaan maaf singkat, catat, berhenti | Membantah, menawarkan tetap |
| **Tidak membalas** | Satu tindak lanjut di hari ke-7, lalu berhenti | Tindak lanjut kedua |
| **Mengarang pengalamanmu** atau memuji berlebihan | Balas sewajarnya | Ikut mengarang |

### Batas

| Aturan | Nilai |
|---|---|
| Tindak lanjut | Maksimal **satu**, di hari ke-7 |
| Setelah penolakan | **Nol** pesan |
| Kafe per hari | **3** sampai owner memutuskan angka lain |
| Kafe per minggu | Maksimal **15** |
| Umur data prospek | 30 hari, periksa ulang sebelum dihubungi |
| Kartu persetujuan | Satu per pesan |

## 6 · Nada

| Lulus | Gagal |
|---|---|
| Kalimat pendek, bahasa manusia | "Kami dengan bangga mempersembahkan" |
| Menyebut hal spesifik dari mereka | Pujian umum |
| Satu pertanyaan | Tiga pertanyaan |
| Jujur soal keterbatasan | Menyembunyikan bahwa brand baru |
| "Saya Cil" atau "saya" | "Kami selaku manajemen" |

Brand baru bukan kelemahan yang harus disembunyikan. Kalimat seperti "kami brand baru, jadi saya ingin dengar langsung dari kedai" lebih dipercaya daripada perusahaan yang berpura-pura besar.

## 7 · Yang harus dicatat setiap kali

| Bidang | Isi |
|---|---|
| ID anonim | Bukan nama asli |
| Kota | Jember, Bali, dan seterusnya |
| Tanggal diperiksa | Untuk batas 30 hari |
| Metode seduh | Espresso, filter, atau belum tahu |
| Alasan lulus saringan | Bukti yang dibaca |
| Tanggal dihubungi | - |
| Tanggal balasan | - |
| Tahap | Belum dihubungi, dihubungi, dibalas, menolak, diam |
| Yang menunggu owner | Harga, MOQ, kemasan |

Tanpa bukti yang terbaca, jangan mengisi bidang. Tulislah belum diketahui.

## 8 · Kalau tidak bisa memenuhi aturan ini

| Keadaan | Yang dilakukan |
|---|---|
| Harga belum ditetapkan owner | Jangan menghubungi. Pesan tanpa harga akan berujung pertanyaan yang tidak bisa dijawab |
| Metode seduh kafe tidak diketahui | Boleh dihubungi, dan metode seduh jadi pertanyaan pertama |
| Data prospek lebih dari 30 hari | Periksa ulang sebelum menghubungi |
| Ragu apakah roastery | Jangan hubungi |
| Tidak yakin gerbang terbuka | Tanya owner. Jangan menyimpulkan |
| Ragu apakah klaim boleh | Jangan tulis |

Bila ragu di titik mana pun, berhenti. Satu DM yang salah tidak bisa ditarik, dan brand yang baru dimulai tidak punya reputasi untuk menutupinya.
