# Statika (Statics)

- **ID Konsep:** `engineering.fundamentals.statics`
- **Versi:** `0.1.0`
- **Tingkat Validasi:** `L0` (Draf edukasi; menunggu peninjauan ilmiah manusia)

## 1. Tujuan Pembelajaran

Setelah mempelajari materi ini, pembelajar diharapkan mampu:

1. Menjelaskan definisi statika rekayasa serta membedakan model partikel dan benda tegar teridealisasi.
2. Menguraikan gaya vektor 2D menjadi komponen Kartesius $(F_x, F_y)$ dan menentukan gaya resultan dalam satuan SI.
3. Menyusun diagram benda bebas (DBB) konseptual dan menerapkan persamaan kesetimbangan translasi serta rotasi dengan konvensi tanda yang konsisten.
4. Menghitung momen gaya terhadap titik acuan sembarang dan memahami batasan prinsip transmisibilitas.
5. Menentukan pusat massa diskrit 2D serta menguji batas gesekan statis Coulomb konseptual.
6. Membedakan kesetimbangan matematis dari kelayakan atau keselamatan struktur fisik nyata.

## 2. Penjelasan Intuitif

Bayangkan sebuah buku diam di atas meja atau sebuah papan mainan yang diseimbangkan di atas dua penumpu. Meskipun banyak gaya bekerja pada benda tersebut (seperti berat ke bawah dan gaya reaksi penumpu ke atas), benda tidak mengalami percepatan gerak lurus maupun percepatan putar. Statika adalah cabang mekanika klasik yang mempelajari bagaimana gaya-gaya dan kecenderungan putarnya (momen) saling meniadakan secara tepat sehingga benda berada dalam **kesetimbangan statis**.

## 3. Definisi Istilah Teknik

- **Skalar dan Vektor:** Besaran skalar hanya memiliki nilai dan satuan (misalnya massa $m$ dalam kg), sedangkan gaya ($\mathbf{F}$) adalah vektor yang memiliki besar, arah, dan garis kerja.
- **Model Partikel:** Benda dimodelkan sebagai satu titik bermassa tanpa ukuran geometri sehingga semua gaya berpotongan di satu titik (konkuren).
- **Benda Tegar Teridealisasi (Rigid Body):** Benda abstrak yang jarak antar titik-titiknya diasumsikan tidak berubah sama sekali saat dibebani (nol deformasi).
- **Diagram Benda Bebas (DBB / Free-Body Diagram):** Sketsa konseptual yang memisahkan suatu benda dari lingkungannya dan menampilkan seluruh gaya eksternal serta reaksi tumpuan yang bekerja pada batas benda tersebut.
- **Momen Gaya ($M_{O,z}$):** Ukuran kecenderungan gaya untuk memutar benda tegar terhadap titik acuan $O$.
- **Pusat Massa:** Posisi rata-rata berbobot massa dari kumpulan partikel.

## 4. Dasar Matematika dan Fisika

Statika berpijak pada Hukum II Newton ($\sum \mathbf{F} = m\mathbf{a}$) dengan syarat percepatan nol ($\mathbf{a} = \mathbf{0}$) dan percepatan sudut nol ($\alpha = 0$) pada kerangka acuan inersial. Secara matematis, kita menggunakan sistem koordinat Kartesius tangan kanan: sumbu $+x$ ke kanan, $+y$ ke atas, sudut $\theta$ diukur berlawanan arah jarum jam (CCW) dari $+x$, dan momen $M_{O,z}$ bernilai **positif** jika berlawanan arah jarum jam (CCW) serta **negatif** jika searah jarum jam (CW).

## 5. Penjelasan Persamaan

1. **Penguraian Komponen Gaya 2D:**
   $$F_x = F \cos\theta, \qquad F_y = F \sin\theta$$
   Resultan beberapa gaya adalah $R_x = \sum F_x$, $R_y = \sum F_y$, dengan besar $\|\mathbf{R}\| = \sqrt{R_x^2 + R_y^2}$.
2. **Syarat Kesetimbangan Translasi 2D:**
   $$\sum F_x = 0, \qquad \sum F_y = 0$$
3. **Momen Gaya dan Kesetimbangan Rotasi 2D:**
   $$M_{O,z} = (x - x_O) F_y - (y - y_O) F_x, \qquad \sum M_{O,z} = 0$$
   Jika $\sum \mathbf{F} = \mathbf{0}$ dan $\sum M_{O,z} = 0$ di satu titik acuan $O$, maka jumlah momen juga nol terhadap titik mana pun di bidang.
4. **Pusat Massa Diskrit 2D:**
   $$x_{\text{cm}} = \frac{\sum m_i x_i}{\sum m_i}, \qquad y_{\text{cm}} = \frac{\sum m_i y_i}{\sum m_i}$$
5. **Model Gesekan Statis Kering (Coulomb):**
   $$|f_s| \le f_{s,\max} = \mu_s N$$
   Gaya gesek statis bersifat reaktif: besarnya menyesuaikan gaya dorong tangensial hingga batas maksimum $\mu_s N$.

## 6. Penjelasan Satuan SI

Seluruh perhitungan menggunakan satuan SI koheren: gaya dalam newton (N = kg·m·s⁻²), panjang/koordinat dalam meter (m), massa dalam kilogram (kg), sudut dalam radian (rad) atau derajat yang dikonversi ke radian, momen gaya dalam newton-meter (N·m — tidak ditulis joule agar tidak tertukar dengan energi), serta koefisien gesek $\mu_s$ tak berdimensi (satuan 1).

## 7. Analogi yang Relevan

Bayangkan jungkat-jungkit mainan. Agar tidak berputar, beban berat yang duduk dekat titik tumpu harus diimbangi beban lebih ringan yang duduk lebih jauh dari titik tumpu. Perkalian gaya dan lengan tegak lurus itulah intuisi momen. Prinsip transmisibilitas dapat dibayangkan seperti menarik atau mendorong sebuah balok kaku sepanjang garis lurus yang sama: efek luar terhadap keseimbangan gerak balok sama, tetapi bagian dalam balok merasakan tarikan atau tekanan lokal yang berbeda.

## 8. Contoh Perhitungan Langkah demi Langkah

**Soal:** Sebuah segmen garis tegar abstrak tanpa massa sepanjang $L = 4,0$ m ditumpu secara vertikal di titik $A$ ($x = 0$) dan $B$ ($x = 4,0$ m). Gaya vertikal ke bawah sebesar $P = 120$ N bekerja di $x = 1,0$ m. Tentukan reaksi vertikal ideal $R_A$ dan $R_B$.

- **Langkah 1 (DBB & Konvensi):** Tetapkan $+y$ ke atas dan momen CCW positif. Gaya luar terdiri dari $R_A$ (ke atas di $x = 0$), $P = -120$ N (di $x = 1,0$ m), dan $R_B$ (ke atas di $x = 4,0$ m).
- **Langkah 2 (Kesetimbangan Momen terhadap $A$):**
  $$\sum M_{A,z} = (1{,}0)(-120) + (4{,}0)(R_B) = 0 \implies 4{,}0 R_B = 120 \implies R_B = 30{,}0\text{ N}$$
- **Langkah 3 (Kesetimbangan Gaya Vertikal):**
  $$\sum F_y = R_A + R_B - 120 = 0 \implies R_A = 120 - 30{,}0 = 90{,}0\text{ N}$$
- **Langkah 4 (Pemeriksaan Invariansi Titik Acuan):** Hitung momen terhadap titik sembarang $Q = (10,0;\,-5,0)$ m:
  $$(-10)(90) + (-9)(-120) + (-6)(30) = -900 + 1080 - 180 = 0\text{ N}\cdot\text{m}$$
  Hasil konsisten secara matematis.

## 9. Kesalahan Pemahaman Umum

1. **Mengira benda setimbang pasti diam:** Benda yang bergerak dengan kecepatan konstan juga memiliki $\sum \mathbf{F} = \mathbf{0}$.
2. **Mengira $\sum \mathbf{F} = \mathbf{0}$ sudah cukup untuk benda tegar:** Sepasang gaya sejajar yang sama besar dan berlawanan arah (kopel) menghasilkan gaya total nol tetapi momen total tidak nol.
3. **Selalu memakai $f_s = \mu_s N$:** Nilai $\mu_s N$ hanyalah batas *maksimum* sebelum tergelincir, bukan besar gaya gesek pada setiap kondisi diam.
4. **Menyamakan kesetimbangan dengan keamanan struktur:** Kesetimbangan benda tegar tidak memeriksa apakah bahan patah, luluh, atau melendut berlebihan.

## 10. Latihan Konseptual

1. Mengapa prinsip transmisibilitas berlaku untuk menentukan reaksi tumpuan luar pada benda tegar, tetapi tidak berlaku ketika kita ingin menghitung tegangan lokal di dalam material?
2. Sebuah benda tegar 2D menerima gaya +10 N ke atas di (0, 0) dan −10 N ke bawah di (2, 0). Apakah benda ini berada dalam kesetimbangan translasi? Apakah berada dalam kesetimbangan rotasi?

## 11. Latihan Numerik

1. Uraikan gaya abstrak $F = 100$ N pada sudut $\theta = 60°$ CCW dari sumbu $+x$ ke komponen $(F_x, F_y)$.
2. Dua massa titik $m_1 = 2,0$ kg di (0, 0) m dan $m_2 = 3,0$ kg di (5,0; 10,0) m membentuk sistem diskrit. Hitung pusat massa $(x_{\text{cm}}, y_{\text{cm}})$.
3. Gaya normal abstrak $N = 50$ N dengan $\mu_s = 0,4$ dikenai gaya dorong tangensial +20 N. Apakah kesetimbangan statis masih mungkin secara ideal?

## 12. Jawaban dan Pembahasan

- **Konseptual 1:** Menggeser gaya sepanjang garis kerjanya tidak mengubah $\sum \mathbf{F}$ maupun $\mathbf{r}\times\mathbf{F}$ terhadap titik acuan eksternal, tetapi mengubah titik masuk gaya ke bahan sehingga mengubah distribusi tegangan internal (tarik vs tekan di segmen tertentu).
- **Konseptual 2:** Kesetimbangan translasi terpenuhi ($\sum F_y = 10 - 10 = 0$ N), tetapi kesetimbangan rotasi **tidak** terpenuhi karena momen terhadap asal adalah $M_z = (2)(-10) = -20$ N·m (bukan nol; kopel murni).
- **Numerik 1:** $F_x = 100\cos 60^\circ = 50,0$ N; $F_y = 100\sin 60^\circ = 50\sqrt{3} \approx 86,6025$ N.
- **Numerik 2:** $x_{\text{cm}} = (2\cdot 0 + 3\cdot 5)/5 = 3,0$ m; $y_{\text{cm}} = (2\cdot 0 + 3\cdot 10)/5 = 6,0$ m.
- **Numerik 3:** $f_{s,\max} = 0,4 \times 50 = 20,0$ N. Karena $|20,0| \le 20,0$, kesetimbangan statis tepat berada di ambang gerak dengan gaya gesek yang dibutuhkan sebesar −20,0 N.

## 13. Batasan Penerapan

Model dalam modul ini terbatas pada contoh ruang kelas 2D teridealisasi dengan benda tegar sempurna dan gaya terkonsentrasi. Persamaan ini **bukan** prosedur perancangan struktur nyata, sertifikasi daya dukung, penentuan ukuran komponen bangunan, atau rekomendasi beban operasional.

## 14. Kesimpulan

Statika membangun kerangka analitis untuk kesetimbangan gaya ($\sum \mathbf{F} = \mathbf{0}$) dan momen ($\sum M_{O,z} = 0$) pada model partikel dan benda tegar dalam satuan SI. Pemahaman tegas atas konvensi tanda, diagram benda bebas, serta batas antara kesetimbangan matematis dan keamanan material menjadi prasyarat penting untuk mempelajari tegangan dan regangan.
