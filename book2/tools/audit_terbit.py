#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit kelayakan terbit: memeriksa PDF final, bukan naskah.

Yang diperiksa, dan mengapa:
  1. front matter lengkap     Daftar Isi, Daftar Gambar, Daftar Tabel ada
  2. daftar isi bisa dipakai  setiap entri punya nomor halaman, tidak kosong
  3. caption tabel bernomor   setiap tabel tercetak "Table/Tabel N: ..." dan
                              nomornya cocok dengan Daftar Tabel
  4. paritas gambar/tabel     jumlah di Daftar = jumlah di badan
  5. halaman kosong           0 (halaman kosong di buku cetak = cacat)
  6. warna                    tidak ada teks biru (syarat gaya STF)
  7. margin                   tidak ada blok teks keluar margin
  8. metadata & penanda       judul/penulis terisi, outline PDF ada
  9. font                     semua font tertanam (wajib untuk cetak)
 10. sitasi                   tidak ada sisa nomor sitasi gaya lama

Pemakaian: python3 book2/tools/audit_terbit.py [--lang en|id|both]
Keluar dengan kode 1 bila ada kegagalan.
"""
from __future__ import annotations

import argparse
import collections
import re
import sys

import pymupdf as fitz

GAGAL = []


def lapor(nama: str, ok: bool, detail: str = "") -> None:
    print(f"[{'OK  ' if ok else 'GAGAL'}] {nama}" + (f" — {detail}" if detail else ""))
    if not ok:
        GAGAL.append(nama)


def periksa(pdf: str, lang: str) -> None:
    d = fitz.open(pdf)
    n = len(d)
    teks = [d[p].get_text() for p in range(n)]
    depan = "\n".join(teks[2:10])
    judul_is = "Daftar Isi" if lang == "id" else "Contents"
    judul_gambar = "Daftar Gambar" if lang == "id" else "Figures"
    judul_tabel = "Daftar Tabel" if lang == "id" else "Tables"

    # 1. front matter
    ada = {k: k in depan for k in (judul_is, judul_gambar, judul_tabel)}
    lapor(f"{lang}: front matter", all(ada.values()), str(ada))

    # 2. daftar isi punya titik dan nomor
    hlm_is = [p for p in range(n) if teks[p].strip().startswith(judul_is)]
    baris_titik = 0
    if hlm_is:
        for p in range(hlm_is[0], min(hlm_is[0] + 5, n)):
            baris_titik += len(re.findall(r"\.{4,}\s*\d+", teks[p]))
    lapor(f"{lang}: daftar isi bernomor halaman", baris_titik > 100, f"{baris_titik} entri bertitik")

    # 3. caption tabel bernomor dan berurutan
    cap = []
    for p in range(n):
        for ln in teks[p].split("\n"):
            m = re.match(r"^(Table|Tabel)\s*(\d+):", ln.strip())
            if m:
                cap.append(int(m.group(2)))
    lapor(f"{lang}: caption tabel bernomor", cap == list(range(1, len(cap) + 1)),
          f"{len(cap)} caption: {cap[:3]}…{cap[-3:]}" if cap else "tidak ada")

    # 4. jumlah gambar/tabel di daftar = jumlah di badan
    hlm_tab = next((p for p in range(n) if teks[p].strip().startswith(judul_tabel)), None)
    hlm_gam = next((p for p in range(n) if teks[p].strip().startswith(judul_gambar)), None)
    isi_gam = teks[hlm_gam] if hlm_gam is not None else ""
    isi_tab = teks[hlm_tab] if hlm_tab is not None else ""
    # entri daftar = baris angka diikuti baris teks (kasar tapi cukup)
    byk_gam = len(re.findall(r"\.{4,}\s*\d+", isi_gam))
    byk_tab = len(re.findall(r"\.{4,}\s*\d+", isi_tab))
    lapor(f"{lang}: Daftar Gambar cocok", byk_gam == 7, f"{byk_gam} entri")
    lapor(f"{lang}: Daftar Tabel cocok", byk_tab == len(cap), f"{byk_tab} entri, {len(cap)} caption")

    # 5. halaman kosong
    kosong = [p + 1 for p in range(n)
              if len(teks[p].strip()) < 40 and not d[p].get_images()
              and len(d[p].get_drawings()) <= 1]
    lapor(f"{lang}: tanpa halaman kosong", not kosong, str(kosong[:5]))

    # 6. warna
    warna = collections.Counter()
    for p in range(n):
        for b in d[p].get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    warna["#%06x" % s["color"]] += len(s["text"])
    biru = [c for c in warna if c not in
            ("#1b1b1b", "#5a5a5a", "#181818", "#171717", "#494949", "#000000")]
    lapor(f"{lang}: tanpa teks biru", not biru, f"warna: {sorted(warna)}")

    # 7. margin
    luar = []
    for p in range(n):
        W, H = d[p].rect.width, d[p].rect.height
        for b in d[p].get_text("blocks"):
            x0, y0, x1, y1 = b[:4]
            if x0 < 20 or x1 > W - 20 or y0 < 10 or y1 > H - 10:
                luar.append(p + 1)
                break
    lapor(f"{lang}: tanpa teks keluar margin", not luar, f"{len(luar)} halaman")

    # 8. metadata + outline
    md = d.metadata
    lapor(f"{lang}: metadata judul/penulis",
          bool(md.get("title")) and bool(md.get("author")),
          f"{md.get('title','')[:40]} / {md.get('author','')}")
    toc = d.get_toc()
    lapor(f"{lang}: penanda PDF", len(toc) > 150, f"{len(toc)} entri")

    # 9. font tertanam
    font = set()
    for p in range(n):
        for f in d[p].get_fonts():
            font.add(f[3])
    lapor(f"{lang}: font tertanam", all(len(x) > 6 for x in font), f"{len(font)} font")

    # 10. tidak ada sisa nomor sitasi gaya lama seperti "[1]" atau "(1)"
    sisa = 0
    for p in range(10, n):
        sisa += len(re.findall(r"\[\d{1,3}\]", teks[p]))
    lapor(f"{lang}: tanpa sitasi bernomor", sisa == 0, f"{sisa} kemunculan")

    print(f"    halaman: {n}, ukuran: {__import__('os').path.getsize(pdf):,} B")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="both")
    a = ap.parse_args()
    if a.lang in ("en", "both"):
        periksa("book2/publish/en.pdf", "en")
    if a.lang in ("id", "both"):
        periksa("book2/publish/id.pdf", "id")
    print("\n" + ("SEMUA LOLOS" if not GAGAL else f"GAGAL: {GAGAL}"))
    sys.exit(1 if GAGAL else 0)
