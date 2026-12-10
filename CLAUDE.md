# Praskripsi Ferdi — Prediksi Harga BTC/IDR dengan Model Boosting (v3.0)

Repo LaTeX praskripsi (proposal) Informatika UPN "Veteran" Jawa Timur, kelas `upnjatim-skripsi.cls`. Penulis: Ferdi Endahas Ahmad. Komunikasi dengan Ferdi: bahasa Indonesia santai (gw/lu), langsung, ringkas.

> **Topik lama (v2.x: LightGBM vs HAR-RV, realized variance, Binance BTC/USDT) sudah tidak dipakai.** Isinya hanya ada di `context/arsip/` dan `chapters/arsip-v2.9/`. Jangan dijadikan acuan.

## Status
- **Praskripsi.** Bab I–III saja.
- Eksperimen 14–20 Okt 2026 (satu minggu) hanya **uji coba awal**. Eksperimen final dijalankan Februari 2027 dengan data Oktober 2026 – Februari 2027.
- **ARAH BARU (1 Des 2026):** penelitian pendahuluan **sudah dijalankan** (data 10 Okt – 9 Nov 2026): **XGBoost + TPE**, *candle* 5 menit, horizon 5 menit, data latih 80%. Skripsi berfokus pada satu model + satu metode; model/metode/pembagian data lain, Naive, dan *default* menjadi pembanding. Metode optimasi 7 dari 4 *framework* (Grid, Random, TPE, CMA-ES, GA di Optuna; GP di scikit-optimize; PSO di Nevergrad). QMC dan Tahap 4 dikeluarkan. **Uji DM, HLN, dan Holm dihapus (arahan dosen).** Bab I–III sudah dirombak sebagian pada 2 Des 2026 (QMC, teknik tambahan, uji DM/HLN/Holm dihapus; *framework*, GP, PSO, Tahap 3 80/70/60% ditambah); judul, rumusan masalah, latar belakang Bab I, dan subbab penelitian pendahuluan menunggu dosen + paper, mengikuti kerangka daftar isi di `konteks_skripsi_v*` Bagian 5. Rincian: `hasil_riset_v4*` blok ARAH BARU, hasil: `hasil_eksperimen_v*` Bagian 3a. **Jangan merombak naskah sebelum ada brief.**
- **Pemangkasan isi (10 Des 2026, patch pangkas v1):** Bab II 25 hlm, Bab III 25 hlm, PDF 66 hlm (sebelumnya 26/28/71). Yang dibuang dan **disimpan untuk Bab IV**: (a) Gambar 3.3 statistik data beserta narasinya — berkasnya tetap ada (`assets/tikz-v3/g3-statistik-data.tex`, `assets/data/*.dat`, `scripts/grafik_data.py`); (b) angka analisis harga di 3.5.2 (autokorelasi *typical*/penutupan, median selisih jual-beli, proporsi *candle* satu harga); (c) Tabel ruang pencarian *hyperparameter* model pembanding dan Tabel nilai parameter Grid Search empat model; (d) detail program *collector* dan catatan implementasi NSGA-II/GP. Di contoh perhitungan: contoh agregasi *candle* 5 menit, contoh hitung *return*, dan contoh pembagian data + *purging* dihapus. Bab II 2.7.3 *Framework* Optimasi dipindah menjadi satu paragraf di Bab III 3.10. Lima kalimat keterbatasan disatukan di akhir 3.11. Semuanya ada di riwayat git `0f4efbd`. **Menunggu dosen:** rincian 3.8 ditulis rinci atau ringkas, dan boleh/tidaknya lampiran di praskripsi (bila boleh, ruang pencarian pembanding dipindah ke lampiran). `bischl2023` jadi tidak tersitasi setelah 2.7.3 dihapus.
- **Perbaikan audit struktur (10 Des 2026, patch audit v1):** (a) Bab III **3.3 Studi Literatur digabung ke 3.2** Tahapan Penelitian sebagai satu paragraf, label `sec:literatur` dihapus — Bab III sekarang 12 subbab dan nomor subbab sesudahnya bergeser satu (Pengumpulan Data 3.3, Praproses 3.4, Penelitian Pendahuluan 3.7, Evaluasi 3.10, Contoh Perhitungan 3.11, Lingkungan 3.12); (b) **Tabel data penelitian berlabel rencana** (kolom "Periode (rencana)" dan "Jumlah baris (rencana)"), karena 10 Okt 2026 – 10 Feb 2027 belum lewat; angka sebenarnya diisi setelah 10 Feb 2027, dan narasinya menyebut data yang sudah terkumpul (10 Okt – 9 Nov 2026, 44.640 *candle*); (c) 3.1 tidak lagi mengulang urgensi Bab I, angka dilabeli "eksplorasi data awal"; (d) arti "paling baik" pada rumusan masalah kedua dipertegas di 3.9 (terbaik di antara sembilan kombinasi pada data validasi, bukan terbaik umum), dan "paling unggul" di Bab II 2.11 + Gambar Kerangka Pemikiran diganti "MAE validasi terbaik"; (e) 3.7 Penelitian Pendahuluan diringkas jadi ±1 halaman, isi keputusan tetap. **Tabel simbol ISO (Bab II 2.10) memakai `[H]`** (`float`) + `\FloatBarrier` (`placeins`) + `\clearpage` sebelum 2.10 — pengecualian tunggal atas larangan `[H]`, supaya tabelnya tidak terdorong melewati judul 2.11; akibatnya ada ruang kosong ±13,5 cm di halaman sebelum 2.10 (trade-off yang disetujui brief). **Tidak diubah (keputusan brief):** 2.10 tetap di Bab II, Gambar Bitcoin dan cuplikan data 2.2.1, contoh perhitungan di Bab III, Tabel *checklist*, istilah "data primer", judul 3.1, rumusan masalah, dan Bab I.
- **Hasil eksperimen tidak boleh muncul di Bab I–III**, termasuk angka MAE, persentase vs Naive, model/metode/horizon terbaik. Yang boleh: desain, deskripsi data, alasan pemilihan metode, literatur, dan angka dari paper orang lain yang tercatat di kartu. Apakah hasil penelitian pendahuluan boleh disebut di proposal masih menunggu dosen; sampai itu, aturan ini tetap berlaku.

## Sumber konteks (`context/`) — selalu pakai nomor versi tertinggi
- `kartu_paper_v*.md` — **satu-satunya sumber klaim isi paper.** Ikuti baris "Boleh dikutip untuk" dan "Jangan". Tidak semua kartu wajib dipakai.
- `hasil_riset_v*.md` — posisi riset, penelitian terdahulu, research gap, desain ringkas.
- `konteks_collector_data_v*.md` — sistem pengumpulan data (API, cron, SQLite, candle/ticker).
- `hasil_eksperimen_v*.md` — desain terkunci, hasil uji coba awal (bukan hasil skripsi), dan source code `prediksi_btc`.
- `konteks_skripsi_v*.md` — arah penelitian dan aturan penulisan.
- `briefs/` — instruksi kerja per tugas.
- `arsip/` — dokumen v2.x. **Jangan dipakai.**

**Urutan otoritas:** brief terbaru > `kartu_paper_v*` (isi paper) > `hasil_riset_v*` > `konteks_collector_data_v*` dan source code di `hasil_eksperimen_v*` > `konteks_skripsi_v*` > arsip.

## Aturan menulis
- **Jangan mengarang** angka, metadata referensi, klaim isi paper, atau parameter. Bila tidak bisa dipastikan, tulis komentar `% CEK: <alasan>` dan biarkan.
- Pertahankan semua `% CEK:` yang sudah ada kecuali brief menyuruh menghapus.
- Bahasa sederhana khas mahasiswa S1. Satu kalimat berisi satu gagasan. Tidak melebih-lebihkan klaim ("menunjukkan" atau "menemukan", bukan "membuktikan").
- Definisi memakai "merupakan". Tidak memakai titik dua di tengah kalimat.
- Sitasi IEEE via biblatex (`\cite{key}`), **tanpa nama penulis** di narasi, kecuali di subbab Penelitian Terdahulu (Bab II 2.1): nama penulis ditulis sebelum sitasi, misalnya "Penelitian Rodrigues dan Machado [x]" (keputusan Ferdi 5 Des 2026). Hindari mengulang sitasi yang sama.
- Istilah asing `\textit{}` pada kemunculan pertama per bab, termasuk *trader*, *scalper*, *time frame*, *candle*, *hyperparameter*. Nama model dan metode (XGBoost, LightGBM, Grid Search, TPE) ditulis tegak.
- Singkatan ditulis kepanjangannya saat pertama kali muncul di setiap bab.
- **Keputusan review Bab I–II v1 (Ferdi, 6–7 Des 2026):** harga acuan = harga **penutupan** (*close*), bukan *typical* (efek *bid-ask bounce* ditulis sebagai keterbatasan di Bab III); *loss* XGBoost **tetap L2** (`reg:squarederror`), karena XGBoost + L1 pernah berprediksi konstan (`prediksi_btc` LAPORAN_TAHAP4 8.2); MAE dipakai sebagai objektif *tuning* dan ukuran evaluasi utama. Data latih 70% dan 60% dipertahankan sebagai butir batasan tersendiri; pengguna tetap *scalper*, horizon 30–60 menit ditujukan bagi *trader* jangka pendek lain. Hyperopt bukan *framework* yang dipakai; hanya pemeriksaan TPE di penelitian pendahuluan (Bab III). `hyndman2021fpp3` (FPP3) menggantikan `hyndman2014fpp` (entri dihapus). Bab I v5.6, Bab II v4.3, dan Bab III v4.0 sudah mengikuti. Penelitian pendahuluan 1 Des 2026 memakai *typical* dan **tidak dijalankan ulang** (keputusan Ferdi 7 Des 2026); perbedaan harga ditulis sebagai keterbatasan di Bab III 3.8.
- ***naive forecast*** (miring) = pembanding di penelitian ini, yaitu $\hat{P}_{t+h}=P_t$ (keputusan Ferdi 3 Des 2026; sebelumnya "Naive"). "model naive" = model naive di penelitian orang lain.
- Notasi pasar: **BTC/IDR** = harga Bitcoin dalam rupiah. Sumber datanya API publik Indodax. Pasar spot selalu ditulis dengan garis miring.
- **Objek penelitian = harga BTC/IDR, bukan "pasar Indodax".** Indodax hanya disebut sebagai sumber data (API, *collector*, kelipatan harga Rp1.000, *candle* yang tersedia). Jangan menulis "pasar spot Indodax", "harga Bitcoin di Indodax", "prediksi untuk Indodax", atau istilah "oracle". Penelitian tidak membuat sistem prediksi untuk platform tertentu. Keterbatasan yang wajib tetap ada: data berasal dari satu sumber, sehingga hasil berlaku untuk data harga dari sumber tersebut.
- **Istilah baku (23 Nov 2026), jangan dicampur:**
  - **horizon prediksi** ($h$) = berapa menit ke depan harga diprediksi (1, 5, 15, 30, 60 menit). Cukup "horizon" setelah disebut lengkap. Di bagian tipe *trader*, lama pegang posisi ditulis "horizon waktu".
  - ***time frame*** = lama satu *candle* (1 menit, 5 menit), sesuai istilah trader. **Jangan** memakai *time frame* untuk jarak prediksi, dan jangan memakai "resolusi *candle*".
  - **data latih** (bukan "periode pengembangan"), **data uji** (bukan "blok uji final"), **data validasi** pada *fold* (bukan "blok validasi").
  - **metode optimasi** (*hyperparameter*), bukan "strategi *tuning*"; **MAE validasi**, bukan "skor validasi"; "kombinasi dataset dan horizon", bukan "pasangan".
  - **prediksi**/**memprediksi** untuk keluaran model (bukan "ramalan"); "peramalan" hanya untuk nama bidang (*forecasting*).
  - ***trial*** untuk satu percobaan *tuning* (bukan "percobaan"/"anggaran percobaan"); ***default*** (pengaturan bawaan pustaka).
  - ***candle*** di narasi (bukan "bar"); "*candle* tanpa transaksi (volume nol)"; "ditetapkan" (bukan "dikunci") di narasi.
  - Kode `prediksi_btc` tetap memakai nama lama (`horizon_menit`, `t_u`, `hasil_uji_final.csv`); jangan ubah kode hanya karena istilah.
- Notasi: $P_t$ harga, $h$ horizon prediksi (menit), $r_{t,h}=\ln(P_{t+h}/P_t)$, $\hat{P}_{t+h}=P_t\exp(\hat{r}_{t,h})$. Simbol baru ditambahkan ke `frontmatter/daftar-notasi.tex`. Simbol v2.9 yang tidak dipakai lagi boleh dihapus hanya bila brief menyuruh.
- Rujuk persamaan, tabel, dan gambar dengan `\ref`/`\eqref`, jangan disalin ulang.
- **Contoh perhitungan manual** (`chapters/bab3-contoh-perhitungan.tex`) memakai **angka permisalan** yang ditulis manual (24 Nov 2026): 6 baris latih, 3 baris uji, fitur $x_1$/$x_2$, $\nu = 0{,}5$, 1 bp ≈ Rp100.000. Sejak 7 Des 2026 hanya XGBoost dan *naive forecast*; harga acuan = harga penutupan. Bila angka diubah, hitung ulang semua langkah dan cocokkan XGBoost/LightGBM/CatBoost (mode Plain) dengan pustaka aslinya. Ilustrasi *ordered boosting* di contoh hanya menjelaskan ide; eksperimen memakai CatBoost mode Plain (`boosting_type="Plain"` di kode, 27 Nov 2026). Contoh dengan data asli ada di `chapters/lampiran-contoh-data-asli.tex` (keluaran `scripts/contoh_manual.py`, belum di-`\input`).
- **Tata letak (panduan format, 27 Nov 2026):**
  - **Prinsip gambar (keputusan Ferdi 27 Nov 2026):** (1) sebelum gambar, perkenalkan konteks dan rujuk nomornya ("ditunjukkan pada Gambar~\ref{...}"); (2) letakkan `figure` sesudah paragraf yang pertama kali merujuknya; (3) sesudah gambar, jelaskan isi, ciri, atau tafsirannya. Pembuka penjelasan boleh bervariasi ("Pada Gambar ...", "Berdasarkan Gambar ...", "Gambar ... menunjukkan ..."). `flafter` dipakai agar gambar tidak muncul di atas rujukannya.
  - Tidak ada ruang kosong > 3 cm, kecuali halaman terakhir bab. Jangan pakai `[H]`; gambar memakai `[!htbp]`.
  - Setelah compile, jalankan `python scripts/cek_tata_letak.py build/praskripsi.pdf`. Hasil harus 0 pelanggaran gambar (gambar muncul sebelum dirujuk). Ruang kosong hanya boleh di akhir bab atau daftar.
  - Tabel daftar diberi kolom No, dan judul kolom ditulis tebal. Hindari kode RM1/RQ1 di naskah; tulis "rumusan masalah pertama".
  - Grafik data Bab III (`fig:statdata`) dibuat dari `scripts/grafik_data.py`, yang memakai `btcpred.data.load`. Datanya ada di `assets/data/`, dan grafik memakai pgfplots hitam-putih.
- Diagram konsep memakai TikZ di `assets/tikz-v3/`. Gambar data hanya dari keluaran pipeline `prediksi_btc`. Jangan menempel gambar dari paper; gambar ulang dan tulis "diadaptasi dari".

## `references.bib`
- Metadata diambil dari `https://api.crossref.org/works/<DOI>` atau doi.org. Jangan menimpa field yang sudah lebih lengkap (rentang halaman, nama depan, "The" di nama jurnal, tipe `@incollection`/`@inproceedings`). Entitas HTML (`&amp;`) dan karakter di luar Times New Roman (mis. U+2010) dinormalkan.
- Nomor artikel memakai `eid`, bukan `pages`.
- Entri di bawah komentar `ARSIP v2.9` hanya dipertahankan sampai Bab I–III v3.0 selesai.
- Judul yang berbeda substansi dari dokumen riset → laporkan ke Ferdi dan tandai kalimat pengutipnya dengan `% CEK:`; jangan menulis ulang kalimat sendiri.

## Build
- `make` → `build/praskripsi.pdf` (XeLaTeX + Biber via latexmk). `make check` → validasi format pedoman.
- Opsi `ketat` butuh font Times New Roman/Arial. Di mesin tanpa font itu, compile salinan dengan opsi `ketat` dihapus; jangan ubah `praskripsi.tex` asli.
- Setiap tugas selesai: jalankan `make check` dan laporkan jumlah halaman, overfull box, rujukan menggantung, missing character.
- Jangan commit/push kecuali Ferdi minta.

## Fakta kunci (ringkas)
- Judul: "Prediksi Harga Bitcoin Jangka Pendek dengan Model XGBoost dan Optimasi Tree-structured Parzen Estimator" (`metadata.tex`, diganti Ferdi 2 Des 2026 sesudah penelitian pendahuluan; sebelumnya "... dengan Model Boosting dan Optimasi Hyperparameter"); tetap dikonfirmasi ke dosen. Dosen pembimbing 1: Dr. Rizky Parlika, S.Kom., M.Kom.; pembimbing 2: Angga Lisdiyanto, S.Kom., M.Kom.
- **Bab I mengikuti Panduan Format & Penulisan Skripsi S1 Informatika UPNVJT (3 Des 2026):** urutan 1.1 Latar Belakang → 1.2 Rumusan Masalah → 1.3 Tujuan → 1.4 Manfaat → 1.5 Batasan; latar belakang ≤ 3 halaman dan Rumusan Masalah mulai paling lambat di awal halaman ke-4 Bab I; alur latar belakang 5 tahap (konteks → masalah dan urgensi → tiga penelitian terdahulu dalam 1–2 paragraf → hipotesis → penutup); rumusan masalah 3 butir kronologis (data → penerapan metode → evaluasi), tanpa "Seberapa besar selisih …" dan tanpa kode RQ; tujuan sejajar; batasan per butir dan bukan tameng.
- **Rumusan masalah** (Bab I v5.4, 5 Des 2026; keputusan Ferdi, butir pertama sengaja tidak tentang data, menyimpang dari panduan yang meminta butir pertama tentang data, perlu dikonfirmasi ke pembimbing):
  1. Bagaimana menerapkan model XGBoost dengan optimasi TPE untuk memprediksi harga BTC/IDR jangka pendek?
  2. Pada *time frame* dan horizon prediksi berapa model XGBoost dengan optimasi TPE memberi prediksi paling baik?
  3. Bagaimana kinerja model XGBoost dengan optimasi TPE dibandingkan dengan *naive forecast* dan model pembanding lain berdasarkan nilai MAE, RMSE, dan MAPE?
- Penelitian pendahuluan tidak disebut di Bab I (keputusan Ferdi 5 Des 2026); dibahas di Bab III.
  Bab I tidak menyebut hasil penelitian pendahuluan (menunggu dosen, butir 10a). Bab III v4.0 (7 Des 2026): 3.1 studi kasus, 3.8 penelitian pendahuluan (tiga tahap, empat model; hasil tidak ditulis, butir 10a), 3.9 pembuatan model XGBoost, 3.10 skenario (9 kombinasi XGBoost + TPE, lalu 12 *run* pembanding pada kombinasi terpilih), evaluasi tanpa akurasi arah.
- **Data:** API publik Indodax; *collector* Python dijalankan cron tiap 1 menit di VPS (UTC) dan disimpan di SQLite. *Candle* 1 menit dari `tradingview/history_v2` (`tf=1`). **Indodax tidak menyediakan candle 5 menit**, jadi *candle* 5 menit dibentuk dari agregasi *candle* 1 menit. Snapshot ticker ikut disimpan, tetapi tidak dipakai dalam eksperimen.
- **Desain lama (naskah `ddafadf`; sebagian sudah diganti, lihat ARAH BARU):**
  - horizon prediksi 1, 5, 15, 30, 60 menit (1 menit hanya untuk *candle* 1 menit); *time frame* *candle* 1 dan 5 menit;
  - harga *typical* (high+low+close)/3; target *log return*, dikonversi ke rupiah;
  - fitur dari harga dan volume *candle* saja;
  - model XGBoost, LightGBM, CatBoost, AdaBoost (AdaBoost.R2) + Naive;
  - optimasi: default, Grid (27), Random, TPE, CMA-ES, GA (NSGA-II) (30 *trial*); **sekarang** + GP dan PSO, tanpa QMC dan tanpa teknik tambahan;
  - data latih ±80% + data uji 20% (*purging* berbasis waktu); validasi *walk-forward* 5 fold dengan *purging* berbasis waktu; Tahap 3 = panjang data latih 100/75/50% (**sekarang** pembagian data 80/70/60%, data uji tetap);
  - metrik MAE, RMSE, MAPE, akurasi arah; uji Diebold-Mariano dengan koreksi HLN; koreksi Holm untuk uji berganda (**sekarang** DM/HLN/Holm dihapus);
  - Tahap 1 dan 2 memilih dari median MAE validasi vs Naive 4 model (rata-rata dua nilai tengah); RM2 diuji dengan DM metode optimasi terpilih vs default (keluarga Holm sendiri).
- **Menunggu keputusan dosen:** ada/tidaknya aplikasi web, aturan menentukan "model terbaik" (dikunci sebelum eksperimen final), multi-*seed*, 7 hal dari panduan format, dan 5 pertanyaan arah baru 1 Des 2026 (`hasil_riset_v*` blok ARAH BARU butir 10). Periode data sudah pasti: 10 Okt 2026 – 10 Feb 2027.
