# Dinamika (Dynamics)

- **ID Konsep:** `engineering.fundamentals.dynamics`
- **Versi:** `0.1.0`
- **Tingkat Validasi:** `L0` (Draf edukasi; menunggu peninjauan ilmiah manusia)

## 1. Tujuan Pembelajaran

1. Membedakan kinematika (geometri gerak) dari kinetika (hubungan gaya, massa, momentum, dan energi).
2. Menurunkan dan menerapkan persamaan gerak percepatan konstan 1D, 2D, serta gerak sudut sumbu tetap.
3. Menerapkan Hukum II Newton, teorema impuls-momentum, usaha-energi, serta konservasi energi mekanik sesuai syarat keberlakuannya.
4. Memahami batas mekanika klasik Newton serta galat diskretisasi numerik metode Euler eksplisit.

## 2. Penjelasan Intuitif

Jika statika mempelajari sistem yang seimbang tanpa percepatan, dinamika mempelajari **bagaimana dan mengapa gerak berubah terhadap waktu**. Saat gaya total pada partikel tidak nol, kecepatannya berubah. Kita dapat menganalisis perubahan tersebut dari tiga sudut pandang yang saling melengkapi: seketika melalui gaya dan percepatan ($F = ma$), terhadap selang waktu melalui impuls dan momentum, atau terhadap perpindahan ruang melalui usaha dan energi.

## 3. Definisi Istilah Teknik

- **Kinematika:** Cabang dinamika yang menggambarkan posisi, perpindahan, kecepatan, dan percepatan tanpa meninjau penyebab gayanya.
- **Kinetika:** Cabang dinamika yang menghubungkan gerak dengan gaya, massa (inersia), momentum, dan energi.
- **Inersia dan Massa ($m$):** Ukuran kecenderungan benda mempertahankan keadaan geraknya.
- **Momentum Linier ($\mathbf{p}$) dan Impuls ($\mathbf{J}$):** $\mathbf{p} = m\mathbf{v}$ menyatakan kuantitas gerak, sedangkan $\mathbf{J} = \int \mathbf{F}\,dt$ adalah akumulasi gaya selama selang waktu.
- **Usaha ($W$), Energi Kinetik ($K$), dan Energi Potensial ($U_g$):** Usaha adalah transfer energi mekanik akibat gaya sepanjang perpindahan; $K = \frac{1}{2}mv^2$ adalah energi gerak translasi; $U_g = mgh$ adalah energi potensial gravitasi medan seragam.

## 4. Dasar Matematika dan Fisika

Kecepatan dan percepatan didefinisikan sebagai turunan waktu $\mathbf{v} = d\mathbf{r}/dt$ dan $\mathbf{a} = d\mathbf{v}/dt$ pada **kerangka acuan inersial**. Untuk percepatan konstan, integrasi langsung menghasilkan persamaan kuadratik posisi terhadap waktu. Pada gerak 2D, komponen sumbu $x$ dan $y$ saling bebas secara matematis.

## 5. Penjelasan Persamaan

1. **Kinematika Percepatan Konstan 1D:**
   $$v(t) = v_0 + at, \qquad x(t) = x_0 + v_0 t + \frac{1}{2}at^2, \qquad v^2 = v_0^2 + 2a(x - x_0)$$
2. **Hukum II Newton dan Impuls-Momentum:**
   $$\sum \mathbf{F} = m\mathbf{a} = \frac{d\mathbf{p}}{dt}, \qquad \mathbf{J} = \mathbf{p}_2 - \mathbf{p}_1$$
   Momentum linier kekal ($\mathbf{p}_2 = \mathbf{p}_1$) hanya jika impuls eksternal neto sama dengan nol.
3. **Teorema Usaha-Energi dan Konservasi Energi Mekanik:**
   $$W_{\text{net}} = \Delta K, \qquad K_1 + U_1 + W_{nc} = K_2 + U_2$$
   Energi mekanik total $E = K + U$ kekal hanya apabila usaha gaya non-konservatif $W_{nc} = 0$.
4. **Kinematika Sudut Sumbu Tetap ($\alpha$ konstan):**
   $$\omega(t) = \omega_0 + \alpha t, \qquad \theta(t) = \theta_0 + \omega_0 t + \frac{1}{2}\alpha t^2$$
5. **Diskretisasi Euler Eksplisit:**
   $$x_{k+1} = x_k + v_k \Delta t, \qquad v_{k+1} = v_k + a_k \Delta t$$

## 6. Penjelasan Satuan SI

Posisi dalam meter (m), waktu dalam sekon (s), kecepatan m/s, percepatan m/s², gaya dalam newton (N), momentum kg·m/s yang setara dimensi dengan impuls N·s, usaha dan energi dalam joule (J = N·m), sudut rad, kecepatan sudut rad/s, dan percepatan sudut rad/s². Nilai standar percepatan gravitasi konvensional CODATA 2022 adalah $g_n = 9,80665$ m/s².

## 7. Analogi yang Relevan

Perbedaan metode analitik eksak dan metode Euler eksplisit ibarat menaksir jarak tempuh dengan melihat speedometer hanya di awal tiap menit lalu menganggap kecepatannya konstan selama semenit penuh. Jika kendaraan terus dipercepat, taksiran Euler akan selalu tertinggal di bawah jarak sebenarnya; semakin kecil selang $\Delta t$, semakin kecil pula galat penaksirannya.

## 8. Contoh Perhitungan Langkah demi Langkah

**Soal:** Sebuah partikel abstrak bermassa $m = 2,5$ kg bergerak di sumbu $x$ dengan $v_1 = 4,0$ m/s. Gaya konstan $F = 10,0$ N bekerja selama $\Delta t = 1,5$ s. Hitung impuls, momentum akhir, dan kecepatan akhir.

- **Langkah 1 (Impuls):** $J = F\Delta t = 10,0 \times 1,5 = 15,0$ N·s.
- **Langkah 2 (Momentum Awal):** $p_1 = m v_1 = 2,5 \times 4,0 = 10,0$ kg·m/s.
- **Langkah 3 (Momentum Akhir):** $p_2 = p_1 + J = 10,0 + 15,0 = 25,0$ kg·m/s.
- **Langkah 4 (Kecepatan Akhir):** $v_2 = p_2 / m = 25,0 / 2,5 = 10,0$ m/s.
- **Pemeriksaan Silang ($F=ma$):** $a = 10,0/2,5 = 4,0$ m/s² sehingga $v_2 = 4,0 + 4,0(1,5) = 10,0$ m/s. Cocok persis.

## 9. Kesalahan Pemahaman Umum

1. **Memakai $x = x_0 + v_0 t + \frac{1}{2}at^2$ saat percepatan berubah:** Rumus ini hanya sah jika $a$ konstan.
2. **Menganggap energi mekanik selalu kekal:** Gesekan dan hambatan fluida mengubah energi mekanik menjadi energi termal sehingga $E = K + U$ berkurang.
3. **Mengabaikan tanda negatif usaha:** Gaya yang berlawanan arah dengan perpindahan melakukan usaha negatif dan mengurangi energi kinetik partikel.
4. **Mengira simulasi numerik selalu tepat:** Langkah waktu $\Delta t$ yang terlalu besar menimbulkan galat pemotongan $O(\Delta t)$ yang signifikan.

## 10. Latihan Konseptual

1. Kapan prinsip kekekalan energi mekanik *tidak* boleh diterapkan secara langsung tanpa suku tambahan $W_{nc}$?
2. Jika sebuah gaya konstan selalu tegak lurus terhadap vektor perpindahan partikel, berapakah usaha yang dilakukan gaya tersebut dan bagaimana pengaruhnya terhadap laju partikel?

## 11. Latihan Numerik

1. Partikel 1D mulai dari $x_0 = 5,0$ m, $v_0 = 2,0$ m/s dengan $a = 3,0$ m/s² selama $t = 4,0$ s. Hitung $x(4)$ dan $v(4)$.
2. Benda berotasi pada sumbu tetap dari $\theta_0 = 0,5$ rad, $\omega_0 = 2,0$ rad/s, $\alpha = 4,0$ rad/s² selama $t = 3,0$ s. Hitung $\theta(3)$ dan $\omega(3)$.
3. Untuk $x_0 = 0$, $v_0 = 0$, $a = 2,0$ m/s², bandingkan posisi Euler eksplisit dengan posisi eksak setelah $N = 4$ langkah dengan $\Delta t = 0,5$ s.

## 12. Jawaban dan Pembahasan

- **Konseptual 1:** Ketika terdapat gaya non-konservatif seperti gesekan kering, hambatan udara, atau tumbukan tak lenting ($W_{nc} \neq 0$).
- **Konseptual 2:** $W = \mathbf{F}\cdot\Delta\mathbf{r} = 0$ J, sehingga tidak mengubah energi kinetik maupun laju partikel (hanya mengubah arah kecepatan).
- **Numerik 1:** $\Delta x = 2(4) + 0,5(3)(16) = 32,0$ m sehingga $x = 37,0$ m; $v = 2 + 3(4) = 14,0$ m/s.
- **Numerik 2:** $\theta = 0,5 + 2(3) + 0,5(4)(9) = 24,5$ rad; $\omega = 2 + 4(3) = 14,0$ rad/s.
- **Numerik 3:** Euler menghasilkan $v_k = 0, 1, 2, 3$ m/s sehingga $x_{\text{Euler}} = 0,5(0+1+2+3) = 3,0$ m, sedangkan $x_{\text{eksak}} = 0,5(2)(2^2) = 4,0$ m (galat absolut 1,0 m).

## 13. Batasan Penerapan

Model dinamika ruang kelas ini mengasumsikan kecepatan non-relativistik ($v \ll c$), skala makroskopik non-kuantum, kerangka inersial, dan pengabaian hambatan kompleks. Modul ini **tidak** ditujukan untuk perancangan kendaraan operasional, balistik, mesin industri, atau sistem kendali kritis keselamatan.

## 14. Kesimpulan

Dinamika menghubungkan kinematika gerak dengan hukum gaya, momentum, dan energi dalam satuan SI koheren. Memahami syarat berlakunya hukum kekekalan serta galat diskretisasi numerik merupakan fondasi langsung menuju pemodelan sistem teknik.
