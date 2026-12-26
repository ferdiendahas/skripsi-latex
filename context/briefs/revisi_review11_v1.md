# Brief: empat perbaikan dari review 11 poin

Dasar: commit `59e1a1f` (v4.1.6). Ada dua patch, karena perubahan rumusan masalah perlu persetujuan dosen.

| Patch | Isi | Kapan diterapkan |
|---|---|---|
| `revisi_review11_v1.patch` | Poin 1, 3, 4, dan penghubung untuk poin 2 | Sekarang |
| `revisi_rm3_v1.patch` | Poin 2: rumusan masalah dan tujuan ketiga | Setelah dosen setuju |

## Cara menerapkan
1. Taruh ketiga berkas di `context/briefs/`.
2. `git apply --check context/briefs/revisi_review11_v1.patch`
3. `git apply context/briefs/revisi_review11_v1.patch`
4. `make`, lalu `python scripts/cek_tata_letak.py build/praskripsi.pdf`
5. Periksa PDF, lalu commit sendiri.
6. Setelah dosen setuju, ulangi langkah 2 sampai 5 dengan `revisi_rm3_v1.patch`.

## Poin 1. Contoh perhitungan manual (3.10)
**Masalah:** target satu baris seharusnya sama dengan `x1` pada baris berikutnya, tetapi angka di tabel tidak mengikuti aturan itu.

**Perubahan:** semua baris diambil dari satu deret *return* permisalan, menit ke-0 sampai ke-11: 0, -1, -3, -3, 1, 2, 3, 0, 1, 2, -3, -2 bp.
- Baris 1-6 menjadi data latih, baris 8-10 menjadi data uji. Baris 7 dibuang oleh *purging*.
- Seluruh tabel dan hitungan sesudahnya ikut berubah.

| Hasil | Lama | Baru |
|---|---|---|
| Gain terbesar (`x1 < 0`) | 9,00 | 6,25 |
| Bobot daun | -1,5 dan 1,5 | -1,25 dan 1,25 |
| Prediksi setelah satu pohon | -0,75 dan 0,75 bp | -0,625 dan 0,625 bp |
| MAE *naive forecast* | 133.333,33 | 233.333,33 |
| MAE XGBoost | 108.333,33 | 212.500 |
| RMSE XGBoost | 125.000 | 237.500 |
| MAPE XGBoost | 0,0108% | 0,0213% |
| MAE relatif | -18,75% | -8,93% |

**Pengecekan:** pemecahan, bobot daun, prediksi, dan metriknya sama dengan keluaran pustaka `xgboost`. Pustaka itu menulis Gain 12,5, karena tidak memakai faktor 1/2 pada Persamaan Gain.

## Poin 2. Dugaan di latar belakang dan rumusan masalah ketiga
**Masalah:** latar belakang menduga TPE lebih akurat daripada *default*, tetapi tidak ada rumusan masalah yang menyebut *default*.

**Di patch pertama:** 3.8, sesudah Tabel Pemetaan Skenario, mendapat penjelasan bahwa penilaian pada rumusan masalah ketiga sekaligus memeriksa kedua dugaan tersebut. Rumusan masalah tidak berubah.

**Di patch kedua:**
- Rumusan masalah 3: "Seberapa akurat prediksi harga BTC/IDR yang dihasilkan model XGBoost dengan optimasi TPE berdasarkan nilai MAE, RMSE, dan MAPE, **bila dinilai terhadap *naive forecast* dan XGBoost dengan pengaturan *default***?"
- Tujuan 3: "... berdasarkan nilai MAE, RMSE, dan MAPE, **lalu menilainya terhadap *naive forecast* dan XGBoost dengan pengaturan *default***."

**Perhatian:** rumusan masalah 3 diringkas pada 25 Desember karena dospem 2 meminta fokus pada prediksi, bukan perbandingan. Karena itu dipakai kata "dinilai terhadap", bukan "dibandingkan dengan". Bila dosen tidak setuju, patch kedua tidak perlu dipakai.

**Pertanyaan untuk dosen:** "Apakah rumusan masalah ketiga boleh menyebut *naive forecast* dan XGBoost *default* sebagai acuan penilaian? Fokusnya tetap prediksi, dan tidak ada model lain yang ditambahkan."

## Poin 3. Dua penelitian terdahulu ditambahkan (2.1)
**Masalah:** Jaquart dkk. (2021) dan Chen dkk. (2020) hanya disebut di Bab I, padahal data keduanya paling dekat dengan penelitian ini.

**Perubahan:** masing-masing mendapat satu paragraf dan satu baris di Tabel 2.1. Jumlah penelitian terdahulu menjadi sepuluh.

| Klaim | Lokasi di PDF |
|---|---|
| Jaquart: data 11 Maret - 10 Desember 2019, pemilihan parameter pada data validasi | hlm. PDF 7 |
| Jaquart: dua kelas menurut median *return* data latih, horizon 1, 5, 15, 60 menit | hlm. PDF 6 |
| Jaquart: model *gradient boosting*-nya XGBoost | hlm. PDF 10 |
| Jaquart: akurasi 0,511 - 0,557, dinilai terhadap 50% | hlm. PDF 11, Tabel 3 |
| Chen: target arah harga | hlm. PDF 4 |
| Chen: data 5 menit, 17 Juli 2017 - 17 Januari 2018 | hlm. PDF 7 |
| Chen: memakai parameter *default* | hlm. PDF 10, bagian 4.3 |
| Chen: akurasi XGBoost 0,654 dan LSTM 0,672 | hlm. PDF 11, Tabel 12 |

Celah penelitian tidak berubah, karena keduanya memprediksi arah, bukan nilai harga. Keduanya tidak masuk Tabel 2.4, karena tabel itu dibatasi terbitan 2022 sampai 2026 (3.2).

## Poin 4. Puoti dkk. di Tabel 2.4
"optimasi *hyperparameter*" di kolom "Belum dilakukan" menjadi "*tuning* XGBoost tidak disebut", sama dengan Tabel 2.1. Teks paper sudah dicek dan tidak menyebut *tuning* pada modelnya.

## Tata letak
Tabel 2.1 dan Gambar 2.9 memakai `[t]`, bukan `[H]`. Dengan `[H]`, tambahan isi meninggalkan ruang kosong lebih dari 10 cm. Akibatnya, sebagian penjelasan muncul sebelum tabel atau gambarnya.

## Hasil pengecekan
- 59 halaman, 0 rujukan rusak, nomor sitasi dan urutan Daftar Pustaka tidak berubah.
- Compile dilakukan tanpa opsi `ketat`, karena huruf Times New Roman tidak tersedia di sini. Pemenggalan halaman di laptop dapat sedikit berbeda.
- `CLAUDE.md` mendapat satu catatan perubahan.

## Tidak diubah
Judul, latar belakang, batasan masalah, desain eksperimen, dan `references.bib`.
