# Termodinamika (Thermodynamics)

- **ID Konsep:** `engineering.fundamentals.thermodynamics`
- **Versi:** `0.1.0`
- **Tingkat Validasi:** `L0` (Draf edukasi; menunggu peninjauan ilmiah manusia)

## 1. Tujuan Pembelajaran

1. Mengklasifikasikan sistem terbuka, tertutup, dan terisolasi serta membedakan sifat intensif dari sifat ekstensif.
2. Membedakan suhu, perpindahan kalor, dan energi dalam, serta menerapkan konversi tepat kelvin–Celsius sesuai SI.
3. Menyusun neraca energi sistem tertutup memakai Hukum I Termodinamika dengan konvensi tanda yang dinyatakan jelas ($\Delta U = Q - W$).
4. Menjelaskan Hukum Ke-0 dan Hukum II Termodinamika, entropi sebagai ukuran penyebaran energi pada keadaan mikro, proses reversibel vs ireversibel, model gas ideal, dan batas efisiensi Carnot.

## 2. Penjelasan Intuitif

Saat sebuah benda meluncur di lantai kasar hingga berhenti, energi kinetiknya tampak hilang—padahal berubah menjadi kenaikan energi mikroskopik (energi dalam) di benda dan lantai. Termodinamika adalah ilmu makroskopik yang melacak **kekekalan total energi** sekaligus **arah alami proses** (mengapa kalor mengalir spontan dari benda panas ke dingin, bukan sebaliknya).

## 3. Definisi Istilah Teknik

- **Sistem, Lingkungan, dan Batas:** *Sistem* adalah ruang/materi yang dianalisis, *lingkungan* adalah segala sesuatu di luarnya, dipisahkan oleh *batas*.
  - *Sistem tertutup:* Massa tetap; energi (kalor dan kerja) dapat melintasi batas.
  - *Sistem terbuka:* Massa maupun energi dapat keluar-masuk batas.
  - *Sistem terisolasi:* Tidak ada massa maupun energi yang melintasi batas.
- **Sifat Intensif vs Ekstensif:** Sifat *intensif* ($T, P$) tidak bergantung ukuran sistem; sifat *ekstensif* ($m, V, U, S$) sebanding dengan ukuran/massa sistem.
- **Suhu ($T$), Energi Dalam ($U$), dan Kalor ($Q$):** *Suhu* adalah sifat keadaan intensif penentu kesetimbangan termal; *energi dalam* adalah energi mikroskopik yang tersimpan di dalam sistem; *kalor* ($Q$) dan *kerja* ($W$) adalah energi dalam proses perpindahan melintasi batas (fungsi lintasan), bukan zat yang tersimpan di dalam benda.

## 4. Dasar Matematika dan Fisika

Modul ini menetapkan konvensi tanda sistem tertutup secara konsisten:
- $Q > 0$: kalor **masuk** ke sistem ($Q < 0$: kalor keluar).
- $W > 0$: kerja dilakukan **oleh** sistem terhadap lingkungan ($W < 0$: kerja dilakukan *pada* sistem).

Hukum Ke-0 mendefinisikan kesetimbangan termal sebagai dasar pengukuran suhu. Hukum I menyatakan kekekalan energi ($\Delta U = Q - W$ untuk sistem tertutup diam). Hukum II memperkenalkan fungsi keadaan **entropi ($S$)** yang menuntut $\Delta S_{\text{semesta}} = \Delta S_{\text{sis}} + \Delta S_{\text{lingk}} \ge 0$.

## 5. Penjelasan Persamaan

1. **Konversi Suhu SI Eksak:** $t/^\circ\text{C} = T/\text{K} - 273{,}15$ (sehingga $T = t + 273{,}15$).
2. **Hukum I Sistem Tertutup Diam:** $\Delta U = Q - W$.
3. **Kalor Sensibel dan Kerja Batas Isobarik Ideal:** $Q = m c \Delta T$ dan $W_{\text{isobarik}} = P\Delta V$.
4. **Persamaan Keadaan Gas Ideal:** $PV = nRT$ dengan konstanta gas molar eksak CODATA 2022 $R = N_A k = 8,31446261815324$ J/(mol·K).
5. **Perubahan Entropi dan Batas Efisiensi Carnot:**
   $$\Delta S = \int_{\text{rev}} \frac{\delta Q}{T}, \qquad \Delta S_{c=\text{konst}} = m c \ln\!\left(\frac{T_2}{T_1}\right), \qquad \eta_{\text{Carnot}} = 1 - \frac{T_C}{T_H}$$

## 6. Penjelasan Satuan SI

Suhu termodinamika wajib dinyatakan dalam kelvin (K) pada persamaan gas ideal, entropi, dan Carnot. Energi, kalor, dan kerja bersatuan joule (J); entropi bersatuan J/K; kalor jenis J/(kg·K); tekanan dalam pascal (Pa); volume m³; jumlah zat mol; efisiensi tak berdimensi (1).

## 7. Analogi yang Relevan

Bayangkan energi dalam ($U$) seperti saldo rekening bank, kalor masuk ($Q$) seperti setoran, dan kerja keluar ($W$) seperti penarikan: perubahan saldo sama dengan setoran dikurangi penarikan ($\Delta U = Q - W$). Adapun entropi sebaiknya **tidak** disederhanakan semata-mata sebagai "kamar berantakan", melainkan dipahami sebagai **ukuran seberapa tersebar energi termal ke keadaan-keadaan mikro yang tersedia** pada suhu tertentu.

## 8. Contoh Perhitungan Langkah demi Langkah

**Soal:** Sebuah sistem tertutup abstrak menyerap kalor $Q = +500$ J dan melakukan kerja ekspansi $W = +200$ J. Secara terpisah, hitung tekanan gas ideal $n = 1,0$ mol pada $T = 300,0$ K dalam volume $V = 0,025$ m³.

- **Bagian 1 (Hukum I):** $\Delta U = Q - W = 500 - 200 = +300$ J. Energi dalam sistem meningkat 300 J.
- **Bagian 2 (Gas Ideal):**
  $$P = \frac{nRT}{V} = \frac{1{,}0 \times 8{,}31446261815324 \times 300{,}0}{0{,}025} \approx 99\,773{,}55\text{ Pa}$$

## 9. Kesalahan Pemahaman Umum

1. **Menggunakan derajat Celsius di rumus Carnot atau $PV = nRT$:** Wajib konversi ke kelvin terlebih dahulu.
2. **Menyebut "benda memiliki kalor":** Benda menyimpan *energi dalam* ($U$); kalor ($Q$) hanya ada saat energi berpindah melintasi batas karena beda suhu.
3. **Menyamakan entropi sekadar dengan "kekacauan":** Analogi kekacauan sering menyesatkan; definisi ilmiah yang akurat menekankan penyebaran energi pada keadaan mikro terakses.
4. **Mengira $\Delta S_{\text{sistem}} < 0$ melanggar Hukum II:** Entropi suatu sistem boleh turun (misalnya saat didinginkan) asalkan entropi lingkungan naik lebih besar sehingga $\Delta S_{\text{semesta}} \ge 0$.

## 10. Latihan Konseptual

1. Mengapa proses kompresi adiabatik ($Q = 0$) pada sistem tertutup justru meningkatkan energi dalam ($\Delta U > 0$)?
2. Mengapa batas efisiensi Carnot $1 - T_C/T_H$ tidak mungkin mencapai 100% pada kondisi praktis?

## 11. Latihan Numerik

1. Konversikan suhu $t = 25,0$ °C ke kelvin.
2. Massa abstrak $m = 2,0$ kg dengan kalor jenis konstan $c = 4\,180$ J/(kg·K) mengalami kenaikan suhu $\Delta T = 10,0$ K. Hitung $Q$.
3. Hitung perubahan entropi zat tak termampatkan ($m = 1,0$ kg, $c = 1\,000$ J/(kg·K)) saat suhu naik dari 300 K ke 600 K.

## 12. Jawaban dan Pembahasan

- **Konseptual 1:** Karena kerja dilakukan *pada* sistem, maka $W < 0$. Dengan $Q = 0$, diperoleh $\Delta U = 0 - W = -W > 0$.
- **Konseptual 2:** Efisiensi 100% menuntut $T_C = 0$ K (nol mutlak yang tidak dapat dicapai secara fisis) atau $T_H \to \infty$, ditambah lagi seluruh proses nyata bersifat ireversibel sehingga $\eta_{\text{aktual}} < \eta_{\text{Carnot}}$.
- **Numerik 1:** $T = 25,0 + 273,15 = 298,15$ K.
- **Numerik 2:** $Q = 2,0 \times 4\,180 \times 10,0 = 83\,600$ J.
- **Numerik 3:** $\Delta S = 1,0 \times 1\,000 \times \ln(600/300) = 1\,000\ln(2) \approx 693,147$ J/K.

## 13. Batasan Penerapan

Modul ini menggunakan contoh keadaan abstrak ruang kelas dengan kalor jenis konstan dan model gas ideal. Materi ini **bukan** panduan perancangan bejana tekan, sistem pembakaran, pemanasan berbahaya, konstruksi mesin, atau spesifikasi peralatan termal operasional.

## 14. Kesimpulan

Termodinamika memadukan neraca energi ($\Delta U = Q - W$) dengan prinsip arah dan penyebaran energi ($\Delta S_{\text{semesta}} \ge 0$) dalam satuan SI mutlak. Konsistensi konvensi tanda dan pemahaman batas model ideal merupakan kunci analisis sistem energi secara ilmiah.
