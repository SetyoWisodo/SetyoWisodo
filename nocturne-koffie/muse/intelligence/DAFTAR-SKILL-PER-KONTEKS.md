# Daftar Skill per Konteks untuk Muse
Dokumen turunan dari **GitHub Research — Muse Intelligence Upgrade**. Isinya bukan daftar 31 berkas, tetapi pembagian berkas itu ke dalam konteks kerja, supaya Muse tahu skill mana yang dipakai saat menghadapi situasi tertentu, dan mana yang harus dibiarkan diam.
Dasar penyusunan: 31 berkas dari 17 repository yang benar-benar dibaca pada riset, bukan seluruh isi repository. Berkas lain yang disebut nama skill-nya di dokumen riset tetap dicantumkan, tetapi diberi tanda **belum dibaca** supaya tidak dianggap terverifikasi.
## Cara membaca
| Tanda | Arti | Perlakuan |
|---|---|---|
| **Terbaca** | Isi berkas diperiksa langsung pada riset | Boleh diadaptasi sekarang |
| **Belum dibaca** | Hanya nama dan deskripsi dari katalog repository | Baca dulu sebelum dipakai |
| **Tunda** | Butuh alat, konektor, atau runtime yang belum ada | Jangan dipasang |
| **Tolak** | Tidak relevan atau menyesatkan untuk Nocturne | Jangan dipakai |
Satu konteks memakai **satu skill utama** dan paling banyak **dua pendamping**. Ini mengikuti aturan router di cc-thinking-skills: pilih satu metode primer, maksimal tiga bila saling melengkapi.
## Ringkasan dua belas konteks
| No | Konteks | Skill utama | Pendamping | Fase |
|---|---|---|---|---|
| 1 | Keputusan harian dan berpikir | thinking-model-router | second-order, pre-mortem | 1 |
| 2 | Diagnosis pembatas bisnis | thinking-theory-of-constraints | first-principles, five-whys | 1 |
| 3 | Wawancara dan riset pelanggan | mom-test | customer-research, customer-voice | 2 |
| 4 | Harga dan penawaran | pricing-strategist | offers, founder-cfo | 2 |
| 5 | Keberatan dan negosiasi | handle-objection | sales-objections, negotiation | 3 |
| 6 | Pemasaran dan konten | muse-content-strategy | offers, video | 3 |
| 7 | Kesehatan akun dan retensi | account-health-framework | referrals | 3 |
| 8 | Pemasok dan operasi | vendor-review | verification-before-completion | 2 |
| 9 | Memori dan konteks panjang | context-compression | evaluation | 1 |
| 10 | Verifikasi dan pelaporan | verification-before-completion | evaluation | 1 |
| 11 | Orkestrasi dan briefing | chief-of-staff | daily-briefing | 2 |
| 12 | Perbaikan skill Muse sendiri | skill-creator | self-improvement-loops, skillsbench | 4 |
Fase 1 dikerjakan lebih dulu karena mengubah cara Muse menjawab, bukan menambah pengetahuan. Fase 2 menambah penilaian bisnis. Fase 3 menambah kemampuan menghasilkan penjualan. Fase 4 membuat Muse bisa memperbaiki skill-nya sendiri.
## 1. Keputusan harian dan berpikir
Dipakai pada hampir setiap pertanyaan owner: memilih metode yang relevan, bukan menjelaskan semua metode.
| Peran | Skill | Repository | Status | Tautan |
|---|---|---|---|---|
| Router | thinking-model-router | tjboudreaux/cc-thinking-skills | Terbaca | [thinking-model-router](https://github.com/tjboudreaux/cc-thinking-skills/blob/7b8fece345dfaa11773be7152ccd194589cb5437/skills/thinking-model-router/SKILL.md) |
| Pendamping | thinking-second-order | tjboudreaux/cc-thinking-skills | Terbaca | [thinking-second-order](https://github.com/tjboudreaux/cc-thinking-skills/blob/7b8fece345dfaa11773be7152ccd194589cb5437/skills/thinking-second-order/SKILL.md) |
| Pendamping | thinking-pre-mortem | tjboudreaux/cc-thinking-skills | Terbaca | [thinking-pre-mortem](https://github.com/tjboudreaux/cc-thinking-skills/blob/7b8fece345dfaa11773be7152ccd194589cb5437/skills/thinking-pre-mortem/SKILL.md) |
**Pemicu:** Owner bertanya "apa yang harus aku lakukan", memilih antara dua opsi, atau meminta penilaian atas rencana.
**Adaptasi:** Router diadaptasi menjadi tabel pertanyaan jenis apa ke metode apa dalam bahasa Indonesia. Skill asli memakai disable-model-invocation, sehingga pada Muse harus dipanggil lewat instruksi tetap, bukan pemilihan otomatis.
## 2. Diagnosis pembatas bisnis
Menemukan satu hal yang benar-benar membatasi pertumbuhan, bukan daftar saran.
| Peran | Skill | Repository | Status | Tautan |
|---|---|---|---|---|
| Utama | thinking-theory-of-constraints | tjboudreaux/cc-thinking-skills | Terbaca | [thinking-theory-of-constraints](https://github.com/tjboudreaux/cc-thinking-skills/blob/7b8fece345dfaa11773be7152ccd194589cb5437/skills/thinking-theory-of-constraints/SKILL.md) |
| Pendamping | first-principles | tjboudreaux/cc-thinking-skills | Belum dibaca | — |
| Pendamping | five-whys | tjboudreaux/cc-thinking-skills | Belum dibaca | — |
**Pemicu:** Ada keluhan "penjualan seret", "antrean menumpuk", atau permintaan menambah anggaran iklan.
**Adaptasi:** Batas yang teramati di Nocturne adalah kapasitas packing dan QC owner, bukan jangkauan. Skill ini dipakai untuk membuktikan itu dengan angka, bukan untuk menyimpulkan lebih dulu.
## 3. Wawancara dan riset pelanggan
Menggali alasan pembelian yang sebenarnya, bukan pujian.
| Peran | Skill | Repository | Status | Tautan |
|---|---|---|---|---|
| Utama | mom-test | wondelai/skills | Terbaca | [mom-test](https://github.com/wondelai/skills/blob/436074a61568d7805e94607bdedec4a73784a6da/mom-test/SKILL.md) |
| Pendamping | customer-research | coreyhaines31/marketingskills | Terbaca | [customer-research](https://github.com/coreyhaines31/marketingskills/blob/64d38bd2457a813a7c8db1f2f7d0a0cd87bdecb1/skills/customer-research/SKILL.md) |
| Pendamping | customer-voice | anthropics/knowledge-work-plugins | Terbaca | [customer-voice](https://github.com/anthropics/knowledge-work-plugins/blob/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/sales/skills/customer-voice/SKILL.md) |
**Pemicu:** Owner minta menyusun pertanyaan untuk kafe, menganalisis jawaban pelanggan, atau menilai apakah feedback berarti.
**Adaptasi:** Tiga kafe owner adalah teman sendiri. Skill ini yang membuat Muse menolak pujian sebagai bukti pasar dan menanyakan pembelian terakhir. customer-voice aslinya butuh konektor data pelanggan; pada Muse hanya bagian pemisahan kutipan dan tafsiran yang diambil.
## 4. Harga dan penawaran
Menjaga keputusan harga tetap menguntungkan dan tidak menebak.
| Peran | Skill | Repository | Status | Tautan |
|---|---|---|---|---|
| Utama | pricing-strategist | alirezarezvani/claude-skills | Terbaca | [pricing-strategist](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/commercial/skills/pricing-strategist/SKILL.md) |
| Pendamping | offers | coreyhaines31/marketingskills | Terbaca | [offers](https://github.com/coreyhaines31/marketingskills/blob/64d38bd2457a813a7c8db1f2f7d0a0cd87bdecb1/skills/offers/SKILL.md) |
| Pendamping | founder-cfo | Jakeschincariol/founder-skill | Terbaca | [founder-cfo](https://github.com/Jakeschincariol/founder-skill/blob/fd9385b0cfe1b96bebce3898fbd506d73eff5a9d/skills/founder-cfo/SKILL.md) |
**Pemicu:** Ada rencana diskon, kenaikan harga, paket baru, atau pertanyaan margin.
**Adaptasi:** pricing-strategist bukan pengganti HPP. Urutannya: HPP owner dulu, baru kerangka harga. founder-cfo aslinya butuh Python dan berkas masukan; pada Muse dipakai sebagai daftar periksa manual. Semua angka HPP tetap milik owner dan tidak ditulis di skill.
## 5. Keberatan dan negosiasi
Menjawab keberatan kafe dengan bukti, bukan taktik tekanan.
| Peran | Skill | Repository | Status | Tautan |
|---|---|---|---|---|
| Utama | handle-objection | anthropics/knowledge-work-plugins | Terbaca | [handle-objection](https://github.com/anthropics/knowledge-work-plugins/blob/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/sales/skills/handle-objection/SKILL.md) |
| Pendamping | sales-objections | zubair-trabzada/ai-sales-team-claude | Terbaca | [sales-objections](https://github.com/zubair-trabzada/ai-sales-team-claude/blob/efef8b8a4ce8c93d8d6b4af9d1423db38f0de2ce/skills/sales-objections/SKILL.md) |
| Pendamping | negotiation | wondelai/skills | Terbaca | [negotiation](https://github.com/wondelai/skills/blob/436074a61568d7805e94607bdedec4a73784a6da/negotiation/SKILL.md) |
**Pemicu:** Kafe menolak harga, ragu pindah supplier, atau minta syarat pembayaran.
**Adaptasi:** sales-objections aslinya sangat panjang dan memuat teknik persuasi agresif. Yang diambil hanya satu respons yang bisa dibuktikan per keberatan. Klaim sosial fiktif dilarang. negotiation diambil bagian pertanyaan terkalibrasi dan pelabelan, bukan taktik Ackerman yang menekan.
## 6. Pemasaran dan konten
Menghasilkan materi promosi yang bisa dipakai, bukan kerangka umum.
| Peran | Skill | Repository | Status | Tautan |
|---|---|---|---|---|
| Utama | muse-content-strategy | sherazkhanbaloch/muse-ai-animation-skills | Terbaca | [muse-content-strategy](https://github.com/sherazkhanbaloch/muse-ai-animation-skills/blob/b80f5dbd37165f985cadbd8e65cad96ab68be095/skills/muse-content-strategy/SKILL.md) |
| Pendamping | offers | coreyhaines31/marketingskills | Terbaca | [offers](https://github.com/coreyhaines31/marketingskills/blob/64d38bd2457a813a7c8db1f2f7d0a0cd87bdecb1/skills/offers/SKILL.md) |
| Pendamping | video | coreyhaines31/marketingskills | Terbaca | [video](https://github.com/coreyhaines31/marketingskills/blob/64d38bd2457a813a7c8db1f2f7d0a0cd87bdecb1/skills/video/SKILL.md) |
**Pemicu:** Owner minta caption, rencana konten mingguan, atau naskah video pendek.
**Adaptasi:** Nama Muse di repository itu kebetulan, bukan integrasi resmi muse.ai. Yang diambil hanya kerangka audiens, pesan, dan brief. Skill marketing lain disebut di dokumen riset tetapi belum dibaca satu per satu, jadi belum dimasukkan.
## 7. Kesehatan akun dan retensi
Mendeteksi kafe yang mulai sepi sebelum berhenti.
| Peran | Skill | Repository | Status | Tautan |
|---|---|---|---|---|
| Utama | account-health-framework | gtmagents/gtm-agents | Terbaca | [account-health-framework](https://github.com/gtmagents/gtm-agents/blob/78e0419f4440bcb43bc80127e174ecf5adef1753/plugins/account-management/skills/account-health-framework/SKILL.md) |
| Pendamping | referrals | coreyhaines31/marketingskills | Terbaca | [referrals](https://github.com/coreyhaines31/marketingskills/blob/64d38bd2457a813a7c8db1f2f7d0a0cd87bdecb1/skills/referrals/SKILL.md) |
**Pemicu:** Owner bertanya kafe mana yang perlu dihubungi, atau bagaimana menambah pelanggan tanpa iklan.
**Adaptasi:** Tiga kafe belum cukup untuk skor prediktif. Yang dipakai hanya sinyal keterlambatan order dibanding siklus normal. referrals dipakai untuk meminta pengantar dari kafe yang sudah puas, bukan diskon rujukan.
## 8. Pemasok dan operasi
Menilai pemasok dan memastikan pekerjaan benar-benar selesai.
| Peran | Skill | Repository | Status | Tautan |
|---|---|---|---|---|
| Utama | vendor-review | anthropics/knowledge-work-plugins | Terbaca | [vendor-review](https://github.com/anthropics/knowledge-work-plugins/blob/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/operations/skills/vendor-review/SKILL.md) |
| Pendamping | verification-before-completion | obra/superpowers | Terbaca | [verification-before-completion](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md) |
**Pemicu:** Memilih roastery, menilai harga green bean, atau mengubah jadwal produksi.
**Adaptasi:** vendor-review menyebut AIS sebagai contoh alur penilaian, bukan rekomendasi mengganti. verifikasi dipakai untuk status pekerjaan: terjadwal, dipanggang, lolos QC, dikirim.
## 9. Memori dan konteks panjang
Menjaga keputusan penting tetap terbaca saat percakapan memanjang.
| Peran | Skill | Repository | Status | Tautan |
|---|---|---|---|---|
| Utama | context-compression | muratcankoylan/Agent-Skills-for-Context-Engineering | Terbaca | [context-compression](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/9f062cad10b9d2d46c0aa4206b025be6bb5a85b1/skills/context-compression/SKILL.md) |
| Pendamping | evaluation | muratcankoylan/Agent-Skills-for-Context-Engineering | Terbaca | [evaluation](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/9f062cad10b9d2d46c0aa4206b025be6bb5a85b1/skills/evaluation/SKILL.md) |
**Pemicu:** Percakapan melewati banyak topik, atau owner mengulang informasi yang sudah pernah diberikan.
**Adaptasi:** Pemadatan menyimpan fakta terkonfirmasi, keputusan owner, perubahan produk, tugas terbuka, dan batas keuangan. Dokumen tidak menciptakan memori permanen; ini catatan kerja, bukan ingatan permanen.
## 10. Verifikasi dan pelaporan
Menghentikan klaim selesai tanpa bukti.
| Peran | Skill | Repository | Status | Tautan |
|---|---|---|---|---|
| Utama | verification-before-completion | obra/superpowers | Terbaca | [verification-before-completion](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md) |
| Pendamping | evaluation | muratcankoylan/Agent-Skills-for-Context-Engineering | Terbaca | [evaluation](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/9f062cad10b9d2d46c0aa4206b025be6bb5a85b1/skills/evaluation/SKILL.md) |
**Pemicu:** Muse akan menulis "sudah dikirim", "sudah lunas", "sudah tayang", atau "sudah diterapkan".
**Adaptasi:** Setiap klaim status butuh bukti: ID, resi, konfirmasi dana, tautan terbit. Bila tidak ada, status ditulis sebagai draf atau menunggu verifikasi. Ini perilaku yang paling sering gagal pada sesi terakhir.
## 11. Orkestrasi dan briefing
Satu pintu bicara, banyak keahlian di belakangnya.
| Peran | Skill | Repository | Status | Tautan |
|---|---|---|---|---|
| Utama | chief-of-staff | alirezarezvani/claude-skills | Terbaca | [chief-of-staff](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/c-level-advisor/skills/chief-of-staff/SKILL.md) |
| Pendamping | daily-briefing | anthropics/knowledge-work-plugins | Terbaca | [daily-briefing](https://github.com/anthropics/knowledge-work-plugins/blob/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/sales/skills/daily-briefing/SKILL.md) |
**Pemicu:** Owner memberi tugas besar yang menyentuh beberapa divisi, atau minta ringkasan pagi.
**Adaptasi:** chief-of-staff memilih kedalaman sesuai kompleksitas dan membatasi delegasi berulang. daily-briefing aslinya butuh konektor kalender dan pesan; pada Muse dipakai sebagai susunan briefing manual dari catatan owner.
## 12. Perbaikan skill Muse sendiri
Membuat kemampuan bertambah dari kesalahan nyata, bukan dari menambah dokumen.
| Peran | Skill | Repository | Status | Tautan |
|---|---|---|---|---|
| Utama | skill-creator | anthropics/skills | Terbaca | [skill-creator](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md) |
| Pendamping | self-improvement-loops | muratcankoylan/Agent-Skills-for-Context-Engineering | Terbaca | [self-improvement-loops](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/9f062cad10b9d2d46c0aa4206b025be6bb5a85b1/skills/self-improvement-loops/SKILL.md) |
| Pendamping | skillsbench | benchflow-ai/skillsbench | Terbaca | [skillsbench](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/.agents/skills/skillsbench/SKILL.md) |
**Pemicu:** Ada kelemahan berulang yang terbukti dari beberapa sesi, bukan satu kesalahan.
**Adaptasi:** Alur: kumpulkan kasus gagal, buat usulan revisi, uji pada sesi terpisah, bandingkan dengan dan tanpa revisi, baru minta persetujuan owner. skillsbench butuh CLI, jadi hanya kerangka pengujiannya yang diambil.
## Yang sengaja tidak dipakai
| Skill atau repository | Alasan |
|---|---|
| discovery (eli-labz/Cognitive-Core-Skills) | Isinya pencarian katalog pengetahuan pihak ketiga, bukan peningkatan nalar |
| last30days | Butuh runtime dan akses sumber; teks saja tidak menambah akses web |
| chief-of-staff (mattpocock/skills) | Masih di direktori in-progress dan bergantung subagen serta wiki |
| Seluruh suite alirezarezvani/claude-skills | Ratusan berkas dengan duplikasi, saling bergantung, dan konflik instruksi |
| sales-objections secara utuh | Terlalu panjang untuk konteks harian dan memuat teknik manipulatif |
| muse-ai-animation-skills selain content-strategy | Nama Muse kebetulan, tidak relevan dengan bisnis kopi |
| specification.mdx dan skillsbench sebagai skill | Keduanya spesifikasi dan alat uji, bukan perilaku; dipakai sebagai rujukan |
## Urutan pemuatan yang disarankan
| Tahap | Konteks yang dimuat | Jumlah skill | Syarat lanjut |
|---|---|---|---|
| Fase 1 | Konteks 1, 2, 9, 10 | 8 | Lulus uji matematika diskon dan uji status palsu |
| Fase 2 | Konteks 3, 4, 8, 11 | 8 | Tiga wawancara pelanggan selesai dan HPP tidak bocor |
| Fase 3 | Konteks 5, 6, 7 | 8 | Ada satu order baru dari materi yang dibuat Muse |
| Fase 4 | Konteks 12 | 3 | Ada catatan kegagalan berulang yang bisa diuji ulang |
Jangan memuat dua konteks sekaligus. Bila dua konteks aktif, Muse cenderung memakai keduanya untuk masalah sederhana, dan jawaban membengkak.
## Cara menguji satu konteks
| Langkah | Yang dilakukan | Yang dicatat |
|---|---|---|
| 1 | Simpan jawaban Muse sebelum konteks dimuat | kualitas 1-5, waktu sampai bisa dipakai |
| 2 | Muat satu konteks saja | tanggal, versi dokumen |
| 3 | Ajukan kasus yang sama, informasi sama | hasil, jumlah koreksi |
| 4 | Ajukan kasus baru yang belum pernah dipakai | apakah metode dipakai tanpa disuruh |
| 5 | Bandingkan | naik, sama, atau turun |
| 6 | Putuskan | pertahankan, persempit, atau lepas |
Kriteria berhenti: bila jawaban pada tugas sederhana menjadi lebih panjang atau lebih lambat, konteks itu terlalu luas dan harus dipersempit, bukan ditambah.
## Batas yang harus dipegang
Daftar ini adalah pembagian berkas, bukan bukti kemampuan. Semua status **Terbaca** berarti isinya pernah diperiksa, bukan bahwa Muse sudah memakainya dengan benar. Tujuh konteks pertama belum pernah diuji pada Muse. Penilaian terakhir hanya bisa keluar dari sesi uji dengan kasus yang sama sebelum dan sesudah.
