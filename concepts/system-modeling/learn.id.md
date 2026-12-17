# Pemodelan Sistem (System Modeling)

- **ID Konsep:** `engineering.fundamentals.system-modeling`
- **Versi:** `0.1.0`
- **Tingkat Validasi:** `L0` (Draf edukasi; menunggu peninjauan ilmiah manusia)

## 1. Tujuan Pembelajaran

1. Mendefinisikan sistem, batas sistem, masukan (input), keluaran (output), variabel keadaan (state), parameter, kondisi awal, dan kondisi batas.
2. Mengklasifikasikan model statis vs dinamis, linier vs nonlinier, deterministik vs stokastik, serta waktu-kontinu vs waktu-diskrit.
3. Menyusun dan menyelesaikan model aljabar sederhana, persamaan diferensial biasa (PDB) linier orde satu, serta persamaan beda ruang keadaan skalar.
4. Mengevaluasi konsistensi dimensi, sensitivitas parameter lokal, kestabilan diskretisasi numerik, serta perbedaan mendasar antara verifikasi matematis dan validasi empiris.

## 2. Penjelasan Intuitif

Peta jalan yang baik tidak menampilkan setiap batu kerikil di trotoar; ia hanya menampilkan jalan, persimpangan, dan skala jarak agar kita bisa bernavigasi. Demikian pula, **model sistem** adalah abstraksi matematis terarah yang menghubungkan masukan dan keadaan tersimpan di dalam suatu batas sistem dengan keluaran yang ingin kita pahami.

## 3. Definisi Istilah Teknik

- **Sistem dan Batas:** Kumpulan komponen saling berinteraksi yang dipisahkan dari lingkungan oleh batas konseptual yang jelas.
- **Masukan ($u$) dan Keluaran ($y$):** Sinyal penggerak dari luar yang masuk ke batas ($u$) dan respons yang diamati keluar dari batas ($y$).
- **Variabel Keadaan ($x$):** Variabel "memori" minimum di dalam sistem yang nilainya saat ini bersama masukan masa depan menentukan evolusi sistem selanjutnya.
- **Parameter ($k, \tau, a, b$):** Konstanta ciri sistem yang tetap selama satu skenario simulasi.
- **Kondisi Awal vs Kondisi Batas:** *Kondisi awal* menetapkan keadaan pada waktu awal $t = 0$ ($x_0$); *kondisi batas* menetapkan nilai di tepi ruang pada sistem terdistribusi.

## 4. Dasar Matematika dan Fisika

Model dibedakan menjadi empat pasangan kategori: (1) **statis** (tanpa memori, aljabar) vs **dinamis** (punya memori, diferensial/beda); (2) **linier** (memenuhi superposisi) vs **nonlinier**; (3) **deterministik** (tanpa unsur acak) vs **stokastik** (memuat ketidakpastian acak); (4) **waktu-kontinu** (PDB) vs **waktu-diskrit** (persamaan beda). *Catatan lokal PDB:* Karena turunan $e^{-t/\tau}$ adalah $-\frac{1}{\tau}e^{-t/\tau}$, fungsi $x(t) = ku + (x_0 - ku)e^{-t/\tau}$ memenuhi $\tau\frac{dx}{dt} + x = ku$ tepat untuk masukan konstan $u$.

## 5. Penjelasan Persamaan

1. **Model Statis Afin/Linier:** $y = ku + b$ (linier murni hanya jika $b = 0$).
2. **Ruang Keadaan Waktu-Diskrit Skalar:**
   $$x_{k+1} = a x_k + b u_k, \qquad y_k = c x_k + d u_k$$
3. **Model Dinamis Orde Satu Waktu-Kontinu dan Euler Maju:**
   $$\tau\frac{dx}{dt} + x = ku \implies x(t) = ku + (x_0 - ku)e^{-t/\tau}$$
   Diskretisasi Euler maju: $x_{n+1} = (1 - \Delta t/\tau)x_n + (\Delta t/\tau)(ku)$ (stabil numerik hanya jika $0 < \Delta t < 2\tau$).
4. **Sensitivitas Parameter Lokal Ternormalisasi:**
   $$S_p^y = \frac{\Delta y / y_0}{\Delta p / p_0}$$

## 6. Penjelasan Satuan SI

Konsistensi dimensi wajib dipenuhi di setiap suku penjumlahan. Pada PDB orde satu, konstanta waktu $\tau$ bersatuan sekon (s) sehingga rasio $t/\tau$ dan $\Delta t/\tau$ tak berdimensi (1). Koefisien $a$ dan sensitivitas ternormalisasi $S_p^y$ tak berdimensi (1), sementara penguatan $k$ memiliki satuan [keluaran]/[masukan].

## 7. Analogi yang Relevan

Perbedaan **verifikasi** dan **validasi** ibarat menghitung anggaran belanja dengan kalkulator. *Verifikasi* memastikan tombol kalkulator bekerja benar dan tidak ada salah ketik rumus ("menyelesaikan persamaan dengan benar"). *Validasi* memastikan daftar harga di rumus memang cocok dengan harga nyata di toko ("menyelesaikan persamaan yang benar"). Kode yang lulus semua uji matematis tetap bisa salah memprediksi dunia nyata bila asumsi fisiknya keliru.

## 8. Contoh Perhitungan Langkah demi Langkah

**Soal:** Simulasikan model diskrit $x_{k+1} = 0,5 x_k + 0,5 u_k$, $y_k = 2,0 x_k$ dari $x_0 = 0$ untuk masukan $u = [1,0;\; 1,0;\; 1,0]$.

- **Langkah $k = 0$:** $y_0 = 2,0(0) = 0$; $x_1 = 0,5(0) + 0,5(1,0) = 0,5$.
- **Langkah $k = 1$:** $y_1 = 2,0(0,5) = 1,0$; $x_2 = 0,5(0,5) + 0,5(1,0) = 0,75$.
- **Langkah $k = 2$:** $y_2 = 2,0(0,75) = 1,5$; $x_3 = 0,5(0,75) + 0,5(1,0) = 0,875$.
- **Hasil:** Barisan keadaan [0; 0,5; 0,75; 0,875] dan keluaran [0; 1,0; 1,5] yang konvergen menuju titik setimbang $x^* = bu/(1 - a) = 1,0$.

## 9. Kesalahan Pemahaman Umum

1. **Menyamakan verifikasi kode dengan validasi dunia nyata:** Lulus uji analitik tidak otomatis berarti model cocok dengan sistem fisik nyata.
2. **Menganggap metode Euler selalu stabil untuk sistem kontinu yang stabil:** Jika $\Delta t \ge 2\tau$, simulasi Euler justru meledak secara numerik.
3. **Mencampuradukkan kondisi awal dengan parameter:** $x_0$ adalah nilai awal lintasan, sedangkan $\tau$ dan $k$ menentukan sifat struktural sistem.
4. **Menganggap model linier berlaku di semua rentang:** Sebagian besar sistem nyata menjadi nonlinier saat menyimpang jauh dari titik operasi.

## 10. Latihan Konseptual

1. Jelaskan perbedaan antara "menyelesaikan persamaan dengan benar" (verifikasi) dan "menyelesaikan persamaan yang benar" (validasi).
2. Mengapa sebuah model kontinu stabil $\tau\dot{x} + x = 0$ dapat menghasilkan osilasi yang membesar jika disimulasikan dengan metode Euler maju berlangkah $\Delta t = 2,5\tau$?

## 11. Latihan Numerik

1. Untuk $\tau = 2,0$ s, $k = 10,0$, $u = 1,0$, $x_0 = 0$, hitung nilai eksak $x(2,0)$ dan bandingkan dengan 2 langkah Euler maju memakai $\Delta t = 1,0$ s.
2. Jika keluaran dasar $y_0 = 20,0$ berubah menjadi 22,0 saat parameter $p_0 = 4,0$ diubah ke 4,4, hitung sensitivitas absolut dan sensitivitas ternormalisasi $S_p^y$.
3. Hitung galat maksimum, MAE, dan RMSE antara prediksi [1,0; 2,0; 5,0] dan referensi [1,0; 3,0; 2,0].

## 12. Jawaban dan Pembahasan

- **Konseptual 1:** Verifikasi memeriksa kebenaran matematis/komputasi terhadap model yang dipilih; validasi membandingkan prediksi model dengan data eksperimen independen beserta ketidakpastiannya.
- **Konseptual 2:** Faktor amplifikasi tiap langkah adalah $(1 - \Delta t/\tau) = 1 - 2,5 = -1,5$. Karena $|-1,5| > 1$, magnitudo keadaan membesar 1,5 kali lipat dan berganti tanda di setiap langkah.
- **Numerik 1:** Eksak $x(2) = 10(1 - e^{-1}) \approx 6,3212$; Euler ($\alpha = 0,5$): $x_1 = 5,0$, $x_2 = 7,5$.
- **Numerik 2:** Sensitivitas absolut = (22 − 20)/(4,4 − 4,0) = 5,0; sensitivitas ternormalisasi = (2/20)/(0,4/4,0) = 1,0.
- **Numerik 3:** Galat absolut [0, 1, 3] menghasilkan maks = 3,0, MAE = 4/3 ≈ 1,3333, RMSE = $\sqrt{(0+1+9)/3} = \sqrt{10/3} \approx 1,8257$.

## 13. Batasan Penerapan

Modul ini hanya mencakup model deterministik skalar abstrak ruang kelas. Model ini **tidak** dirancang untuk digital twin operasional infrastruktur kritis, pengendali mesin otonom, maupun perangkat lunak rekayasa kritis keselamatan.

## 14. Kesimpulan

Pemodelan sistem menyatukan definisi batas, ruang keadaan, konsistensi dimensi, sensitivitas parameter, serta disiplin verifikasi dan validasi. Struktur matematis ini menjadi landasan langsung bagi perumusan masalah optimasi teknik.
