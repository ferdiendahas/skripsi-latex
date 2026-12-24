# Konteks Skripsi Ferdi — v3.8

Diperbarui: 2 Desember 2026 (v3.7: 1 Desember 2026; v3.6: 28 November 2026; v3.5: 27 November 2026; v3.4: 26 November 2026; v3.3: 23 November 2026; v3.2: 17 November 2026; v3.1: 16 November 2026; v3.0: 24 Oktober 2026)
Dokumen ini menggantikan seluruh konteks sebelumnya. Kalau ada dokumen lama yang bertentangan dengan isi di sini, ikuti dokumen ini.

> **Perubahan v3.8 (2 Desember 2026):** Bab II–III dirombak sebagian (butir ARAH BARU 11); tugas 11–12 Bagian 5 diperbarui; brief cari paper → v3. **Menggantikan:** `konteks_skripsi_v3.7.md` (arsip).
>
> **Perubahan v3.7 (1 Desember 2026):** arah baru dari dosen (penelitian pendahuluan, lalu fokus satu model + satu metode; lainnya pembanding); penelitian pendahuluan selesai (XGBoost + TPE); 7 metode / 4 *framework*; QMC dan Tahap 4 dikeluarkan; uji DM/HLN/Holm dihapus; judul di `metadata.tex` diganti Ferdi; kerangka daftar isi baru (Bagian 5); Bagian 2 dan 5 disesuaikan. **Menggantikan:** `konteks_skripsi_v3.6.md` (arsip).
>
> **Perubahan v3.6 (28 November 2026):** pembimbing 2 ditambahkan; catatan folder kode diperbarui (`prediksi_btc`); rujukan tabel *research gap* diganti ke Tabel 2.3. **Menggantikan:** `konteks_skripsi_v3.5.md` (arsip).
>
> **Perubahan v3.5 (27 November 2026):** Tugas 5 disesuaikan: CatBoost diputuskan memakai mode Plain, `has_time` ditutup, perbaikan review v5 dan panduan format masuk Bab I–III. **Menggantikan:** `konteks_skripsi_v3.4.md` (arsip).
>
> **Perubahan v3.4 (26 November 2026):** Bagian 3 dan 5 disesuaikan: periode data sudah pasti, sumber *scalper* sudah ada, istilah data primer sudah diputuskan. **Menggantikan:** `konteks_skripsi_v3.3.md` (arsip).
>
> **Perubahan v3.3 (23 November 2026):** istilah diganti ke istilah umum (keputusan Ferdi): **horizon prediksi** = berapa menit ke depan; ***time frame*** = lama satu *candle*; **data latih**, **data uji**, **metode optimasi**, **MAE validasi**. Judul sementara diganti. **Menggantikan:** `konteks_skripsi_v3.2.md` (arsip).
>
> **Perubahan v3.2 (17 November 2026):** status Tugas Terbuka (Bagian 5) disesuaikan dengan kondisi 17 Nov; kode final di `prediksi_btc` `main` = `8524462`.
>
> **Perubahan v3.1 (16 November 2026):** Bagian 2 dan 3 disesuaikan dengan desain v4 hasil review dosen 11 November 2026. Tiga rasio *split* 80:20/70:30/60:40, data *ticker* 5 menit sebagai sumber eksperimen, dan "data satu minggu" sudah **tidak dipakai**; ketiganya dipindah ke Bagian 4. Ringkasan desain v4 mengikuti `CLAUDE.md` bagian Fakta kunci. **Menggantikan:** `konteks_skripsi_v3.0.md` (arsip).

---

## 1. Identitas

- Nama: Ferdi Endahas Ahmad
- Program studi: Informatika, UPN "Veteran" Jawa Timur
- Dosen pembimbing 1: Dr. Rizky Parlika, S.Kom., M.Kom.
- Dosen pembimbing 2: Angga Lisdiyanto, S.Kom., M.Kom.
- Tahap: praskripsi (proposal Bab 1–3)
- Penulisan: LaTeX di VS Code, repo GitHub `ferdiendahas/skripsi-latex`. Ditulis dalam bahasa Indonesia dulu, diterjemahkan ke bahasa Inggris setelah semua bab selesai.

## 2. Arah penelitian saat ini

> **ARAH BARU (1 Desember 2026). Bila bertentangan dengan isi lama di bagian ini, ikuti blok ini.** Sumber tiap butir ditandai: [dosen] arahan dosen, [Ferdi] keputusan Ferdi, [usulan] usulan Claude yang belum diputuskan.
> 1. **Alur** [dosen]: penelitian pendahuluan dulu untuk memilih model, *hyperparameter*, metode optimasi, dan pembagian data terbaik, supaya topik pasti bisa diselesaikan. Skripsi lalu berfokus pada **satu model + satu metode**; model, metode, pembagian data lain, Naive, dan *default* ditulis sebagai **pembanding**, tanpa pembahasan rinci keempat model dan seluruh *hyperparameter*. Contoh pola judul dari dosen: "… dengan Model LightGBM dan Optimasi Optuna".
> 2. **Penelitian pendahuluan sudah dijalankan** (1 Des 2026, Mac M5), data CSV di repo `prediksi_btc` (10 Okt – 9 Nov 2026, 0 menit hilang). Hasil (rinci di `hasil_eksperimen_v3.9.md` Bagian 3a): **XGBoost + TPE**, *candle* 5 menit, horizon 5 menit, data latih 80%. Tahap 1 (36 run), Tahap 2 (9 metode × 4 model), Tahap 3 (12 run).
> 3. **Metode optimasi: 7 metode dari 4 *framework*** [Ferdi]: Grid, Random, TPE, CMA-ES, GA (NSGA-II) di Optuna; *Gaussian Process* di scikit-optimize; PSO di Nevergrad. Ditambah *default* (pembanding tanpa optimasi) dan TPE Hyperopt (pengecekan TPE di luar Optuna, bukan metode baru). Semua memakai ruang pencarian, objektif (MAE harga 5 fold), 30 *trial*, dan *seed* yang sama. **QMC dikeluarkan.** SMAC3 tidak dipakai.
> 4. **Tahap 4 (teknik tambahan) dihapus** [Ferdi]. **Tahap 3 = pembagian data 80/70/60%** [dosen: pembagian data juga dipilih; skema data uji tetap = usulan]: data latih 80/70/60% dari seluruh data, data uji tetap 20% terakhir supaya adil. Tahap 3 dan model terbaik dipilih dari **data uji pendahuluan** (20% terakhir data pendahuluan), karena fold validasi berbeda antarpanjang data latih.
> 5. **Uji Diebold-Mariano, HLN, dan Holm dihapus** [dosen]. Evaluasi cukup MAE, RMSE, MAPE dibandingkan Naive. Kode tetap menghitung p-value, tetapi tidak dilaporkan. Klaim "signifikan" tidak boleh ditulis.
> 6. **Naive** [dosen minta diperjelas] = prediksi harga sama dengan harga *typical* terakhir, $\hat P_{t+h} = P_t$ (*naive/no-change/random walk forecast*); bukan *seasonal naive*, *drift*, atau *mean forecast*.
> 7. **Alasan pemilihan model dan metode = literatur + hasil percobaan** [Ferdi; boleh/tidaknya hasil pendahuluan ditulis di proposal menunggu dosen]. Paper tambahan dicari Ferdi (`brief_cari_paper_v3.md`, paper internasional).
> 8. **Usulan judul** [usulan]: "Prediksi Harga Bitcoin Jangka Pendek dengan Model XGBoost dan Optimasi *Tree-structured Parzen Estimator*". Optuna disebut sebagai *framework* di Bab III, bukan di judul.
> 9. **Pembanding eksperimen final** [usulan]: Naive; XGBoost *default*; XGBoost dengan 6 metode lain; 3 model lain dengan TPE; XGBoost dengan data latih 70% dan 60%.
> 10. **Menunggu dosen:** (a) hasil pendahuluan boleh ditulis di proposal; (b) 80/70/60 dengan data uji sama; (c) pembanding semua atau minimal (Naive + XGBoost *default*); (d) judul memakai nama metode (TPE); (e) di eksperimen final *hyperparameter* di-*tuning* ulang dengan TPE (usulan) atau memakai nilai dari pendahuluan. **Sampai (a) dikonfirmasi, hasil eksperimen tidak ditulis di Bab I–III.**
> 11. **Bab I–III dirombak sebagian (2 Des 2026)** untuk butir yang sudah diputuskan: QMC, teknik tambahan, dan uji DM/HLN/Holm dihapus; subbab *framework*, GP, dan PSO ditambah; Tahap 3 = 80/70/60%; skenario 3 tahap (36/36/12 *run*). Patch `revisi_bab123_arah_baru_v1`. Judul, rumusan masalah, latar belakang Bab I, subbab penelitian pendahuluan, dan pembanding final **belum** diubah (menunggu dosen + paper); kerangka daftar isi baru ada di `konteks_skripsi_v3.8.md` Bagian 5. Judul judul `metadata.tex` = "Prediksi Harga Bitcoin Jangka Pendek dengan Model Boosting dan Optimasi Hyperparameter" (diganti Ferdi 1 Des 2026).
>



Topik sudah ditetapkan setelah bimbingan 23 Oktober 2026.

- **Tujuan:** mencari model terbaik untuk memprediksi harga Bitcoin (nilai numerik, regresi) dalam waktu dekat.
- **Objek:** harga Bitcoin dalam rupiah (BTC/IDR). Data diambil dari API publik Indodax sebagai sumber data; penelitian tidak membuat prediksi untuk platform tertentu (keputusan Ferdi, 22 Nov 2026).
- **Model:** XGBoost (hasil penelitian pendahuluan); pembanding LightGBM, CatBoost, AdaBoost, dan Naive. Keempat model dibandingkan di penelitian pendahuluan.
- **Horizon prediksi:** 5 menit dengan *candle* 5 menit (hasil pendahuluan). Di penelitian pendahuluan dibandingkan 1, 5, 15, 30, dan 60 menit; 1 menit hanya untuk *candle* 1 menit. Horizon prediksi = jarak waktu prediksi (berapa menit ke depan). *Time frame* = lama satu *candle* (1 dan 5 menit), sesuai istilah umum trader.
- **Pembagian data:** data latih ±80% data awal + data uji 20% data akhir, berurutan waktu, dengan *purging* berbasis waktu. Tahap 3 membandingkan **pembagian data 80/70/60%** (data latih dari seluruh data), dengan data uji tetap 20% terakhir; terpilih 80%.
- **Optimasi:** 7 metode optimasi — Grid (27 kombinasi), Random, TPE, CMA-ES, GA (NSGA-II) di Optuna; GP di scikit-optimize; PSO di Nevergrad (masing-masing 30 *trial*), ditambah *default* dan TPE Hyperopt sebagai pembanding/pengecekan (QMC dikeluarkan 1 Des 2026). TPE terpilih. Teknik tambahan (Tahap 4) dihapus 1 Des 2026.
- **Validasi dan evaluasi:** *walk-forward* 5 *fold* di data latih dengan *purging* berbasis waktu; objektif *tuning* = MAE harga (rupiah). Metrik MAE, RMSE, MAPE dibandingkan Naive (akurasi arah ⚠). Uji Diebold-Mariano, HLN, dan Holm **dihapus** (arahan dosen 1 Des 2026).
- **Aturan pemilihan:** Tahap 1 dan 2 memilih dari median MAE validasi vs Naive keempat model (rata-rata dua nilai tengah), hanya memakai MAE validasi di data latih. Tahap 3 dan model terbaik dipilih dari MAE vs Naive di data uji pendahuluan (20% terakhir data pendahuluan). Data uji baru dibuka setelah pilihan dikunci.
- **Prinsip dari dosen:** eksperimen harus banyak dan bervariasi.
- **Sudut pandang pengguna:** trader jangka pendek, khususnya scalper.

Judul sementara: "Prediksi Harga Bitcoin Jangka Pendek dengan Model Boosting dan Optimasi Hyperparameter" (`metadata.tex`, diganti Ferdi 1 Des 2026; sebelumnya "… Harga BTC/IDR …", 23 Nov). Setelah penelitian pendahuluan, "Model Boosting" dan "Optimasi Hyperparameter" diganti nama model dan metode terpilih. Judul final belum ditetapkan bersama dosen.

## 3. Data

- Sumber: API publik Indodax.
- Jenis data eksperimen: **candle 1 menit** (dari `tradingview/history_v2`, `tf=1`) dan **candle 5 menit** hasil agregasi candle 1 menit. Indodax tidak menyediakan candle 5 menit.
- Snapshot ticker tetap disimpan, tetapi **tidak dipakai sebagai fitur**. Data ticker hanya dipakai untuk menghitung selisih harga jual-beli pada deskripsi data.
- Pengumpulan: berjalan otomatis lewat cron job tiap 1 menit di VPS (UTC) dan dilanjutkan sampai Februari 2027.
- Menit tanpa transaksi tetap menghasilkan candle dengan volume 0 (H=L=C=close menit sebelumnya), sekitar 6,6% menit. Pada data penelitian, harga bar seperti itu dianggap tetap ($P_t = P_{t-1}$).
- Data yang dipakai untuk eksperimen final: **10 Oktober 2026 – 10 Februari 2027** (bukan satu minggu), diputuskan 17 Nov 2026. `START_UTC`/`END_UTC` di `config.py` diisi sebelum Tahap 1.

## 4. Yang sudah TIDAK dipakai

Bagian ini penting supaya tidak tercampur dengan versi lama.

| Versi lama | Status |
|---|---|
| Transfer learning LSTM pada token HYPE (Hyperliquid) | Ditolak dosen, ditinggalkan |
| LightGBM vs HAR-RV untuk realized variance Bitcoin | Diganti, sudah tidak dipakai |
| Realized variance / volatilitas sebagai target | Dibuang. Dosen menilai istilah ini membingungkan |
| HAR-RV sebagai pembanding | Dibuang, tidak cocok untuk prediksi harga |
| Data Binance dan Hyperliquid | Tidak dipakai. Sekarang hanya Indodax |
| Horizon tetap 5 menit saja | Diganti. Horizon dicari lewat eksperimen |
| Horizon 1 jam saja | Dibuang. Diuji sebagai salah satu variasi horizon |
| Tiga rasio *split* 80:20, 70:30, 60:40 | **Usang** sejak review dosen 11 Nov 2026. Diganti data uji tetap + Tahap 3 = panjang data latih |
| Dataset ticker 5 menit sebagai sumber eksperimen | **Usang.** Dataset 5 menit sekarang dari agregasi candle 1 menit; ticker hanya untuk deskripsi spread |
| Eksperimen memakai data satu minggu | **Usang.** Eksperimen final memakai data Okt 2026 – Feb 2027. Data satu minggu hanya dipakai pada uji coba P1 |

Dokumen project lama berikut masih membahas versi realized variance. Gunakan hanya sebagai arsip, bukan acuan:
- `hasil_riset_bitcoin_v2.9.md`
- `hasil_eksperimen_bitcoin_v2_5.md`
- `verifikasi_definisi_RV.md`
- `perhitungan_manual.md`
- `kartu_paper.md` (cek ulang, sebagian paper mungkin masih relevan)

Folder kode lama `skripsi_rv` (di laptop Ferdi) berisi pipeline realized variance. Kode arah baru ada di repo `ferdiendahas/prediksi_btc` (lihat `hasil_eksperimen_v3.9.md` Lampiran B).

## 5. Tugas yang masih terbuka

1. Mencari paper yang mengaitkan horizon trading dengan tipe trader (scalper, swing trader). — selesai untuk kebutuhan praskripsi: teori pasar heterogen (C1, C2), tipe trader Bitcoin (C6), dan definisi *scalper* Silber 1984 (C7). Pemetaan horizon menit ke tipe trader kripto tetap ditulis sebagai asumsi.
2. ~~Mencari paper referensi untuk keempat metode boosting~~ — selesai (kartu E1–E10).
3. ~~Menentukan metode optimasi hyperparameter yang dipakai~~ — selesai: 6 metode optimasi (QMC dikeluarkan 1 Des 2026) + 4 teknik tambahan (nasib Tahap 4 menunggu dosen).
4. ~~Menentukan fitur input dan metrik evaluasi~~ — selesai, lihat Bab III 3.5 dan 3.8.
5. Menyusun ulang praskripsi Bab 1–3. — draft lengkap (commit `ddafadf`, 1 Des 2026), akan dirombak (tugas 10). Data primer sudah diputuskan 17 Nov. Perbaikan review v5 dan penyesuaian panduan format penulisan sudah masuk (27 Nov 2026); hal yang perlu keputusan pembimbing dicatat di `hasil_riset_v4.1.md` Bagian IX no. 9. Masih menunggu dosen: aturan model terbaik RM3, multi-*seed*, dan hal arah baru (`hasil_riset_v4.1.md` Bagian IX no. 10). CatBoost diputuskan memakai mode Plain (27 Nov 2026), sehingga `has_time` tidak diperlukan.
6. Menetapkan judul final bersama dosen.
7. ~~Menetapkan tanggal pasti periode data~~ — selesai 17 Nov 2026 (10 Okt 2026 – 10 Feb 2027). Ada/tidaknya aplikasi web masih menunggu dosen.
8. ~~Memutuskan skor Tahap 1–2: rata-rata atau median 4 model~~ — selesai 16 Nov 2026: **median** (Bab III Skenario Pengujian; `ringkas.py` di `main` commit `8524462`).
9. ~~**Penelitian pendahuluan (arahan dosen 1 Des 2026).**~~ — selesai 1 Des 2026: XGBoost + TPE, candle 5 menit, h = 5 menit, data latih 80% (`hasil_eksperimen_v3.9.md` Bagian 3a).
10. **Konsultasi dosen** dengan ringkasan hasil pendahuluan, usulan judul, kerangka daftar isi, dan 5 pertanyaan (ARAH BARU butir 10).
11. **Cari paper** internasional untuk P1, P2, P6, P7, dan dokumentasi D1 (`brief_cari_paper_v3.md`), lalu buat kartu. Kartu F11–F20 sudah ada di `kartu_paper_v3.7.md`.
12. **Rombak Bab I–III.** 🔄 2 Des 2026: butir yang sudah diputuskan selesai (ARAH BARU butir 11). Sisanya setelah dosen menjawab dan paper masuk, mengikuti kerangka daftar isi di bawah. Urutan kerja: Bab III → Bab II → Bab I.
13. **Sesuaikan kode** untuk eksperimen final (fokus XGBoost + TPE dengan pembanding), lalu jalankan setelah 10 Feb 2027.

### Kerangka daftar isi baru (usulan 1 Des 2026; pola dari contoh daftar isi skripsi lain yang dikirim Ferdi, hanya referensi)

- **Bab I:** 1.1 Latar Belakang · 1.2 Rumusan Masalah · 1.3 Tujuan · 1.4 Manfaat · 1.5 Batasan Masalah.
- **Bab II:**
  - 2.1 Penelitian Terdahulu
  - 2.2 Bitcoin
  - 2.3 Horizon Prediksi dan Metode Naive (Horizon/Tipe *Trader* diringkas)
  - 2.4 *Forecasting* dan *Time Series* (Candle, *Return* Logaritmik, Fitur)
  - 2.5 Model *Boosting* (ringkas)
  - **2.6 XGBoost** (Fungsi Objektif dan Regularisasi; Bobot Daun dan Skor Pemecahan; *Hyperparameter* XGBoost)
  - 2.7 Model Pembanding (LightGBM, CatBoost, AdaBoost; ringkas)
  - 2.8 Optimasi *Hyperparameter* (**TPE** rinci; metode pembanding Grid, Random, GP, CMA-ES, GA, PSO; *framework* Optuna, Hyperopt, scikit-optimize, Nevergrad)
  - 2.9 Validasi Deret Waktu dan Kebocoran Data
  - 2.10 Pengukuran Nilai Error (MAE, RMSE, MAPE; Akurasi Arah ⚠)
  - 2.11 *Research Gap*

  Dihapus: QMC, Teknik Optimasi Tambahan, Uji Diebold-Mariano.
- **Bab III:**
  - 3.1 Deskripsi Studi Kasus dan Urgensinya (baru)
  - 3.2 Tahapan Penelitian
  - 3.3 Studi Literatur
  - 3.4 Pengumpulan Data
  - 3.5 Praproses Data
  - 3.6 Pembentukan Fitur dan Target
  - 3.7 Pembagian Data (80:20 + *purging*; 80/70/60)
  - **3.8 Penelitian Pendahuluan** (skenario, aturan pemilihan, hasil ⚠)
  - **3.9 Pembuatan Model XGBoost** (ruang pencarian, optimasi TPE, *walk-forward*)
  - 3.10 Skenario Pengujian dan Pembanding
  - 3.11 Evaluasi Model (tanpa DM/Holm)
  - 3.12 Lingkungan Penelitian

  Contoh perhitungan manual hanya untuk XGBoost. Tabel ruang pencarian model lain dipindah ke lampiran.
- **Tidak diambil dari contoh:** TensorFlow, Optimizer (Adam), Sekuens Data (khusus *deep learning*), Flask (tidak ada aplikasi web), subbab Blockchain (cukup paragraf di 2.2 bila diminta).

## 6. Kewajiban log harian

Mulai 24 Oktober 2026, dosen meminta log penelitian harian.
- Satu entri per hari, Senin sampai Sabtu.
- Minimal dua kalimat tentang kegiatan yang mendukung penelitian.
- Kolom: No, Hari, Tanggal, Waktu, Pembahasan.
- Isi harus sesuai kegiatan yang benar-benar dikerjakan.

## 7. Aturan penulisan dan referensi

**Narasi skripsi**
- Kalimat sederhana dan pendek, kosakata sehari-hari, gaya mahasiswa S1.
- Tidak boleh melebih-lebihkan klaim. Klaim harus sesuai paper yang benar-benar dibaca.
- Tidak memakai titik dua di tengah kalimat.
- Lebih memilih "merupakan" daripada "adalah" dalam definisi.
- Sitasi cukup nomor, misalnya [1], tanpa menyebut nama penulis kalau tidak perlu.
- Hindari mengulang sitasi yang sama kecuali benar-benar perlu.
- Sitasi kelompok seperti [11]–[13] boleh kalau setiap sumber memang cocok.
- Paragraf yang sudah sederhana dan mudah dipahami tidak perlu diubah.

**Referensi**
- Paper untuk research gap (Tabel 2.3) harus dari lima tahun terakhir, yaitu terbit 2022–2026. Paper pendukung metode atau teori boleh tahun berapa pun.
- Metadata setiap referensi dicocokkan dengan Crossref atau doi.org. Indeks jurnal dicek di SCImago dan Sinta.
- Referensi hasil bantuan AI wajib diverifikasi sendiri. Referensi palsu tidak boleh masuk.
- Paper karya dosen pembimbing tidak dianggap sebagai rekomendasi dosen kecuali beliau sendiri yang meminta.

**Notasi pasar**
- Pasar spot ditulis dengan garis miring, misalnya BTC/IDR. Penulisan tanpa garis miring dianggap pasar perpetual.

**Prinsip teknis**
- Waspadai kebocoran data (data leakage), termasuk saat fitting scaler. Data uji tidak boleh ikut dipakai saat pelatihan.
- Data deret waktu dibagi berurutan sesuai waktu, tidak diacak.
