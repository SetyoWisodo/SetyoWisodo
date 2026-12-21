# Crisis Readiness Workbook — produk pendamping *Understanding Crisis*

Produk digital untuk dijual di Gumroad (pengganti/pendamping buku yang belum laku).

## Isi paket yang dijual
1. **PDF workbook** — `publish/Crisis_Readiness_Workbook_en.pdf`
   11 halaman Letter, **208 kolom isian aktif** (bisa diketik langsung di pembaca PDF
   atau dicetak). Font & warna merek buku (Source Serif 4 / Source Sans 3, biru #1f5f8b).
2. **Template Notion** — "Crisis Readiness Dashboard"
   https://app.notion.com/p/Crisis-Readiness-Dashboard-Understanding-Crisis-companion-43dc9ff2e94381cc90a6f3df3532aff5
   Berisi 3 pelacak: **Indicators** (6 baris contoh dengan ambang hijau/kuning/merah),
   **72-hour actions** (5 baris), **Drill log** (3 contoh latihan) + checklist rencana
   rumah tangga. Pembeli menduplikasi halaman ini (Notion → Duplicate).

## Berkas pemasaran
- `publish/gumroad_mockup.png` — gambar produk untuk halaman Gumroad (sudah dipilih user)
- `publish/preview_indicators.png`, `publish/preview_familyplan.png` — pratinjau halaman untuk galeri
- `GUMROAD_LISTING.md` — judul, deskripsi, harga, FAQ, checklist setup Gumroad
- `EMAIL_LUNCURKAN.md` — dua draf email peluncuran (EN) + checklist pengiriman

## Harga yang diusulkan
Reguler **$12** · harga peluncuran **$7** (2 minggu pertama) · bundel dengan ebook *Understanding Crisis* **$19**

## Membangun ulang PDF
```bash
export PYTHONPATH=/home/user/SetyoWisodo/.pylibs   # reportlab + pymupdf (lokal, tak di-commit)
python3 worksheet/src/make_workbook_en.py
```
Font TTF di `worksheet/fonts/` dikonversi dari OTF di `book/fonts/` (tool `otf2ttf`).

## Langkah yang masih harus dilakukan manusia
- [ ] Upload PDF + gambar ke Gumroad, salin teks dari `GUMROAD_LISTING.md`
- [ ] Duplicate halaman Notion ke workspace yang akan dibagikan → Publish → masukkan link ke berkas produk
- [ ] Ganti `[LINK]` di `EMAIL_LUNCURKAN.md` dengan URL Gumroad final, kirim via Gmail
- [ ] Buku asli masih 0 penjualan: pertimbangkan ikut menurunkan harga buku selama peluncuran
