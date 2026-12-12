# Muse Skill Lab · Nocturne Koffie

**Satu percakapan, bukan 12 bot.** Paket tambahan untuk Muse OS. Tujuannya mengurangi kesalahan keputusan dan jumlah revisi owner. Ini bukan penggantian model, pelatihan bobot, akses API atau pemasangan otomatis.

## Mulai cepat

1. **Sebelum perubahan**, kirim pertanyaan 2, 3 dan 7 dari `TES.md` ke sesi berbeda sebagai pembanding. Jangan unggah ZIP utuh: ada kunci jawaban untuk owner.
2. **Pilih satu cara** sesuai fitur yang benar-benar ada. Bila hanya ada chat, kirim `MUSE-SIAP-TEMPEL.txt` sebagai konteks privat, lalu tugas. Jika konteks terbatas gunakan `START.txt` dan hanya modul relevan. Jika ada pengaturan instruksi + referensi privat, pasang `START.txt` sebagai tambahan instruksi dan hanya `skills/` sebagai pengetahuan. Struktur `SKILL.md` ini teks portabel, bukan jaminan format impor aplikasi. Jika platform hanya mengelola video dan tidak memiliki chat AI berinstruksi, gunakan asisten percakapan yang mendukungnya sebagai koordinator. Jangan menaruh instruksi di deskripsi video publik.
3. **Coba kasus nyata:** “Muse, aku punya 30 menit dan hanya HP. Siapkan satu video tanpa wajah untuk mendapat pertanyaan dari pemilik kedai yang belum mengenalku. Tulis juga balasan pertama jika mereka bilang ‘HITUNG, 18 g’. Jangan membuat harga. Hasil siap pakai saja.”
4. **Uji ulang** pertanyaan yang sama dengan data simulasi di sesi baru yang menerima tambahan instruksi. Bandingkan dengan `NILAI-OWNER.md`. Jangan gunakan contoh uji sebagai stok, harga resmi atau riwayat pesanan. Untuk evaluasi lebih lengkap gunakan sepuluh pertanyaan dan tiga kasus baru. Jangan melatih hafalan jawaban.

## Apa yang berubah?

| Situasi | Prosedur yang dipilih Muse |
|---|---|
| Owner singkat, deadline mepet | nk-brief: kerjakan keluaran inti dulu |
| Dua sumber bertentangan | nk-evidence: cek otoritas, waktu, cakupan |
| Harga minimal, margin dan fee | nk-numbers: substitusi balik dan satuan |
| Harus menolak ide merugikan | nk-tradeoff: biaya peluang dan titik impas |
| Banyak chat tapi sepi pembeli | nk-funnel: temukan tahap yang bocor |
| Calon pembeli keberatan harga | nk-close: balasan yang membantu keputusan |
| Butuh konten yang bisa direkam | nk-creative: bukti visual, naskah, satu CTA |
| Menjanjikan pasokan | nk-supply: rekonsiliasi stok, yield, QC |
| Menilai wilayah baru | nk-market: ekonomi kirim, regulasi, uji pasar |
| Ralat order, pindah sesi | nk-state: riwayat, koreksi, cegah duplikat |
| Akan mengirim atau merekomendasikan | nk-review: uji klaim dan risiko terbesar |
| Memperbaiki hasil dari pengalaman | nk-learn: bedakan fakta sementara dari kebijakan |

## Kalkulator opsional

Tanpa Python, gunakan rumus dalam modul. Jika lingkungan mengizinkan Python 3.9+, jalankan secara lokal di folder ini. Ini bukan otomatisasi dalam akun Muse. Tidak memerlukan jaringan. Angka berikut fiktif. Gunakan titik untuk desimal, tanpa pemisah ribuan.

```sh
# kg, harga jual/kg, HPP/kg, biaya tambahan/order, fee pecahan, target kontribusi/order
python hitung.py harga 5 131579 100000 25000 0.05 100000
# order pasti, alokasi order itu, fisik layak, semua reservasi, target akhir, sampel belum dialokasi, yield opsional
python hitung.py stok 8 3 6 4 1 0 0.8
python -m unittest -v
```

Kalkulator tidak mengubah stok, tidak memutuskan QC dan tidak menghitung pajak, pembulatan platform atau MOQ. Gunakan data yang sesuai dan cek aturan komersial sebelum menjanjikan harga. File ini bukan tempat penyimpanan aktual perusahaan.
