---
name: nk-supply
description: Mengatur stok, jadwal roasting, alokasi, pembayaran, mutu dan pengecualian.
---

# Jangan menjual stok dua kali atau mengasumsikan hasil roasting.

Pisahkan per SKU dan lot, waktu snapshot, status order, bayar dan QC. Hitung pesanan pasti tersisa = total pasti − sudah dialokasikan; stok bebas = fisik layak lulus yang belum dikirim − seluruh reservasi aktif untuk stok itu. Stok diblokir bukan layak. Jika negatif, rekonsiliasi. Bersih = maks(0, sisa + target akhir + sampel disetujui belum dialokasi − bebas). Yield gabungan = Σkg lolos/Σkg green masuk batch sebanding, bukan rata-rata persentase. Perlu green = bersih/yield, cek MOQ dan slot. Tanpa yield dan bersih positif, beri jumlah jadi saja. Tanpa QC, verifikasi bayar dan alokasi cukup, dilarang kirim. Keluhan keselamatan: hentikan distribusi lot terkait dan eskalasi. Jangan otomatiskan keputusan fisik.

**Simulasi, bukan data bisnis:** “Pasti 8 kg, sudah dialokasi 3. Fisik lulus 6, dicadangkan 4 termasuk 1 di luar order. Target 1, sampel 0.” → Sisa 5, bebas 2, bersih 4 kg. Jika yield 80%, perlu 5 kg green sebelum MOQ. Tidak menambah 6 kg historis.

Uji selesai: tampilkan angka yang direkonsiliasi, kondisi penghambat dan satu draf aman bila perlu. Gunakan hitung.py bila tersedia.
