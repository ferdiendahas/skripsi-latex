# Konteks Skripsi Ferdi — v4.1

Diperbarui: 25 Desember 2026 (v4.0: 25 Desember 2026; v3.9: 2 Desember 2026)
Dokumen ini menggantikan seluruh konteks sebelumnya. Kalau ada dokumen lama yang bertentangan dengan isi di sini, ikuti dokumen ini. Hal ini termasuk blok "ARAH BARU" di `hasil_riset_v4.2.md` dan bagian desain final di `hasil_eksperimen_v3.9.md`, yang belum disesuaikan.

> **Perubahan v4.1 (25 Desember 2026):** isi difokuskan ke prediksi sesuai judul (masukan dospem 2). LightGBM dihapus, RM3 dan tujuan 3 diubah, penelitian pendahuluan diringkas jadi satu paragraf, istilah teknis dijelaskan, dan gambar diperjelas. Data 100 ribu *candle* dan judul sudah disetujui dosen. **Menggantikan:** `konteks_skripsi_v4.0.md` (arsip).
>
> **Perubahan v4.0 (25 Desember 2026):** pembanding final dipangkas jadi *naive forecast*, XGBoost *default*, dan LightGBM + TPE; data final jadi 100.000 *candle* 1 menit (9 Okt – 17 Des 2026); harga *close*; sembilan kombinasi; eksperimen paper 90 ribu data dipisahkan dari penelitian pendahuluan. Bagian 2, 3, dan 5 ditulis ulang. Riwayat v3.0–v3.9 ada di arsip. **Menggantikan:** `konteks_skripsi_v3.9.md` (arsip).

---

## 1. Identitas

- Nama: Ferdi Endahas Ahmad
- Program studi: Informatika, UPN "Veteran" Jawa Timur
- Dosen pembimbing 1: Dr. Rizky Parlika, S.Kom., M.Kom.
- Dosen pembimbing 2: Angga Lisdiyanto, S.Kom., M.Kom.
- Tahap: praskripsi (proposal Bab 1–3)
- Penulisan: LaTeX di VS Code, repo GitHub `ferdiendahas/skripsi-latex`. Ditulis dalam bahasa Indonesia dulu, diterjemahkan ke bahasa Inggris setelah semua bab selesai.

## 2. Arah penelitian saat ini

Penanda sumber: [dosen] arahan dosen, [Ferdi] keputusan Ferdi, [cek] belum dikonfirmasi ke dosen.

- **Judul** (`metadata.tex`) [disetujui dosen]: "Prediksi Harga Bitcoin Jangka Pendek dengan Model XGBoost dan Optimasi Tree-structured Parzen Estimator".
- **Fokus** [dosen]: satu model + satu metode optimasi, yaitu XGBoost + TPE (Optuna). Topiknya prediksi harga, bukan perbandingan model [dospem 2, 25 Des].
- **Objek:** nilai harga BTC/IDR (regresi). Indodax hanya sumber data; penelitian tidak membuat prediksi untuk platform tertentu.
- **Sembilan kombinasi** [Ferdi, 3 Des]: *candle* 1 menit dengan horizon 1, 5, 15, 30, 60 menit; *candle* 5 menit dengan horizon 5, 15, 30, 60 menit. XGBoost + TPE dijalankan pada semuanya. Dipilih satu dari MAE validasi terhadap *naive forecast* yang terkecil; seri → horizon lebih pendek → *candle* 1 menit. MAE validasi kesembilannya dilaporkan.
- **Rumusan masalah:** (1) cara menerapkan XGBoost + TPE; (2) *time frame* dan horizon dengan prediksi paling baik; (3) seberapa akurat prediksinya berdasarkan MAE, RMSE, dan MAPE. RM3 tidak lagi menyebut model pembanding.
- **Acuan penilaian pada kombinasi terpilih** [tafsiran dari masukan dospem 2; cek]: *naive forecast* ($\hat P_{t+h} = P_t$) dan XGBoost *default*. Di naskah disebut "acuan", bukan "model pembanding". Tidak ada model lain.

- **Harga** [Ferdi, 6 Des]: *close* pada kedua *time frame*. Target *return* logaritmik, lalu dikembalikan ke rupiah. 42 fitur dari OHLCV dan waktu.
- **Pembagian data:** 80% awal data latih, 20% akhir data uji, berurutan waktu, dengan *purging* berbasis waktu.
- **Optimasi:** TPE Optuna, 30 *trial* (10 awal acak), *seed* 42, *walk-forward* 5 *fold* di data latih, objektif MAE rupiah, *loss* L2, 8 *hyperparameter*.
- **Evaluasi:** MAE (utama), RMSE, MAPE. Tanpa uji signifikansi, jadi jangan menulis "berbeda signifikan"; tulis "MAE lebih rendah" beserta angkanya.
- **Pengguna:** *trader* jangka pendek.

### Penelitian pendahuluan (1 Des 2026)

- Data 10 Okt – 9 Nov 2026 (44.640 *candle*), harga *typical*, 4 model, 7 metode optimasi, data latih 80/70/60%; 36 + 36 + 12 run. Hasil: XGBoost + TPE (rinci di `hasil_eksperimen_v3.9.md` Bagian 3a).
- Di naskah hanya satu paragraf pada Pembuatan Model XGBoost (3.7) dan disebut "percobaan awal" [Ferdi, 25 Des]. Subbab lengkapnya ada di riwayat git (`3c07229`).
- Tidak dijalankan ulang dengan *close* [Ferdi, 7 Des]. Ditulis sebagai keterbatasan dan hanya sebagai dasar awal, bukan bukti XGBoost paling akurat.
- Datanya menjadi bagian dari data latih eksperimen final, tetapi tidak termasuk data uji.
- Angkanya belum ditulis di Bab I–III sampai dosen mengizinkan (10a).

### Eksperimen paper 90 ribu data (11 Des 2026) — bukan bagian skripsi

- Untuk kebutuhan paper Ferdi (`EKSPERIMEN_UKURAN_DATA.md` di `prediksi_btc`): 4 model, setelan bawaan tanpa optimasi, harga *close*, 5–90 ribu *candle* (9 Okt – 10 Des 2026).
- Peringkat rata-rata: AdaBoost 1,94; LightGBM 2,05; CatBoost 2,38; XGBoost 3,63. Pemenang mengalahkan *naive forecast* hanya pada 3 dari 486 pengujian.
- Jangan disebut "penelitian pendahuluan" dan jangan dipakai mengubah pilihan di skripsi.
- Periodenya mencakup sebagian data uji skripsi (±3–10 Des 2026). Karena itu naskah hanya menyatakan bahwa data uji tidak dipakai untuk memilih model, *hyperparameter*, *time frame*, dan horizon; jangan menulis bahwa data uji belum pernah dibuka.
- Bila penguji bertanya soal XGBoost yang terlemah di paper: di paper semua model memakai setelan bawaan, sedangkan skripsi menguji XGBoost yang dioptimasi dengan TPE.

## 3. Data

- Sumber: API publik Indodax (`tradingview/history_v2`, `tf=1`), dikumpulkan sendiri lewat *cron* tiap 1 menit (UTC). *Candle* 5 menit dibentuk dari *candle* 1 menit. Ticker disimpan, tetapi tidak dipakai.
- **Data final** [disetujui dosen]: 100.000 baris pertama dari `btcidr_candle_1menit_20261218_0327.csv` [Ferdi, 25 Des]. Potongannya disimpan sebagai `btcidr_candle_1menit_100k.csv` (SHA-256 `ebde6498…ee37`). Berkas ini jangan diganti.

| Hal | Nilai |
|---|---|
| Periode | 9 Okt 2026 06.28 – 17 Des 2026 17.07 UTC (±69 hari) |
| *Candle* 1 menit | 100.000; 0 menit hilang; 0 duplikat |
| Volume nol | 5.121 (5,1%) |
| *Candle* 5 menit | 20.001, 2 parsial (pertama dan terakhir) |
| Data uji (20%) | mulai ±3 Des 2026, ±14 hari |
| Harga rata-rata | ±Rp1,23 miliar |
| Median perubahan 5 / 15 / 60 menit | 0,055% / 0,105% / 0,230% |
| Median perubahan 60 menit, latih vs uji | 0,200% vs 0,447% |

- Harga turun tajam pada awal Desember 2026 dan jatuh di data uji. Ini pergerakan pasar, bukan data rusak; ditulis sebagai keterbatasan.

## 4. Yang sudah TIDAK dipakai

Bagian ini penting supaya tidak tercampur dengan versi lama.

| Versi lama | Status |
|---|---|
| Transfer learning LSTM pada token HYPE (Hyperliquid) | Ditolak dosen, ditinggalkan |
| LightGBM vs HAR-RV untuk realized variance Bitcoin | Diganti, sudah tidak dipakai |
| Realized variance / volatilitas sebagai target | Dibuang. Dosen menilai istilah ini membingungkan |
| HAR-RV sebagai pembanding | Dibuang, tidak cocok untuk prediksi harga |
| Data Binance dan Hyperliquid | Tidak dipakai. Sekarang hanya Indodax |
| Horizon tetap 5 menit saja | Diganti. Horizon dicari lewat eksperimen (sembilan kombinasi) |
| Horizon 1 jam saja | Dibuang. Diuji sebagai salah satu variasi horizon |
| Tiga rasio *split* 80:20, 70:30, 60:40 | **Usang** sejak review dosen 11 Nov 2026. Diganti data uji tetap + Tahap 3 = panjang data latih |
| Dataset ticker 5 menit sebagai sumber eksperimen | **Usang.** Dataset 5 menit sekarang dari agregasi candle 1 menit; ticker hanya untuk deskripsi spread |
| Eksperimen memakai data satu minggu | **Usang.** Eksperimen final memakai 100.000 *candle* 1 menit |
| Periode final 10 Okt 2026 – 10 Feb 2027 | **Usang** sejak 25 Des 2026. Diganti 100.000 *candle* pertama (9 Okt – 17 Des 2026) |
| Harga *typical* di eksperimen final | **Usang** sejak 6 Des 2026. Diganti harga *close*; *typical* hanya di penelitian pendahuluan |
| Enam metode optimasi lain sebagai pembanding final | **Dipangkas** 25 Des 2026. Hanya ada di penelitian pendahuluan |
| LightGBM, CatBoost, dan AdaBoost sebagai pembanding final | **Dipangkas** 25 Des 2026. Hanya ada di penelitian pendahuluan |
| Data latih 70% dan 60% sebagai pembanding final | **Dipangkas** 25 Des 2026. Hanya ada di penelitian pendahuluan |
| Uji Diebold-Mariano, HLN, Holm, dan akurasi arah | **Dihapus.** Uji signifikansi tidak dipakai (dosen 1 Des, ditegaskan Ferdi 25 Des 2026) |

Dokumen project lama berikut masih membahas versi realized variance. Gunakan hanya sebagai arsip, bukan acuan:
- `hasil_riset_bitcoin_v2.9.md`
- `hasil_eksperimen_bitcoin_v2_5.md`
- `verifikasi_definisi_RV.md`
- `perhitungan_manual.md`
- `kartu_paper.md` (cek ulang, sebagian paper mungkin masih relevan)

Folder kode lama `skripsi_rv` (di laptop Ferdi) berisi pipeline realized variance. Kode arah baru ada di repo `ferdiendahas/prediksi_btc` (lihat `hasil_eksperimen_v3.9.md` Lampiran B).

## 5. Tugas yang masih terbuka

1. **Konfirmasi dosen:** pemangkasan pembanding ke dospem 1, karena beliau pernah meminta eksperimen yang bervariasi; perubahan RM3; (10a) hasil percobaan awal; (10e) *tuning* ulang; ada atau tidaknya aplikasi.
2. **Terapkan patch** `revisi_fokus_prediksi_v1.patch` di atas naskah `3c07229`.
3. **Kode `prediksi_btc`** ditunda [Ferdi, 25 Des]. Saat dilanjutkan: pakai `btcidr_candle_1menit_100k.csv`, isi `START_UTC = None` dan `END_UTC = None`, dan ubah `ringkas.py --tahap 1` yang masih mensyaratkan 4 model.
4. Saran lanjutan, bukan pekerjaan skripsi: perbandingan dengan model lain, 50/100 *trial*, *ablation* fitur, analisis kondisi pasar, akurasi arah, *mid-price*, biaya transaksi.

## 6. Kewajiban log harian

Mulai 24 Oktober 2026, dosen meminta log penelitian harian.
- Satu entri per hari, Senin sampai Sabtu.
- Minimal dua kalimat tentang kegiatan yang mendukung penelitian.
- Kolom: No, Hari, Tanggal, Waktu, Pembahasan.
- Isi harus sesuai kegiatan yang benar-benar dikerjakan.

## 7. Aturan penulisan dan referensi

**Narasi skripsi**
- Tulisan harus bisa dipahami orang awam sampai ahli [dospem 2]. Istilah teknis dijelaskan singkat saat pertama muncul, dan label gambar memakai kata, bukan hanya simbol.
- Latar belakang maksimal 3 halaman.
- Bab I tanpa notasi matematika. Istilah yang dipakai *naive forecast*.
- Nama penulis sebelum sitasi hanya di subbab Penelitian Terdahulu.
- Kalimat sederhana dan pendek, kosakata sehari-hari, gaya mahasiswa S1.
- Tidak boleh melebih-lebihkan klaim. Klaim harus sesuai paper yang benar-benar dibaca.
- Tidak memakai titik dua di tengah kalimat.
- Lebih memilih "merupakan" daripada "adalah" dalam definisi.
- Sitasi cukup nomor, misalnya [1], tanpa menyebut nama penulis kalau tidak perlu.
- Hindari mengulang sitasi yang sama kecuali benar-benar perlu.
- Sitasi kelompok seperti [11]–[13] boleh kalau setiap sumber memang cocok.
- Paragraf yang sudah sederhana dan mudah dipahami tidak perlu diubah.

**Referensi**
- Paper untuk research gap (Tabel 2.4) harus dari lima tahun terakhir, yaitu terbit 2022–2026. Paper pendukung metode atau teori boleh tahun berapa pun.
- Metadata setiap referensi dicocokkan dengan Crossref atau doi.org. Indeks jurnal dicek di SCImago dan Sinta.
- Referensi hasil bantuan AI wajib diverifikasi sendiri. Referensi palsu tidak boleh masuk.
- Paper karya dosen pembimbing tidak dianggap sebagai rekomendasi dosen kecuali beliau sendiri yang meminta.

**Notasi pasar**
- Pasar spot ditulis dengan garis miring, misalnya BTC/IDR. Penulisan tanpa garis miring dianggap pasar perpetual.

**Prinsip teknis**
- Waspadai kebocoran data (data leakage), termasuk saat fitting scaler. Data uji tidak boleh ikut dipakai saat pelatihan.
- Data deret waktu dibagi berurutan sesuai waktu, tidak diacak.
