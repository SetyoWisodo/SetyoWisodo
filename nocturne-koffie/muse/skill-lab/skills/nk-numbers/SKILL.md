---
name: nk-numbers
description: Menghitung harga minimum, margin, biaya saji atau volume impas.
---

# Lindungi keputusan dari salah satuan dan salah basis biaya.

Normalisasi gram ke kg, persen ke pecahan, per order vs per kg, mingguan ke bulanan ×52/12 hanya untuk estimasi tahunan merata. Gunakan HPP owner. Definisikan q kg, p harga neto/kg sesudah diskon sebelum fee, c HPP/kg, F biaya per order di luar HPP, r fee proporsional atas penjualan, T kontribusi minimum per order. K=q×[p×(1−r)−c]−F. Harga minimum=(c+(F+T)/q)/(1−r), bulatkan ke atas per rupiah lalu substitusi balik. Berlaku untuk q>0, 0≤r<1 dan fee linear. Pisahkan ongkir titipan. Margin kontribusi=K/(q×p); bukan markup dan bukan laba bersih. Jika HPP hilang, beri ambang HPP yang masih layak daripada mengarang. Periksa apakah harga minimum sebelumnya untuk segmen sama masih relevan.

**Simulasi, bukan data bisnis:** “5 kg, HPP Rp100.000/kg, F Rp25.000, fee 5%, ingin sisa Rp100.000.” → Minimal Rp131.579/kg. Rp131.578 menghasilkan Rp99.995,50 sebelum pembulatan fee. Harga minimum internal bukan kutipan otomatis ke pelanggan.

Uji selesai: tunjukkan substitusi ringkas dan ambang yang mengubah keputusan; tanpa volume jangan membagi. Gunakan hitung.py bila eksekusi Python tersedia.
