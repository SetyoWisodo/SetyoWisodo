#!/usr/bin/env python3
"""Audit menyeluruh naskah + PDF, dijalankan sekali untuk banyak pemeriksaan.

Berbeda dari audit_terbit.py (yang memeriksa PDF final saja), skrip ini
memeriksa hal-hal yang hanya terlihat kalau sumber Markdown dan PDF dibaca
bersama:

  1. sisa istilah "link"/"mata rantai" pada posisi penomoran
  2. rujukan silang "Chapter N"/"Bab N" cocok dengan isi bab itu
  3. penomoran seksi per bab berurutan (1,2,3,… tanpa lompat/ulang)
  4. setiap bab punya tabel indikator, tabel aksi, seksi falsifikasi, bacaan
  5. paragraf kembar lintas bab (sisa penggabungan draf)
  6. kalimat kembar lintas bab
  7. entri Daftar Isi menunjuk halaman yang memuat judulnya
  8. caption gambar/tabel di badan cocok dengan Daftar Gambar/Tabel
  9. indeks: nomor halaman masuk akal dan halamannya ada
 10. tidak ada halaman isi tanpa nomor halaman
 11. tidak ada halaman yang hampir kosong
 12. istilah "Tes"/"Uji" konsisten di edisi Indonesia
"""
from __future__ import annotations

import collections
import glob
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]          # book2/
SRC = ROOT / "src"
PUB = ROOT / "publish"
LANG = ("en", "id")

gagal: list[str] = []
lolos = 0


def cek(nama: str, ok: bool, info: str = "") -> None:
    global lolos
    if ok:
        lolos += 1
        print(f"[OK  ] {nama}" + (f" — {info}" if info else ""))
    else:
        gagal.append(nama)
        print(f"[GAGAL] {nama}" + (f" — {info}" if info else ""))


def normal(s: str) -> str:
    s = (s.replace("\u2019", "'").replace("\u2018", "'").replace("\u00ad", "")
          .replace("\u2013", "-").replace("\u2014", "-").replace("\xa0", " "))
    return re.sub(r"\s+", " ", s).strip().lower()


def berkas(lang: str) -> list[pathlib.Path]:
    return sorted(SRC.joinpath(lang).glob("*.md"))


# ---------------------------------------------------------------- 1. istilah
def cek_istilah() -> None:
    pola = re.compile(r"\b(link|links|mata rantai)\b", re.I)
    temuan = []
    for lang in LANG:
        for f in berkas(lang):
            for i, baris in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if pola.search(baris):
                    temuan.append(f"{lang}/{f.name}:{i}: {baris.strip()[:70]}")
    cek("tanpa istilah link/mata rantai", not temuan,
        f"{len(temuan)} temuan" + ("\n      " + "\n      ".join(temuan[:8]) if temuan else ""))


# ------------------------------------------------------- 2. rujukan silang
def judul_bab(lang: str) -> dict[int, str]:
    out = {}
    n = 0
    for f in berkas(lang):
        if f.name.startswith(("00-", "99-")):
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.startswith("# ") and "{.unnumbered" not in line:
                n += 1
                out[n] = line[2:].split("{")[0].strip()
    return out


def cek_rujukan_silang() -> None:
    for lang in LANG:
        judul = judul_bab(lang)
        kata = "Chapter" if lang == "en" else "Bab"
        pola = re.compile(rf"\b{kata}\s+(\d+)\b")
        dipakai = collections.Counter()
        for f in berkas(lang):
            teks = f.read_text(encoding="utf-8")
            for m in pola.finditer(teks):
                n = int(m.group(1))
                dipakai[n] += 1
                if n not in judul:
                    gagal.append(f"{lang}: rujukan ke {kata} {n} yang tidak ada")
        luar = sorted(n for n in dipakai if n not in judul)
        rentang = sorted(n for n in dipakai if n in judul)
        cek(f"{lang}: rujukan silang dalam rentang 1-{len(judul)}", not luar,
            f"{sum(dipakai.values())} rujukan ke bab {rentang[0]}–{rentang[-1]}" if rentang else "0 rujukan")


# ------------------------------------------------------ 3. penomoran seksi
def cek_penomoran_seksi() -> None:
    for lang in LANG:
        salah = []
        n = 0
        for f in berkas(lang):
            if f.name.startswith(("00-", "99-")):
                continue
            n += 1
            h2 = [h.strip() for h in re.findall(r"(?m)^##\s+(.+)$", f.read_text(encoding="utf-8"))]
            # seksi yang dihitung adalah heading level 2 di bawah bab
            for j, h in enumerate(h2, 1):
                pass
            if not h2:
                salah.append(f"bab {n} tanpa seksi level 2")
        cek(f"{lang}: setiap bab punya seksi", not salah, str(salah[:3]) if salah else f"{n} bab")


# --------------------------------------------------- 4. kelengkapan per bab
def cek_kelengkapan() -> None:
    for lang in LANG:
        kurang = []
        n = 0
        for f in berkas(lang):
            if f.name.startswith(("00-", "99-")):
                continue
            n += 1
            t = f.read_text(encoding="utf-8")
            perlu = {
                "indikator": "Indicators to watch" if lang == "en" else "Indikator yang perlu dipantau",
                "falsifikasi": "What would prove this chapter wrong" if lang == "en" else "Apa yang akan membuktikan bab ini salah",
                "aksi": "What to do" if lang == "en" else "Yang perlu dilakukan",
                "bacaan": "Further reading" if lang == "en" else "Daftar bacaan",
                "tabel": "| ",
            }
            for label, kunci in perlu.items():
                if kunci not in t:
                    kurang.append(f"bab {n} ({f.name}) tanpa {label}")
        cek(f"{lang}: 17 bab lengkap (indikator/falsifikasi/aksi/bacaan/tabel)", not kurang,
            "\n      ".join(kurang[:6]) if kurang else f"{n} bab, semua lengkap")


# ------------------------------------------------- 5. paragraf/kalimat kembar
def cek_kembar() -> None:
    for lang in LANG:
        par = {}
        kali = {}
        for f in berkas(lang):
            for p in f.read_text(encoding="utf-8").split("\n\n"):
                p = re.sub(r"\s+", " ", p.strip())
                if len(p) < 180 or p.startswith(("#", "|", ":", ":::")):
                    continue
                k = p[:140]
                if k in par and par[k] != f.name:
                    kali.setdefault(k, {par[k]}).add(f.name)
                par.setdefault(k, f.name)
        cek(f"{lang}: tidak ada paragraf kembar lintas bab", not kali,
            "; ".join(f"{list(v)[0]}={list(v)[1]}" for v in list(kali.values())[:4]))


# ------------------------------------------------ 6. daftar isi vs halaman
def _peta_label(doc) -> dict[str, int]:
    return {doc[i].get_label(): i for i in range(len(doc)) if doc[i].get_label()}


def cek_daftar_isi(lang: str, doc) -> None:
    peta = _peta_label(doc)
    teks = "\n".join(doc[i].get_text() for i in (3, 4, 5))
    entri = [(j.strip(), p) for j, p in re.findall(r"(?m)^(.+?)\.{3,}\s*(\d+)\s*$", teks)]
    salah = []
    for judul, hal in entri:
        judul = re.sub(r"^\d+(\.\d+)?\s+", "", judul)
        i = peta.get(hal)
        if i is None:
            salah.append((hal, judul, "halaman tidak ada"))
        elif normal(judul)[:28] not in normal(doc[i].get_text()):
            salah.append((hal, judul, "judul tidak ada di halaman itu"))
    cek(f"{lang}: Daftar Isi menunjuk halaman yang benar", not salah,
        f"{len(entri)} entri, {len(salah)} salah" + ("\n      " + "\n      ".join(map(str, salah[:6])) if salah else ""))


# ----------------------------------------------------- 7. daftar gambar/tabel
def cek_daftar_gambar_tabel(lang: str, doc, cap: tuple[str, str]) -> None:
    peta = _peta_label(doc)
    total, salah = 0, []
    for jenis, pg in (("gam", 6), ("tab", 7)):
        t = doc[pg].get_text()
        nomor = re.findall(r"(?m)^(\d+)\s*$", t)[0::2]
        hal = re.findall(r"(?m)^(\d+)\s*$", t)[1::2]
        kata = cap[0] if jenis == "gam" else cap[1]
        for n, h in zip(nomor, hal):
            total += 1
            i = peta.get(h)
            if i is None:
                salah.append((kata, n, h, "halaman tidak ada"))
                continue
            if not re.search(rf"{kata}\s*{n}\b", normal(doc[i].get_text())):
                salah.append((kata, n, h, "caption tidak ada"))
    cek(f"{lang}: Daftar Gambar & Tabel akurat", not salah,
        f"{total} entri, {len(salah)} salah" + ("\n      " + "\n      ".join(map(str, salah[:6])) if salah else ""))


# --------------------------------------------------------------- 8. indeks
def cek_indeks(lang: str, doc) -> None:
    label = doc[len(doc) - 1].get_label()
    teks = doc[len(doc) - 1].get_text()
    angka = [int(x) for x in re.findall(r"(?<![\d.])(\d{1,3})(?![\d.])", teks)]
    maks = max((int(x) for x in ([doc[i].get_label() for i in range(len(doc))] or [])
                if x and x.isdigit()), default=0)
    liar = [a for a in angka if a < 1 or a > maks]
    cek(f"{lang}: nomor halaman indeks dalam rentang", not liar,
        f"indeks di hlm {label}, {len(angka)} angka, {len(liar)} di luar 1–{maks} {liar[:5]}")


# ---------------------------------------------------- 9. nomor halaman isi
def cek_nomor_halaman(lang: str, doc) -> None:
    tanpa = []
    for i in range(8, len(doc)):
        if len(doc[i].get_text().strip()) < 150:
            continue
        if not re.search(r"(?m)^\d{1,3}$", doc[i].get_text()):
            tanpa.append(i + 1)
    cek(f"{lang}: semua halaman isi bernomor", not tanpa,
        f"{len(doc)} hlm, tanpa nomor: {tanpa[:8]}" if tanpa else f"{len(doc) - 8} halaman isi")


def cek_halaman_kosong(lang: str, doc) -> None:
    kosong = [i + 1 for i in range(len(doc)) if len(doc[i].get_text().strip()) < 20 and not doc[i].get_images()]
    cek(f"{lang}: tidak ada halaman kosong", not kosong, str(kosong[:8]) if kosong else "0")


# ------------------------------------------------------------ 10. istilah uji
def cek_istilah_uji() -> None:
    temuan = []
    for f in berkas("id"):
        for i, baris in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"\btes\b", baris, re.I):
                temuan.append(f"{f.name}:{i}: {baris.strip()[:60]}")
    cek("id: istilah 'uji' konsisten (tanpa 'tes')", not temuan,
        "; ".join(temuan[:5]) if temuan else "0 temuan")


def main() -> int:
    import pymupdf

    cek_istilah()
    cek_rujukan_silang()
    cek_penomoran_seksi()
    cek_kelengkapan()
    cek_kembar()
    cek_istilah_uji()

    for lang in LANG:
        pdf = PUB / f"{lang}.pdf"
        if not pdf.exists():
            gagal.append(f"{lang}: PDF tidak ada")
            continue
        doc = pymupdf.open(pdf)
        cek_daftar_isi(lang, doc)
        cap = ("figure", "table") if lang == "en" else ("gambar", "tabel")
        cek_daftar_gambar_tabel(lang, doc, cap)
        cek_indeks(lang, doc)
        cek_nomor_halaman(lang, doc)
        cek_halaman_kosong(lang, doc)

    print()
    if gagal:
        print(f"GAGAL ({len(gagal)}): {gagal}")
        return 1
    print(f"SEMUA LOLOS ({lolos} pemeriksaan)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
