#!/usr/bin/env python3
"""Bangun PDF buku 17 bab dari berkas Markdown di src/<lang>/.

Alur: markdown --pandoc(filter.lua)--> typst --> main.typ --> PDF.
Jalankan dari mana saja: python3 book2/build.py [--lang id] [--out foo.pdf]
"""
from __future__ import annotations

import argparse
import csv
import json
import pathlib
import re
import sys

try:
    import pypandoc
    import typst
except ImportError as exc:  # pragma: no cover
    sys.exit("Butuh pypandoc + typst: pip install pypandoc_binary typst")

ROOT = pathlib.Path(__file__).resolve().parent
REF = ROOT / "reference"
TPL = ROOT / "template"
GEN = ROOT / ".gen"


def esc(s: str) -> str:
    out = []
    for ch in s:
        if ch in "\\\"#$":
            out.append("\\" + ch)
        elif ch in "[]@<>`*_":
            out.append("\\" + ch)
        else:
            out.append(ch)
    return "".join(out)


def esc_md(s: str) -> str:
    """Escape seperti esc(), tetapi *teks* markdown menjadi #emph[teks]."""
    if s.count("*") >= 2:
        bagian = s.split("*")
        out = []
        for i, b in enumerate(bagian):
            out.append(f"#emph[{esc(b)}]" if i % 2 == 1 else esc(b))
        return "".join(out)
    return esc(s)



def bungkus_indeks(typ: str, lang: str, pola: list[tuple[str, str]]) -> str:
    """Bungkus badan bab dengan #idx-marks supaya istilah terdaftar di indeks.

    Pola adalah regex Typst; hanya istilah yang benar-benar muncul yang dipakai.
    """
    aktif = [(t, r) for t, r in pola if re.search(r, typ)]
    if not aktif:
        return typ
    daftar = ", ".join(f'("{esc(t)}", "{r}")' for t, r in aktif)
    return f'#import "../../template/book.typ": idx-marks\n#idx-marks(({daftar},))[\n{typ}\n]'


def baca_indeks(lang: str) -> list[tuple[str, str]]:
    """Baca reference/indeks.csv -> [(istilah, pola)] untuk satu bahasa."""
    csv_path = REF / "indeks.csv"
    if not csv_path.exists():
        return []
    out = []
    with csv_path.open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if lang == "id":
                out.append((r["istilah_id"], r["pola_id"]))
            else:
                out.append((r["istilah_en"], r["pola_en"]))
    return out


def label_sitasi() -> pathlib.Path:
    """Tulis peta kunci -> "(Penulis, tahun)" untuk gaya rujukan dalam paragraf."""
    csv_path = REF / "bibliografi.csv"

    def nama_ringkas(penulis: str) -> str:
        p = penulis.strip()
        if "," in p:  # format "Famili, Inisial."
            fam = p.split(",")[0].strip()
            rest = p.split(",", 1)[1]
            if "et al." in rest:
                return fam + " et al."
            if "&" in p:
                return fam + " & " + p.split("&")[-1].strip().split(",")[0].strip()
            return fam
        return p  # nama lembaga

    label = {}
    with csv_path.open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            label[r["kunci"]] = f'{nama_ringkas(r["penulis"])}, {r["tahun"]}'
    out = GEN / "cite-labels.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(label, ensure_ascii=False), encoding="utf-8")
    return out


def convert(md_file: pathlib.Path, out_file: pathlib.Path, lang: str) -> None:
    out_file.parent.mkdir(parents=True, exist_ok=True)
    text = pypandoc.convert_file(
        str(md_file),
        "typst",
        format="markdown+smart+pipe_tables+footnotes",
        extra_args=[
            f"--lua-filter={TPL / 'filter.lua'}",
            f"--metadata=lang:{lang}",
            f"--metadata=cite-labels:{label_sitasi()}",
            "--wrap=none",
        ],
    )
    # Berkas pembuka (00-*) berisi judul pengantar: tanpa nomor bab, sehingga
    # penomoran bab tetap 1..N. Struktur: tambahkan "unnumbered" pada heading 1.
    if md_file.name.startswith("00-"):
        text = text.replace("= ", "= ", 1)
        if text.startswith("= "):
            text = "#heading(level: 1, numbering: none)" + text.split("\n", 1)[1].join(["\n", ""]) if False else text
        baris = text.split("\n")
        for i, ln in enumerate(baris):
            if ln.startswith("= "):
                baris[i] = "#heading(level: 1, numbering: none)[" + ln[2:].strip() + "]"
                break
        text = "\n".join(baris)
    # Pandoc menulis H1 sebagai "=" sehingga H2 menjadi "=" dan H3 menjadi "==".
    # Naikkan H3 ke level 3 supaya gaya heading level 3 di templat terpakai.
    baris = []
    in_fence = False
    for ln in text.split("\n"):
        if ln.startswith("```"):
            in_fence = not in_fence
        # H2 (##) -> "== " (level 2). H3 (###) -> "=== " (level 3) yang tidak
        # dikenali templat, jadi tulis ulang sebagai heading level 3 eksplisit.
        if not in_fence and ln.startswith("=== "):
            baris.append("#heading(level: 3, outlined: false)[" + ln[4:].split(" <")[0].strip() + "]")
        else:
            baris.append(ln)
    text = "\n".join(baris)
    # Berkas tanpa nomor bab (pengantar & catatan sumber): subjudul tidak
    # dimasukkan ke penanda PDF, supaya struktur penanda tetap bab/bagian.
    if md_file.name.startswith(("00-", "99-")):
        baris = []
        for ln in text.split("\n"):
            if ln.startswith("== "):
                judul = ln[3:].split("{")[0].strip()
                baris.append(f"#heading(level: 2, outlined: false)[{judul}]")
            else:
                baris.append(ln)
        text = "\n".join(baris)
    out_file.write_text(
        '#import "../../template/book.typ": *\n' + text, encoding="utf-8")


def extract_title(md_file: pathlib.Path) -> str:
    for line in md_file.read_text(encoding="utf-8").splitlines():
        if line.startswith("# ") and "{.part" not in line:
            return re.sub(r"^#\s+", "", line).strip()
        if line.startswith("# ") and "{.part" in line:
            return re.sub(r"\s*\{\.part.*$", "", line[2:]).strip()
    return md_file.stem


def sitasi_dipakai(gen_dir: pathlib.Path) -> list[str]:
    """Kunci sitasi yang dipakai, dibaca dari penanda #cite-key di berkas typst."""
    found: list[str] = []
    pola = re.compile(r'cite-key\("([^"]+)"\)')
    for f in sorted(gen_dir.glob("*.typ")):
        if f.name.startswith("zz-"):
            continue
        for m in pola.finditer(f.read_text(encoding="utf-8")):
            for k in m.group(1).split("; "):
                k = k.strip().lstrip("@")
                if k and k not in found:
                    found.append(k)
    return found



def tulis_pustaka(gen_dir: pathlib.Path) -> int:
    """Daftar pustaka gaya Surviving the Future: alfabetis, tanpa nomor,
    'Famili, Inisial. tahun. Judul (miring). Penerbit. doi:…'."""
    csv_path = REF / "bibliografi.csv"
    if not csv_path.exists():
        return 0
    with csv_path.open(encoding="utf-8") as fh:
        bib = {r["kunci"]: r for r in csv.DictReader(fh)}
    terpakai = set(sitasi_dipakai(gen_dir))
    urut = sorted(
        (k for k in terpakai if k in bib),
        key=lambda k: (bib[k]["penulis"].lower().replace("’", "'"),
                       bib[k]["tahun"], bib[k]["kunci"] if "kunci" in bib[k] else ""),
    )
    baris = []
    for k in urut:
        r = bib[k]
        nama = r.get("penulis", "")
        tahun, judul, terbit = r["tahun"], r["judul"], r["penerbit"]
        ident = (r.get("identifier") or "").strip()
        if ident and not ident.lower().startswith("isbn"):
            if not ident.lower().startswith("doi:"):
                ident = "doi:" + ident
            tautan = ident[4:]
            ident_typ = (f' #link("https://doi.org/{esc(tautan)}")'
                         f'[#text(fill: ink)[{esc(ident)}]]')
        elif ident:
            ident_typ = f" {esc(ident)}"
        else:
            ident_typ = ""
        baris.append(
            f'#bibentry[{esc(nama)} {esc(tahun)}. #emph[{esc(judul)}]. {esc(terbit)}.{ident_typ}]')
    gen_dir.joinpath("zz-pustaka.typ").write_text(
        '#import "../../template/book.typ": *\n' + "\n".join(baris), encoding="utf-8")
    return len(urut)


def build(lang: str, out_pdf: pathlib.Path) -> pathlib.Path:
    meta = json.loads((ROOT / f"meta_{lang}.json").read_text(encoding="utf-8"))
    src = ROOT / "src" / lang
    files = sorted(src.glob("*.md"))
    if not files:
        sys.exit(f"Tidak ada berkas .md di {src}")

    gen = GEN / lang
    gen.mkdir(parents=True, exist_ok=True)

    # judul pendek pilihan, supaya kepala halaman terbaca wajar (bukan potongan
    # frasa) dan tetap muat satu baris pada 9pt
    SHORT = {
        "id": {
            2: "Krisis Tidak Datang Sekaligus",
            3: "Indonesia sebagai Pembaca",
            4: "Panas, Pembunuh Tak Terlihat",
            5: "Air: Terlalu Banyak",
            6: "Pangan: Satu Panen Gagal",
            7: "Penyakit yang Bergerak",
            8: "Uang: Asuransi dan Bantuan",
            9: "Infrastruktur sebagai Rantai",
            10: "Modal Sosial",
            11: "Pengetahuan: Ramalan",
            12: "Perpindahan",
            13: "Keadilan: Siapa Mengemisikan",
            14: "Ketidakpastian",
            15: "Rumah Tangga",
            16: "Komunitas dan Kota",
            17: "Membaca Klaim",
        },
        "en": {
            1: "Hazard, Exposure, Vulnerability",
            2: "Crisis Does Not Arrive Alone",
            3: "Indonesia as Reader",
            4: "Heat, the Invisible Killer",
            5: "Water: Too Much",
            6: "Food: One Harvest Fails",
            7: "Disease That Moves",
            8: "Money: Insurance and Aid",
            9: "Infrastructure as a Chain",
            10: "Social Capital",
            11: "Knowledge: Forecasts",
            12: "Displacement",
            13: "Justice: Who Emits",
            14: "Uncertainty",
            15: "Households",
            16: "Communities and Cities",
            17: "Reading the Claims",
        },
    }

    # judul pendek per bab, untuk kepala halaman
    titles = []
    num = 0
    for f in files:
        # 00-* dan 99-* tidak menaikkan counter bab
        if f.name.startswith(("00-", "99-")):
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            if not line.startswith("# "):
                continue
            if "{.unnumbered" in line:
                continue
            num += 1
            title = line[2:].split("{")[0].strip()
            short = title.split("—")[0].strip()
            # kepala halaman harus muat satu baris pada 9pt: potong pada koma
            # atau titik dua terakhir yang masih di bawah ±34 karakter.
            if len(short) > 30:
                for sep in (": ", ", "):
                    if sep in short:
                        head = short.split(sep)[0].strip()
                        if 4 < len(head) <= 34:
                            short = head
                            break
                else:
                    # tidak ada pemisah: potong pada kata terakhir yang muat
                    words = short.split()
                    while len(" ".join(words)) > 30:
                        words.pop()
                    if len(words) >= 2:
                        short = " ".join(words)
            short = SHORT.get(lang, {}).get(num, short)
            titles.append((num, short))

    short_typ = "(" + ", ".join(f'"{n}": "{esc(v)}"' for n, v in titles) + ",)"

    pola_indeks = baca_indeks(lang)
    includes = []
    for f in files:
        typ = gen / (f.stem + ".typ")
        convert(f, typ, lang)
        if pola_indeks and not f.name.startswith(("00-", "99-")):
            typ.write_text(bungkus_indeks(typ.read_text(encoding="utf-8"), lang, pola_indeks),
                           encoding="utf-8")
        includes.append(typ.relative_to(ROOT).as_posix())

    fonts = sorted({re.sub(r'-(Bold|BoldIt|It|Regular|Semibold|SemiboldIt|Light|Black)$', '', p.stem)
                    for p in (ROOT.parent / "book" / "fonts").glob("*.otf")})
    fontlist = "(" + ", ".join(f'"{f}"' for f in fonts) + ', "DejaVu Serif", "Serif")'
    fontlist = "(" + ", ".join(f'"{f}"' for f in fonts) + ", \"DejaVu Serif\", \"Serif\")" if fonts else "(\"DejaVu Serif\", \"Serif\")"
    n_bib = tulis_pustaka(gen)
    pustaka_isi = ""
    if n_bib:
        isi = (gen / "zz-pustaka.typ").read_text(encoding="utf-8")
        isi = "\n".join(l for l in isi.splitlines() if not l.startswith("#import"))
        judul = "Daftar Pustaka" if lang == "id" else "References"
        # Daftar pustaka mulai di halaman baru, tanpa memaksa halaman ganjil:
        # memaksa ganjil meninggalkan satu halaman kosong setiap kali bab
        # terakhir kebetulan berakhir di halaman ganjil.
        pustaka_isi = (f'\n#pagebreak(weak: true)\n'
                       f'#heading(level: 1, numbering: none, outlined: true)[{judul}]\n'
                       f'#v(6pt)\n{isi}\n')
        print(f"pustaka: {n_bib} entri")

    paruh_depan = [p for p in includes if "/99-" not in p]
    paruh_belakang = [p for p in includes if "/99-" in p]
    body = "\n".join(f'#include "{p}"' for p in paruh_depan)
    body += pustaka_isi
    body += "\n".join(f'\n#include "{p}"' for p in paruh_belakang)

    main = f'''#import "template/book.typ": *

#show: book.with(
  title: "{esc(meta["title"])}",
  subtitle: "{esc(meta["subtitle"])}",
  author: "{esc(meta["author"])}",
  year: "{esc(meta["year"])}",
  publisher: "{esc(meta["publisher"])}",
  lang: "{lang}",
  contents-label: "{esc(meta["contents_label"])}",
  index-label: "{esc(meta["index_label"])}",
  dedication: "{esc(meta["dedication"])}",
  copyright-lines: ({", ".join(f'"{esc_md(x)}"' for x in meta["copyright"]["lines"])},),
  cite-label: "{esc("Cara mengutip buku ini" if lang == "id" else "How to cite this book")}",
  how-to-cite: "{esc_md(meta["how_to_cite"])}",
  isbn: "{esc(meta.get("isbn", ""))}",
  doi: "{esc(meta.get("doi", ""))}",
  review-status: "{esc(meta.get("review_status", ""))}",
  keywords: ({", ".join(f'"{esc(k)}"' for k in meta["keywords"])}),
  chapter-short: {short_typ},
)

#mainmatter[
{body}
]
'''
    (ROOT / "main.typ").write_text(main, encoding="utf-8")
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    typst.compile(str(ROOT / "main.typ"), output=str(out_pdf), root=str(ROOT),
                  font_paths=[str(ROOT.parent / "fonts"), str(ROOT.parent / "book" / "fonts")])
    return out_pdf


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="id")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    out = pathlib.Path(a.out) if a.out else ROOT / "publish" / f"{a.lang}.pdf"
    p = build(a.lang, out)
    print("OK", p, p.stat().st_size, "bytes")
