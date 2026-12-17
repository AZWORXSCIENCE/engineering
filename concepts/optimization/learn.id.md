# Optimasi Teknik (Engineering Optimization)

- **ID Konsep:** `engineering.fundamentals.optimization`
- **Versi:** `0.1.0`
- **Tingkat Validasi:** `L0` (Draf edukasi; menunggu peninjauan ilmiah manusia)

## 1. Tujuan Pembelajaran

1. Merumuskan masalah optimasi matematis dengan mengidentifikasi variabel keputusan, fungsi objektif, kendala, dan daerah layak (feasible region).
2. Menerapkan syarat turunan pertama dan kedua serta membedakan fungsi konveks vs nonkonveks dan ekstremum lokal vs global.
3. Membandingkan solusi stasioner interior terhadap solusi batas (boundary optimum) pada interval tertutup.
4. Membedakan optimasi analitik, pencarian kisi (grid search), penurunan gradien (gradient descent), kompromi multi-objektif Pareto, serta kelayakan matematis vs kelayakan praktis.

## 2. Penjelasan Intuitif

Setelah memiliki model sistem, pertanyaan berikutnya adalah: *pilihan parameter mana yang memberikan hasil terbaik tanpa melanggar batasan yang ada?* Optimasi matematis mengubah pertanyaan "mencari yang terbaik" menjadi masalah kalkulus dan komputasi yang terukur—sekaligus mengajarkan kehati-hatian karena "terbaik menurut rumus ideal" belum tentu aman atau layak di dunia nyata.

## 3. Definisi Istilah Teknik

- **Variabel Keputusan ($x$):** Besaran yang dapat diatur oleh perancang.
- **Fungsi Objektif ($f(x)$):** Ukuran kinerja skalar yang diminimalkan (memaksimalkan $h(x)$ setara dengan meminimalkan $-h(x)$).
- **Kendala dan Daerah Layak ($\mathcal{F}$):** Pembatasan matematis ($g_i(x) \le 0$, $h_j(x) = 0$, atau batas $L \le x \le U$) yang menentukan himpunan kandidat yang diperbolehkan.
- **Minimum Lokal vs Global:** Minimum *lokal* hanya terendah di lingkungan sekitarnya; minimum *global* terendah di seluruh daerah layak.
- **Fungsi Konveks:** Fungsi berbentuk "mangkuk menghadap ke atas" ($f''(x) \ge 0$ untuk fungsi mulus 1D), di mana setiap minimum lokal pasti merupakan minimum global.
- **Optimal Pareto:** Kondisi multi-objektif di mana tidak ada kandidat layak lain yang memperbaiki satu tujuan tanpa memperburuk tujuan lainnya.

## 4. Dasar Matematika dan Fisika

Pada titik interior $x^* \in (L, U)$ dari fungsi mulus: syarat perlu ekstremum adalah titik stasioner $f'(x^*) = 0$, sedangkan syarat cukup minimum lokal ketat adalah $f''(x^*) > 0$ (jika $f''(x^*) < 0$, titik tersebut maksimum lokal). Jika fungsi tidak konveks, beberapa lembah dapat muncul sehingga algoritma lokal sangat bergantung pada titik awal $x_0$. Pada interval tertutup $[L, U]$, solusi optimal bisa jatuh tepat di **batas** $x = L$ atau $x = U$ meskipun $f'(x) \neq 0$.

## 5. Penjelasan Persamaan

1. **Bentuk Umum Optimasi:** $\min_{x\in\mathcal{F}} f(x)$ dengan kendala $g_i(x)\le 0$, $h_j(x)=0$.
2. **Uji Turunan Pertama dan Kedua:** $f'(x^*) = 0$ dan $f''(x^*) > 0 \implies$ minimum lokal ketat.
3. **Penurunan Gradien 1D Langkah Tetap:**
   $$x_{k+1} = x_k - \alpha f'(x_k), \qquad \alpha > 0$$
   Untuk kuadratik konveks $ax^2 + bx + c$ ($a > 0$), konvergensi mensyaratkan $0 < \alpha < 1/a$.
4. **Skalarisasi Jumlah Berbobot Multi-Objektif:**
   $$J(x) = w_1 f_1(x) + (1 - w_1) f_2(x), \qquad w_1 \in [0, 1]$$

## 6. Penjelasan Satuan SI

Suku-suku dalam fungsi objektif atau skalarisasi multi-objektif wajib memiliki satuan SI yang sama atau terlebih dahulu dinormalisasi menjadi besaran tak berdimensi (1). Bobot $w_1$ dan koefisien kombinasi konveks $\lambda$ bersifat tak berdimensi (1).

## 7. Analogi yang Relevan

Bayangkan mencari titik terendah di sebuah lembah berkabut hanya dengan merasakan kemiringan tanah di bawah kaki (*gradient descent*). Jika wilayahnya hanya memiliki satu mangkuk besar (**konveks**), berjalan turun pasti membawa kita ke titik terendah global. Namun jika wilayahnya berbukit-bukit (**nonkonveks**), berjalan turun dari titik awal yang salah bisa menjebak kita di cekungan dangkal (**minimum lokal**) sementara lembah terdalam (**minimum global**) berada di balik bukit.

## 8. Contoh Perhitungan Langkah demi Langkah

**Soal:** Analisis fungsi nonkonveks $p(x) = 3x^4 - 4x^3 - 12x^2 + 20$ untuk mencari seluruh titik stasioner dan membedakan minimum lokal dari minimum global.

- **Langkah 1 (Turunan Pertama):** $p'(x) = 12x^3 - 12x^2 - 24x = 12x(x - 2)(x + 1) = 0$. Titik stasioner: $x = -1, 0, 2$.
- **Langkah 2 (Turunan Kedua):** $p''(x) = 36x^2 - 24x - 24$.
  - Di $x = -1$: $p''(-1) = +36 > 0 \implies$ **minimum lokal**, $p(-1) = 15$.
  - Di $x = 0$: $p''(0) = -24 < 0 \implies$ **maksimum lokal**, $p(0) = 20$.
  - Di $x = 2$: $p''(2) = +72 > 0 \implies$ **minimum global**, $p(2) = -12$.
- **Pelajaran Komputasi:** Penurunan gradien dari $x_0 = -1,5$ ($\alpha = 0,01$) berhenti di $x = -1$ ($p = 15$), gagal mencapai minimum global $x = 2$ ($p = -12$).

## 9. Kesalahan Pemahaman Umum

1. **Mengira $f'(x^*) = 0$ selalu menghasilkan minimum global:** Titik stasioner bisa berupa maksimum, titik belok, atau minimum lokal, dan pada domain berkendala solusi sering berada di tepi batas.
2. **Memilih ukuran langkah $\alpha$ terlalu besar pada gradient descent:** Jika $\alpha$ melampaui batas kestabilan ($2/L_{\text{Lip}}$), iterasi justru melompat-lompat dan divergen ke tak hingga.
3. **Menyamakan optimal matematis dengan layak pakai di lapangan:** Solusi optimal dari model sederhana yang melupakan kendala keselamatan atau ketidakpastian bahan bisa sangat berbahaya bila langsung diterapkan.

## 10. Latihan Konseptual

1. Mengapa meminimalkan fungsi konkaf ($a < 0$) seperti $g(x) = -x^2 + 4x$ pada interval tertutup [0, 5] pasti menghasilkan solusi di salah satu ujung batas interval?
2. Kapan kandidat desain $A$ dikatakan mendominasi kandidat $B$ dalam masalah minimisasi dua objektif $(f_1, f_2)$?

## 11. Latihan Numerik

1. Minimalkan $f(x) = 2x^2 - 8x + 11$ pada interval [0, 5], lalu ulangi pada interval [3, 5].
2. Diberikan empat titik objektif $(f_1, f_2)$ untuk diminimalkan: $P_0 = (1, 6)$, $P_1 = (3, 2)$, $P_2 = (4, 3)$, $P_3 = (6, 1)$. Tentukan himpunan optimal Pareto dan titik terbaik untuk bobot sama $w_1 = 0,5$.

## 12. Jawaban dan Pembahasan

- **Konseptual 1:** Karena $g''(x) = -2 < 0$, titik stasioner interior ($x = 2$) adalah maksimum lokal; nilai fungsi terus menurun menuju ujung interval sehingga minimum global wajib berada di batas ($g(0) = 0$, $g(5) = -5 \implies x^* = 5$).
- **Konseptual 2:** $A$ mendominasi $B$ jika $f_1(A) \le f_1(B)$ dan $f_2(A) \le f_2(B)$ dengan minimal satu ketaksamaan ketat ($<$).
- **Numerik 1:** Titik stasioner $x^* = 8/4 = 2$ ($f(2) = 3$). Pada [0, 5]: solusi interior $x = 2$, $f = 3$. Pada [3, 5]: $x = 2$ di luar batas sehingga solusi batas bawah $x = 3$, $f(3) = 5$.
- **Numerik 2:** $P_2 = (4, 3)$ didominasi ketat oleh $P_1 = (3, 2)$, sehingga himpunan Pareto adalah $\{P_0, P_1, P_3\}$. Dengan $w_1 = 0,5$, nilai $J = [3,5;\; 2,5;\; 3,5;\; 3,5]$ sehingga terbaik adalah $P_1$ ($J = 2,5$).

## 13. Batasan Penerapan

Modul ini hanya menggunakan fungsi objektif abstrak ruang kelas. Hasil optimal dari model matematis ideal **tidak pernah** otomatis cocok untuk penerapan teknik nyata, perancangan struktur kritis, maupun sistem berbahaya.

## 14. Kesimpulan

Optimasi teknik menyatukan perumusan kendala, kalkulus turunan, analisis konveksitas, pencarian numerik, serta kompromi Pareto. Sikap kritis terhadap titik lokal, kestabilan langkah, dan kelayakan praktis membedakan optimasi ilmiah yang matang dari ketergantungan buta pada keluaran algoritma.
