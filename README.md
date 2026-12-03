# Sistem Pakar Identifikasi Hama dan Penyakit Tanaman Cabai

Aplikasi berbasis *Command Line Interface* (CLI) untuk membantu petani, penyuluh, maupun pegiat budidaya cabai melakukan identifikasi dini serangan hama dan penyakit tanaman berdasarkan gejala morfologis yang teramati di lapangan. Sistem ini mengombinasikan metode penalaran **Forward Chaining** dan **Certainty Factor (CF)** untuk menangani ketidakpastian tingkat keyakinan gejala serta menyajikan penjelasan hasil diagnosis secara transparan.

---

## 1. Judul, Deskripsi & Identitas

* **Nama Aplikasi:** Sistem Pakar Identifikasi Hama dan Penyakit Tanaman Cabai (`sistem-pakar-cabai`)
* **Domain Sistem Pakar:** Perlindungan Tanaman / Pertanian (Organisme Pengganggu Tumbuhan pada Tanaman Cabai)
* **Ringkasan Fungsi:**
  1. Memandu pengguna memilih tingkat keyakinan terhadap 12 gejala fisik pada daun, batang, dan buah cabai.
  2. Melakukan pencocokan aturan berbasis fakta (*Forward Chaining*) dan menghitung derajat keyakinan (*Certainty Factor*) secara sekuensial.
  3. Menampilkan peringkat kemungkinan hama/penyakit beserta jejak aturan aktif (*fired rules*), gejala terpenuhi, rincian perhitungan bobot, dan rekomendasi pengendalian awal.
* **Identitas Pembuat:**
  * **Nama:** Zaltan Ibrahim
  * **NIM:** 241011401573
  * **Mata Kuliah:** Kecerdasan Buatan / Sistem Pakar

---

## 2. Teknologi & Cara Menjalankan

### Prasyarat Lingkungan & Dependensi
* **Bahasa Pemrograman:** Python 3.8 atau versi lebih baru.
* **Dependensi Eksternal:** Tidak ada (*zero external dependencies*). Aplikasi hanya menggunakan pustaka standar bawaan Python (`json`, `os`, `sys`, `pathlib`).

### Struktur Direktori Proyek
```text
sistem-pakar-cabai/
├── README.md                    # Dokumentasi teknis utama aplikasi
├── knowledge_base/
│   └── rules.json               # Basis pengetahuan (gejala, skala CF, aturan IF-THEN, solusi)
├── engine/
│   ├── __init__.py
│   └── inference_engine.py      # Mesin inferensi Forward Chaining & Certainty Factor
├── app/
│   ├── __init__.py
│   └── main.py                  # Antarmuka CLI, validasi input, dan tampilan penjelasan
└── tests/
    └── test_cases.json          # Dataset skenario pengujian terstruktur
```

### Langkah Instalasi & Menjalankan Program
1. Ekstrak arsip `sistem-pakar-cabai.zip` ke direktori kerja Anda.
2. Buka terminal / Command Prompt / PowerShell, lalu arahkan ke folder proyek:
   ```bash
   cd sistem-pakar-cabai
   ```
3. Jalankan program utama:
   ```bash
   python app/main.py
   ```
   *(Catatan: Pada beberapa sistem Windows, gunakan perintah `py app/main.py` jika alias `python` belum terdaftar di PATH).*
4. Jawab setiap pertanyaan gejala dengan memasukkan angka `0` sampai `4` sesuai kondisi tanaman.

---

## 3. Basis Pengetahuan (Knowledge Base)

Seluruh data pengetahuan disimpan secara terpisah dari kode logika pada berkas `knowledge_base/rules.json`.

### Sumber Rujukan Domain
* Balai Penelitian Tanaman Sayuran (Balitsa), Badan Penelitian dan Pengembangan Pertanian — *Pedoman Pengendalian Organisme Pengganggu Tumbuhan (OPT) Utama pada Tanaman Cabai Merah*.

### Skala Nilai Keyakinan Pengguna ($CF_{user}$)
| Input | Keterangan Tingkat Keyakinan | Nilai $CF_{user}$ |
| :---: | :--- | :---: |
| `0` | Tidak mengalami gejala | `0.0` |
| `1` | Sedikit yakin | `0.4` |
| `2` | Cukup yakin | `0.6` |
| `3` | Yakin | `0.8` |
| `4` | Sangat yakin | `1.0` |

### Daftar Gejala / Fakta
| Kode Gejala | Deskripsi Gejala di Lapangan | Bagian Tanaman |
| :---: | :--- | :--- |
| `G01` | Daun muda keriting dan menggulung ke atas | Daun |
| `G02` | Terdapat bercak keperakan di permukaan bawah daun | Daun |
| `G03` | Pertumbuhan tanaman kerdil dan pucuk mengering | Tajuk / Pucuk |
| `G04` | Daun menguning dimulai dari pucuk lalu menyebar ke seluruh daun | Daun |
| `G05` | Tulang daun menebal dan daun menggulung ke atas seperti mangkuk | Daun |
| `G06` | Terdapat serangga kecil berwarna putih di balik daun | Daun |
| `G07` | Terdapat bercak cokelat kehitaman melingkar pada buah | Buah |
| `G08` | Buah membusuk basah dan mengering keriput di pohon | Buah |
| `G09` | Terdapat titik-titik hitam (konidia) pada pusat bercak buah | Buah |
| `G10` | Daun bagian bawah layu mendadak meski tanah cukup lembap | Daun / Seluruh Tanaman |
| `G11` | Pangkal batang berwarna cokelat kehitaman dan membusuk | Batang |
| `G12` | Jika pangkal batang dipotong dan dicelup air, keluar lendir putih keruh | Batang (Uji Vaskular) |

### Daftar Hama/Penyakit & Aturan (`IF-THEN Rules`)
| ID Aturan | Kode Target | Nama Hama / Penyakit (`THEN`) | Premis Gejala (`IF`) & Bobot Pakar ($CF_{pakar}$) | Rekomendasi Penanganan Awal |
| :---: | :---: | :--- | :--- | :--- |
| `R01` | `P01` | **Hama Thrips** (*Thrips parvispinus*) | `G01` (`0.8`) AND `G02` (`0.9`) AND `G03` (`0.6`) | Pasang perangkap likat biru/kuning, pangkas bagian terserang berat, dan semprot insektisida berbahan aktif abamektin atau spinosad sesuai dosis. |
| `R02` | `P02` | **Penyakit Virus Kuning / Gemini** (*Begomovirus*) | `G04` (`0.9`) AND `G05` (`0.8`) AND `G03` (`0.7`) | Cabut dan musnahkan tanaman terinfeksi agar tidak menular, kendalikan vektor kutu kebul, serta gunakan pupuk daun untuk memperkuat tanaman sehat. |
| `R03` | `P03` | **Hama Kutu Kebul** (*Bemisia tabaci*) | `G06` (`0.9`) AND `G01` (`0.6`) AND `G04` (`0.5`) | Gunakan mulsa plastik perak, pasang perangkap kuning, dan aplikasikan insektisida berbahan aktif imidakloprid atau tiametoksam secara bergilir. |
| `R04` | `P04` | **Penyakit Antraknosa / Patek** (*Colletotrichum spp.*) | `G07` (`0.8`) AND `G08` (`0.8`) AND `G09` (`0.9`) | Petik dan musnahkan buah yang terinfeksi, perbaiki drainase/jarak tanam agar tidak lembap, dan semprot fungisida berbahan aktif mankozeb atau propineb. |
| `R05` | `P05` | **Penyakit Layu Bakteri** (*Ralstonia solanacearum*) | `G10` (`0.8`) AND `G11` (`0.7`) AND `G12` (`0.95`) | Cabut tanaman sakit beserta tanah di sekitar perakaran, taburi kapur pertanian (dolomit) pada lubang bekas tanaman, dan gunakan agen hayati *Trichoderma sp.* |

---

## 4. Metode Inferensi & Contoh Perhitungan

### Alur Penalaran
1. **Akuisisi Fakta (Working Memory):** Aplikasi mengumpulkan seluruh input $CF_{user}$ dari pengguna untuk gejala `G01`–`G12`.
2. **Forward Chaining (Data-Driven):** Mesin inferensi (`ExpertSystemEngine.infer`) memindai setiap aturan (`R01`–`R05`) untuk memeriksa premis gejala yang memiliki nilai $CF_{user} > 0$. Aturan dengan minimal satu gejala terpenuhi ditandai sebagai aturan aktif (*fired rule*).
3. **Perhitungan Certainty Factor (CF):**
   * **CF Gejala Tunggal:**
     $$CF(H, E_i) = CF_{pakar}(E_i) 	imes CF_{user}(E_i)$$
   * **Kombinasi CF Sekuensial (untuk beberapa gejala dalam satu aturan):**
     $$CF_{combine}(CF_1, CF_2) = CF_1 + CF_2 	imes (1 - CF_1)$$
   * **Persentase Keyakinan:**
     $$	ext{Persentase} = CF_{akhir} 	imes 100\%$$
4. **Pemeringkatan Hasil:** Seluruh kandidat penyakit/hama yang aktif diurutkan dari nilai $CF_{akhir}$ tertinggi ke terendah.

### Contoh Perhitungan Langkah demi Langkah (Kasus Uji `TC-01`)
Misalkan pengguna mengamati gejala pada tanaman cabai dengan tingkat keyakinan berikut:
* `G01` (Daun muda keriting dan menggulung ke atas) = **Yakin** ($CF_{user} = 0.8$)
* `G02` (Terdapat bercak keperakan di permukaan bawah daun) = **Sangat yakin** ($CF_{user} = 1.0$)
* `G03` (Pertumbuhan tanaman kerdil dan pucuk mengering) = **Cukup yakin** ($CF_{user} = 0.6$)
* Gejala `G04`–`G12` = **Tidak mengalami** ($CF_{user} = 0.0$)

**Langkah 1 — Penelusuran Aturan Aktif (*Fired Rules*):**
* Aturan `R01` aktif karena gejala `G01`, `G02`, dan `G03` bernilai $> 0$.
* Aturan `R02` ikut aktif sebagian karena gejala `G03` ($CF = 0.7 	imes 0.6 = 0.42$).
* Aturan `R03` ikut aktif sebagian karena gejala `G01` ($CF = 0.6 	imes 0.8 = 0.48$).
* Aturan `R04` dan `R05` tidak aktif karena tidak ada premisnya yang terpenuhi.

**Langkah 2 — Perhitungan CF pada Aturan Utama `R01` (Hama Thrips):**
1. Hitung CF masing-masing gejala:
   * $CF(G01) = CF_{pakar}(G01) 	imes CF_{user}(G01) = 0.8 	imes 0.8 = 0.64$
   * $CF(G02) = CF_{pakar}(G02) 	imes CF_{user}(G02) = 0.9 	imes 1.0 = 0.90$
   * $CF(G03) = CF_{pakar}(G03) 	imes CF_{user}(G03) = 0.6 	imes 0.6 = 0.36$
2. Kombinasikan $CF(G01)$ dan $CF(G02)$:
   $$CF_{combine1} = 0.64 + 0.90 	imes (1 - 0.64) = 0.64 + (0.90 	imes 0.36) = 0.64 + 0.324 = 0.964$$
3. Kombinasikan $CF_{combine1}$ dengan $CF(G03)$:
   $$CF_{combine2} = 0.964 + 0.36 	imes (1 - 0.964) = 0.964 + (0.36 	imes 0.036) = 0.964 + 0.01296 = 0.97696$$
4. Pembulatan 4 desimal menghasilkan **$CF_{akhir} = 0.977$** atau **$97.7\%$** untuk kesimpulan **Hama Thrips (`P01`)**.

---

## 5. Fitur Penjelasan (Explanation Facility)

Agar sistem pakar tidak bersifat *black-box*, modul `engine/inference_engine.py` merekam jejak penalaran (*trace*) selama proses inferensi berlangsung dan mengembalikannya ke antarmuka `app/main.py` untuk ditampilkan dalam bagian **Rincian Penjelasan (Explanation Facility)**:

1. **Kesimpulan Utama & Peringkat Kandidat:** Menampilkan diagnosis teratas beserta daftar seluruh aturan lain yang ikut aktif berdasarkan irisan gejala (misalnya `R03` dan `R02` pada kasus `TC-01`).
2. **Rasio Kelengkapan Premis:** Menunjukkan jumlah gejala yang terpenuhi dibandingkan total kondisi pada aturan tersebut (contoh: `Gejala Terpenuhi (3/3)`).
3. **Transparansi Bobot Gejala:** Merinci setiap kode dan nama gejala yang berkontribusi beserta operasi perkalian bobotnya (`[CF Pakar=0.8 x CF User=0.8 = 0.64]`), sehingga pengguna dapat menelusuri alasan matematis di balik skor akhir.

---

## 6. Skenario Pengujian

Pengujian dilakukan menggunakan dataset `tests/test_cases.json` serta pengujian langsung melalui antarmuka CLI untuk memverifikasi akurasi perhitungan dan ketahanan validasi input:

| ID Uji | Skenario Pengujian & Input | Hasil yang Diharapkan | Keluaran Aktual Aplikasi | Status |
| :---: | :--- | :--- | :--- | :---: |
| `TC-01` | Gejala lengkap Hama Thrips (`G01=0.8`, `G02=1.0`, `G03=0.6`, lainnya `0`) | Kesimpulan utama **Hama Thrips (97.7%)**, diikuti kandidat irisan `R03` (48.0%) dan `R02` (42.0%) | Kesimpulan utama **Hama Thrips (97.7% / CF = 0.977)** beserta rincian 3 aturan aktif | Sesuai |
| `TC-02` | Gejala lengkap Virus Kuning (`G03=0.8`, `G04=1.0`, `G05=0.8`, lainnya `0`) | Kesimpulan utama **Penyakit Virus Kuning / Gemini (98.54%)** | Kesimpulan utama **Penyakit Virus Kuning / Gemini (98.54% / CF = 0.9854)** | Sesuai |
| `TC-03` | Gejala khas Antraknosa / Patek (`G07=0.8`, `G08=0.8`, `G09=1.0`, lainnya `0`) | Kesimpulan utama **Penyakit Antraknosa / Patek (98.7%)** | Kesimpulan utama **Penyakit Antraknosa / Patek (98.7% / CF = 0.987)** | Sesuai |
| `TC-04` | Gejala khas Layu Bakteri (`G10=0.8`, `G11=0.6`, `G12=1.0`, lainnya `0`) | Kesimpulan utama **Penyakit Layu Bakteri (98.96%)** | Kesimpulan utama **Penyakit Layu Bakteri (98.96% / CF = 0.9896)** | Sesuai |
| `TC-05` | Gejala irisan daun keriting & menguning (`G01=0.8`, `G04=0.8`, `G06=0.8`, lainnya `0`) | Kesimpulan utama **Hama Kutu Kebul (91.94%)**, mengungguli Thrips (64.0%) dan Virus Kuning (72.0%) | Kesimpulan utama **Hama Kutu Kebul (91.94% / CF = 0.9194)** berada di peringkat 1 | Sesuai |
| `TC-06` | Semua gejala diisi `0` (Tidak mengalami gejala) | Menampilkan pesan informatif bahwa tidak ada aturan yang cocok tanpa *error* | Menampilkan pesan `"Tidak ada gejala yang dipilih atau tidak ditemukan aturan yang cocok."` | Sesuai |
| `TC-07` | Input tidak valid (menekan `Enter` kosong, huruf `abc`, atau angka `9`) | Menolak input dengan pesan peringatan dan meminta input ulang tanpa *crash* | Menampilkan `[!] Input tidak boleh kosong` / `[!] Pilihan tidak valid` dan mengulang pertanyaan | Sesuai |
