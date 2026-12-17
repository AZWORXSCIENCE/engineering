# Tegangan dan Regangan (Stress and Strain)

- **ID Konsep:** `engineering.fundamentals.stress-strain`
- **Versi:** `0.1.0`
- **Tingkat Validasi:** `L0` (Draf edukasi; menunggu peninjauan ilmiah manusia)

## 1. Tujuan Pembelajaran

1. Menjelaskan idealisasi kontinum serta mendefinisikan tegangan normal, tegangan geser, regangan normal, dan regangan geser sudut kecil dalam satuan SI.
2. Menerapkan Hukum Hooke uniaksial, perpanjangan aksial, rasio Poisson, serta hubungan modulus geser isotropik dengan nilai hipotetis ruang kelas.
3. Membedakan hukum kekekalan/kesetimbangan dari model konstitutif empiris elastis linier.
4. Memahami perbedaan deformasi elastis vs plastis secara konseptual, variabilitas material, serta perbedaan tegangan matematis dan keselamatan struktur nyata.

## 2. Penjelasan Intuitif

Pada statika kita menganggap benda tidak berubah bentuk. Namun dalam kenyataan, seutas kawat akan sedikit memanjang saat ditarik, dan sebuah karet akan menipis di bagian samping saat diregangkan. Gaya tarik 1 000 N mudah memutus benang tipis tetapi nyaris tidak terasa pada batang tebal. Karena itu, ilmu rekayasa mengukur **intensitas gaya per satuan luas (tegangan)** dan **perubahan ukuran relatif (regangan)**.

## 3. Definisi Istilah Teknik

- **Idealisasi Kontinum:** Menganggap material padat tersebar kontinu dan seragam pada skala makroskopik, mengabaikan struktur diskrit atom atau butir kristal.
- **Tegangan Normal ($\sigma$):** Gaya internal tegak lurus bidang potong dibagi luas penampang, $\sigma = F/A$ (+ tarik, − tekan).
- **Tegangan Geser ($\tau$):** Gaya internal sejajar bidang potong dibagi luas bidang geser, $\tau = V/A_s$.
- **Regangan Normal ($\varepsilon$):** Perubahan panjang relatif $\varepsilon = \Delta L / L_0$ (tak berdimensi).
- **Regangan Geser ($\gamma$):** Perubahan sudut siku-siku (dalam radian) akibat geseran; untuk sudut kecil $\gamma \approx \delta_s / h$.
- **Deformasi Elastis vs Plastis:** Deformasi elastis kembali ke bentuk semula setelah beban dilepas; deformasi plastis meninggalkan perubahan bentuk permanen.
- **Modulus Young ($E$) dan Rasio Poisson ($\nu$):** $E$ mengukur kekakuan tarik/tekan linier, sedangkan $\nu$ mengukur perbandingan penyusutan lateral terhadap regangan aksial.

## 4. Dasar Matematika dan Fisika

Dengan metode potongan dari statika, gaya internal aksial $F$ ditentukan dari kesetimbangan, lalu dibagi luas penampang $A$. Hubungan antara tegangan dan regangan bukan berasal dari hukum Newton, melainkan **model konstitutif empiris** yang diperoleh dari pengamatan eksperimental bahan dalam rentang regangan sangat kecil ($|\varepsilon| \ll 1$).

## 5. Penjelasan Persamaan

1. **Tegangan dan Regangan Normal:**
   $$\sigma = \frac{F}{A}, \qquad \varepsilon = \frac{\Delta L}{L_0}$$
2. **Tegangan dan Regangan Geser Sudut Kecil:**
   $$\tau = \frac{V}{A_s}, \qquad \gamma \approx \frac{\delta_s}{h}$$
3. **Hukum Hooke Uniaksial dan Perpanjangan Aksial Ideal:**
   $$\sigma = E \varepsilon \implies \Delta L = \frac{F L_0}{A E}$$
4. **Efek Poisson dan Modulus Geser Isotropik:**
   $$\varepsilon_{\text{lat}} = -\nu \varepsilon_{\text{axial}}, \qquad G = \frac{E}{2(1+\nu)} \quad (-1 < \nu < 0{,}5)$$

## 6. Penjelasan Satuan SI

Tegangan ($\sigma, \tau$) serta modulus elastisitas ($E, G$) bersatuan pascal (Pa = N/m², sering dinyatakan dalam MPa = 10⁶ Pa atau GPa = 10⁹ Pa). Regangan normal ($\varepsilon$) dan rasio Poisson ($\nu$) tidak berdimensi (satuan 1); regangan geser ($\gamma$) bersatuan radian (rad, juga tak berdimensi).

## 7. Analogi yang Relevan

Bayangkan menarik gelang karet tipis secara perlahan: makin kuat ditarik (selama masih dalam batas elastis), karet memanjang secara sebanding sekaligus tampak lebih ramping di bagian samping (efek Poisson). Jika dilepas, gelang kembali ke panjang semula (elastis). Namun jika ditarik melampaui batas tertentu, sifat linier rusak, karet melar permanen (plastis), lalu putus (kegagalan).

## 8. Contoh Perhitungan Langkah demi Langkah

**Soal (Nilai Hipotetis Ruang Kelas):** Sebuah batang prismatik hipotetis dengan $L_0 = 2,0$ m, $A = 4,0 \times 10^{-4}$ m², $E = 200$ GPa ($2,0 \times 10^{11}$ Pa), dan $\nu = 0,30$ dikenai gaya tarik aksial $F = 20\,000$ N dalam daerah elastis linier. Hitung $\sigma$, $\varepsilon$, $\Delta L$, dan $\varepsilon_{\text{lat}}$.

- **Langkah 1 (Tegangan Normal):** $\sigma = 20\,000 / (4,0 \times 10^{-4}) = 5,0 \times 10^7$ Pa = 50 MPa.
- **Langkah 2 (Regangan Normal):** $\varepsilon = \sigma / E = (5,0 \times 10^7)/(2,0 \times 10^{11}) = 2,5 \times 10^{-4}$.
- **Langkah 3 (Perpanjangan Aksial):** $\Delta L = \varepsilon L_0 = (2,5 \times 10^{-4})(2,0) = 5,0 \times 10^{-4}$ m (0,5 mm).
- **Langkah 4 (Regangan Lateral):** $\varepsilon_{\text{lat}} = -0,30 \times 2,5 \times 10^{-4} = -7,5 \times 10^{-5}$ (tanda negatif menandakan penyusutan arah melintang).

## 9. Kesalahan Pemahaman Umum

1. **Menyamakan gaya dengan tegangan:** Gaya ($F$) bersatuan N, sedangkan tegangan ($\sigma$) adalah gaya per luas (Pa).
2. **Menganggap Hukum Hooke berlaku tanpa batas:** Di atas batas proporsional atau titik luluh, hubungan $\sigma = E\varepsilon$ tidak berlaku lagi.
3. **Mengabaikan tanda tarik/tekan:** Perjanjian standar memakai tanda positif untuk tarik/pemanjangan dan negatif untuk tekan/pemendekan.
4. **Mengira $\sigma$ rendah menjamin komponen aman:** Konsentrasi tegangan di sudut/lubang, tekuk (buckling) pada batang tekan langsing, retak lelah (fatigue), dan variasi bahan nyata dapat memicu kegagalan jauh di bawah prediksi rumus ideal.

## 10. Latihan Konseptual

1. Mengapa Hukum Hooke disebut hubungan konstitutif empiris dan bukan hukum kekekalan universal seperti Hukum II Newton?
2. Mengapa nilai rasio Poisson pada material elastis linier isotropik dibatasi pada −1 < $\nu$ < 0,5?

## 11. Latihan Numerik

1. Gaya tekan hipotetis $F = -12\,000$ N bekerja pada luas $A = 3,0 \times 10^{-4}$ m². Hitung $\sigma$.
2. Batang sepanjang $L_0 = 2,0$ m memanjang sebesar $\Delta L = 0,001$ m. Hitung regangan normal $\varepsilon$.
3. Hitung modulus geser isotropik $G$ untuk bahan hipotetis dengan $E = 210$ GPa dan $\nu = 0,25$.

## 12. Jawaban dan Pembahasan

- **Konseptual 1:** Hukum Hooke adalah pendekatan linier hasil pengamatan eksperimental yang hanya berlaku untuk jenis bahan tertentu pada regangan kecil dan suhu tetap; banyak bahan (seperti karet pada regangan besar atau tanah) bersifat nonlinier sejak awal.
- **Konseptual 2:** Stabilitas elastis termodinamika mensyaratkan energi regangan positif untuk segala deformasi; modulus geser $G = E/[2(1+\nu)] > 0$ menuntut $\nu > -1$, dan modulus curah $K = E/[3(1-2\nu)] > 0$ menuntut $\nu < 0,5$.
- **Numerik 1:** $\sigma = -12\,000 / (3,0 \times 10^{-4}) = -4,0 \times 10^7$ Pa = −40 MPa (tekan).
- **Numerik 2:** $\varepsilon = 0,001 / 2,0 = 5,0 \times 10^{-4}$ (tak berdimensi).
- **Numerik 3:** $G = 210 / [2(1 + 0,25)] = 210 / 2,5 = 84$ GPa.

## 13. Batasan Penerapan

Semua parameter dalam modul ini adalah nilai ruang kelas hipotetis untuk ilustrasi proporsionalitas dan konsistensi dimensi. Modul ini **tidak** menghitung dimensi komponen struktur nyata, beban izin kerja, perkuatan bangunan, maupun ambang kegagalan infrastruktur aktual.

## 14. Kesimpulan

Tegangan dan regangan menyediakan kerangka kontinum yang konsisten secara dimensi dalam satuan SI untuk mendeskripsikan respons deformasi benda padat. Memahami bahwa elastisitas linier adalah aproksimasi terbatas menjaga pemisahan yang jelas antara ilmu mekanika dasar dan perancangan keselamatan teknik profesional.
