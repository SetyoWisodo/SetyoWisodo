# 🎙️ BicaraKu — Real-Time Voice Translator

**Bicara Bahasa Indonesia, dunia mendengar Bahasa Inggris — secara real-time.**

BicaraKu adalah aplikasi web penerjemah suara real-time untuk mempermudah manusia di seluruh dunia berkomunikasi dalam bahasanya masing-masing. Kamu bicara Bahasa Indonesia (atau 20+ bahasa lain), dan lawan bicaramu mendengar terjemahan Bahasa Inggris yang diucapkan keras-keras di perangkat mereka — langsung, tanpa jeda panjang.

## ✨ Fitur Utama

- 🎙️ **Speech-to-Text real-time** — bicara langsung, teks muncul seketika (Web Speech API)
- ⚡ **Terjemahan real-time** — gratis, tanpa API key (Google Translate endpoint + fallback MyMemory)
- 🔊 **Text-to-Speech native** — terjemahan diucapkan dengan suara Bahasa Inggris (atau bahasa audience lain)
- 🌍 **21 bahasa** — Indonesia, English (US/UK), Español, Français, Deutsch, 日本語, 한국어, 中文, العربية, हिन्दी, Português, Italiano, Nederlands, Русский, Türkçe, ไทย, Tiếng Việt, Bahasa Melayu, Basa Jawa, Basa Sunda
- ⇄ **Tukar arah** — Indonesia → English, English → Indonesia, atau kombinasi apa pun
- 🎚️ **Kontrol suara** — pilih voice, atur kecepatan & nada
- 💬 **Riwayat percakapan** — dengarkan ulang, salin, hapus, unduh transkrip (.txt)
- ✨ **Mode demo tanpa mic** — klik contoh kalimat untuk mencoba langsung di browser apa pun
- ⌨️ **Shortcut Space** — mulai/berhenti bicara dengan tombol spasi
- 📱 **Mobile friendly** — jalan di HP & desktop

## 🚀 Cara Pakai

### Opsi 1 — Langsung buka (paling mudah)
1. Buka `index.html` di **Google Chrome / Microsoft Edge** (desktop atau Android).
2. Tekan tombol mic 🎙️, izinkan akses microphone.
3. Bicara Bahasa Indonesia → dengarkan terjemahan Bahasa Inggrisnya diucapkan otomatis.
4. Untuk demo ke audience: dekatkan speaker HP/laptop ke mereka, atau sambungkan ke speaker Bluetooth.

### Opsi 2 — Jalankan server lokal
```bash
cd realtime-translator
python3 -m http.server 8000
# buka http://localhost:8000
```

### Opsi 3 — Deploy ke GitHub Pages (gratis, bisa diakses siapa saja)
1. Push folder ini ke GitHub.
2. Repo → Settings → Pages → Source: `main` / folder `realtime-translator`.
3. Buka URL `https://<username>.github.io/<repo>/realtime-translator/` — selesai, langsung bisa dipakai di HP audience.

> ⚠️ Fitur mic membutuhkan **HTTPS** (atau localhost). GitHub Pages sudah HTTPS, jadi aman.

## 🔧 Cara Kerja

```
🗣️ Kamu bicara (Indonesia)
        ↓  Web Speech API (SpeechRecognition)
📝 Teks Indonesia muncul real-time
        ↓  Translation API (gratis, tanpa key)
🌐 Teks English
        ↓  Speech Synthesis (SpeechSynthesisUtterance)
🔊 Suara English keluar di speaker — didengar audience
```

| Tahap | Teknologi | Keterangan |
|---|---|---|
| Speech-to-Text | `webkitSpeechRecognition` | Akurasi terbaik di Chrome/Edge |
| Terjemahan | Google GTX endpoint → MyMemory fallback | Gratis, tanpa API key |
| Text-to-Speech | `speechSynthesis` | Suara native perangkat, pilih voice & atur rate/pitch |

## 📱 Skenario Penggunaan

- **Presentasi internasional** — presentasi pakai Bahasa Indonesia, audience luar negeri mendengar English.
- **Video call / meeting** — bicara bahasamu, rekan mendengar bahasanya.
- **Travel & wisata** — tanya petugas dalam Bahasa Indonesia, dengar jawaban dalam English (tukar arah).
- **Belajar bahasa** — dengar pengucapan English yang benar dari kalimat Indonesianya.
- **Aksesibilitas** — bantu orang yang belum lancar berbahasa asing berkomunikasi.

## ⚙️ Pengaturan yang Bisa Diubah

- Bahasa kamu (sumber) & bahasa audience (tujuan) — 21 bahasa
- Suara (voice) untuk bahasa audience
- Kecepatan bicara 0.5x – 1.8x, nada 0 – 2
- Ucapkan otomatis on/off, mode kontinu on/off, potong suara lama on/off

## 🛠️ Struktur File

```
realtime-translator/
├── index.html   # Tampilan & struktur aplikasi
├── style.css    # Desain (dark glassmorphism, responsif)
├── app.js       # Logika: recognition, translation, synthesis, riwayat
└── README.md    # Dokumentasi ini
```

## 📌 Catatan & Batasan

- Akurasi pengenalan suara tergantung kualitas mic & kebisingan ruangan.
- Terjemahan memakai API gratis — untuk penggunaan massal/produksi, pertimbangkan API berbayar (DeepL, Google Cloud Translation, OpenAI).
- Daftar suara (voice) tergantung sistem operasi & perangkat; di Chrome desktop biasanya paling lengkap.
- Tidak ada data yang disimpan ke server — semua berjalan di browser kamu (privasi terjaga).

## 💡 Ide Pengembangan Berikutnya

- [ ] Mode dua perangkat (WebRTC) — bicara di HP, suara English keluar di HP audience secara langsung
- [ ] Subtitle live untuk Zoom/Meet (ekstensi browser)
- [ ] Simpan riwayat ke localStorage & ekspor SRT/VTT
- [ ] Deteksi bahasa otomatis
- [ ] Mode percakapan dua arah bergantian (walkie-talkie translator)

---

Dibuat dengan ❤️ untuk mempermudah manusia di seluruh dunia berkomunikasi tanpa batas bahasa.
