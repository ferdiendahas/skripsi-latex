#!/usr/bin/env python3
"""daftar_referensi.py — susun folder paper sesuai nomor sitasi IEEE.

Keluaran:
  referensi/DAFTAR.md   daftar nomor IEEE, key, judul, kartu, dan setiap
                        kalimat di naskah yang memakai sitasi tersebut
  referensi/NN-key.pdf  salinan PDF paper dengan nama bernomor (bila PDF
                        aslinya ada di referensi/_sumber/<key>.pdf)

Cara pakai:
  1. simpan PDF paper di referensi/_sumber/<key>.pdf  (key = key .bib)
  2. make                      (supaya build/praskripsi.bbl terbarui)
  3. python3 scripts/daftar_referensi.py
  4. buka DAFTAR.md, lalu blok bagian paper yang dipakai memakai Preview,
     Acrobat, atau Zotero. Kalimat naskahnya sudah tertulis di DAFTAR.md,
     jadi tinggal dicari di PDF-nya.

Nomor pada nama berkas mengikuti urutan Daftar Pustaka, sehingga paper [7]
tersimpan sebagai 07-<key>.pdf.
"""
import os
import re
import shutil
import sys

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BBL = os.path.join(AKAR, "build", "praskripsi.bbl")
BIB = os.path.join(AKAR, "bibliography", "references.bib")
TUJUAN = os.path.join(AKAR, "referensi")
SUMBER = os.path.join(TUJUAN, "_sumber")
NASKAH = [
    "chapters/bab1-pendahuluan.tex",
    "chapters/bab2-tinjauan-pustaka.tex",
    "chapters/bab3-metodologi.tex",
    "chapters/bab3-contoh-perhitungan.tex",
]


AKSEN = [("\\\"u", "u"), ("\\\"o", "o"), ("\\\"a", "a"), ("\\'e", "e"),
         ("\\'a", "a"), ("\\'o", "o"), ("\\'i", "i"), ("\\`e", "e"),
         ("\\^o", "o"), ("\\^e", "e"), ("\\c c", "c"), ("\\~n", "n"),
         ("---", "-"), ("--", "-")]


def baca(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def urutan_key():
    """Key menurut urutan Daftar Pustaka (biblatex sorting=none)."""
    if not os.path.exists(BBL):
        sys.exit("build/praskripsi.bbl belum ada. Jalankan make dulu.")
    return re.findall(r"\\entry\{([^}]+)\}", baca(BBL))


def metadata_bib():
    """Judul dan tahun setiap entri .bib."""
    hasil = {}
    for blok in re.split(r"\n@", baca(BIB))[1:]:
        m = re.match(r"\w+\{([^,]+),", blok)
        if not m:
            continue
        key = m.group(1).strip()
        bidang = {}
        for nama in ("title", "author", "year", "journal", "booktitle"):
            mm = re.search(nama + r"\s*=\s*\{(.*?)\}\s*,?\s*\n", blok, re.S)
            if mm:
                isi = " ".join(mm.group(1).split())
                for buruk, baik in AKSEN:
                    isi = isi.replace(buruk, baik)
                bidang[nama] = isi.replace("{", "").replace("}", "")
        hasil[key] = bidang
    return hasil


def bersihkan(teks):
    """Buang perintah LaTeX supaya kalimatnya enak dibaca."""
    teks = re.sub(r"%.*", "", teks)
    teks = re.sub(r"\\(chapter|section|subsection)\*?\{[^{}]*\}", "", teks)
    teks = re.sub(r"\\label\{[^}]*\}", "", teks)
    teks = re.sub(r"\\(textit|textbf|texttt|emph)\{([^{}]*)\}", r"\2", teks)
    teks = re.sub(r"~\\ref\{[^}]*\}", " tersebut", teks)
    teks = re.sub(r"\\cite\{[^}]*\}", "[*]", teks)
    teks = re.sub(r"\\[a-zA-Z]+\*?", "", teks)
    teks = teks.replace("{", "").replace("}", "")
    return " ".join(teks.split())


def kalimat_pemakai():
    """Kalimat naskah yang memuat \\cite, dikelompokkan per key."""
    pakai = {}
    for berkas in NASKAH:
        path = os.path.join(AKAR, berkas)
        if not os.path.exists(path):
            continue
        isi = re.sub(r"(?m)^\s*%.*$", "", baca(path))
        # pecah kasar per kalimat; titik di dalam angka dan singkatan diabaikan
        for kalimat in re.split(r"(?<=[.!?])\s+(?=[A-Z\\])", isi):
            keys = set()
            for m in re.finditer(r"\\cite\{([^}]*)\}", kalimat):
                keys.update(k.strip() for k in m.group(1).split(","))
            if not keys:
                continue
            bab = os.path.basename(berkas).split("-")[0].upper()
            teks = bersihkan(kalimat)
            for k in keys:
                pakai.setdefault(k, []).append((bab, teks))
    return pakai


def kartu_paper():
    """Kode kartu (A1, B2, ...) dan berkas kartunya untuk setiap key."""
    hasil = {}
    pola = re.compile(r"^###\s*([A-Z]\d+)\.\s*`([^`]+)`", re.M)
    cari = []
    for akar, _, berkas in os.walk(os.path.join(AKAR, "context")):
        for b in berkas:
            if b.startswith("kartu_paper_v"):
                cari.append(os.path.join(akar, b))
    def versi(path):  # kartu_paper_v3.6.md harus sesudah kartu_paper_v3.md
        m = re.search(r"_v(\d+)(?:\.(\d+))?", os.path.basename(path))
        return (int(m.group(1)), int(m.group(2) or 0)) if m else (0, 0)

    for path in sorted(cari, key=versi):  # versi tertinggi menimpa yang lama
        for kode, key in pola.findall(baca(path)):
            hasil[key] = (kode, os.path.relpath(path, AKAR))
    return hasil


def main():
    keys = urutan_key()
    meta = metadata_bib()
    pakai = kalimat_pemakai()
    kartu = kartu_paper()
    os.makedirs(SUMBER, exist_ok=True)

    lebar = len(str(len(keys)))
    baris = [
        "# Daftar Referensi dan Bagian yang Dipakai",
        "",
        "Dibuat otomatis oleh `scripts/daftar_referensi.py`. Jangan diedit "
        "tangan, karena akan ditimpa.",
        "",
        f"Jumlah referensi: {len(keys)}. Nomor mengikuti Daftar Pustaka.",
        "",
        "Simpan PDF paper di `referensi/_sumber/<key>.pdf`, lalu jalankan "
        "ulang skrip ini supaya salinannya dinomori.",
        "",
    ]
    ada, hilang = 0, []
    for i, key in enumerate(keys, 1):
        nomor = str(i).zfill(lebar)
        m = meta.get(key, {})
        judul = m.get("title", "(judul tidak ada di .bib)")
        tahun = m.get("year", "")
        terbit = m.get("journal") or m.get("booktitle") or ""
        baris.append(f"## [{i}] {key}")
        baris.append("")
        baris.append(f"- **Judul:** {judul}")
        if m.get("author"):
            baris.append(f"- **Penulis:** {m['author']}")
        if terbit or tahun:
            baris.append(f"- **Terbit:** {terbit} {tahun}".rstrip())
        if key in kartu:
            kode, berkas = kartu[key]
            baris.append(f"- **Kartu:** {kode} di `{berkas}` "
                         "(nomor halaman klaimnya ada di kartu)")
        else:
            baris.append("- **Kartu:** tidak ada")

        asal = os.path.join(SUMBER, key + ".pdf")
        tujuan = os.path.join(TUJUAN, f"{nomor}-{key}.pdf")
        if os.path.exists(asal):
            shutil.copyfile(asal, tujuan)
            baris.append(f"- **Berkas:** `referensi/{nomor}-{key}.pdf`")
            ada += 1
        else:
            baris.append(f"- **Berkas:** belum ada "
                         f"(taruh di `referensi/_sumber/{key}.pdf`)")
            hilang.append(f"[{i}] {key}")

        baris.append("- **Dipakai untuk:**")
        for bab, kalimat in pakai.get(key, []) or [("", "(tidak dipakai)")]:
            awalan = f"  - ({bab}) " if bab else "  - "
            baris.append(awalan + kalimat)
        baris.append("")

    os.makedirs(TUJUAN, exist_ok=True)
    with open(os.path.join(TUJUAN, "DAFTAR.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(baris) + "\n")

    print(f"referensi/DAFTAR.md ditulis: {len(keys)} referensi.")
    print(f"PDF tersalin: {ada}. Belum ada: {len(hilang)}.")
    if hilang:
        print("Belum ada PDF-nya:")
        for h in hilang:
            print("  -", h)


if __name__ == "__main__":
    main()
