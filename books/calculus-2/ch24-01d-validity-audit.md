# Bab 24.1 D — Audit validitas: hipotesis, bukti, batas dan remedi

Sebuah pernyataan matematika tidak menjadi benar hanya karena terlihat mirip dengan rumus pada buku, atau karena cocok pada satu contoh. Kita menutup Calculus II dengan memeriksa kembali kondisi yang membuat setiap langkah sah. Audit ini adalah latihan intelektual bagi pembaca sekaligus daftar batas kejujuran akademik bagi penulis.

## CII24.07 — Peta keputusan dan validitas lintas bab

### 1. Bedakan lima jenis pernyataan

**Definisi** menetapkan makna. Misalnya, konvergensi barisan didefinisikan dengan kuantor epsilon–N. **Teorema** adalah klaim yang telah dibuktikan dari definisi dan hasil terdahulu. **Contoh** mengilustrasikan hasil, sedangkan **noncontoh** atau counterexample menyangkal generalisasi yang salah. **Model** memilih asumsi tentang objek atau fenomena. **Heuristik** memberi alasan plausibel, tetapi tidak cukup menjadi pembuktian.

Kata epistemologi berasal dari unsur Yunani *epistēmē* (pengetahuan) dan *logos* (kajian/penalaran). Pada konteks buku ini, pertanyaannya sederhana tetapi mendasar: "Atas dasar apa kita tahu langkah ini sah?"

### 2. Gerbang hipotesis per bab

| Bab | Pertanyaan sebelum menerapkan metode |
|---|---|
| CII01 | Adakah bound turunan untuk rumus galat quadrature? |
| CII02 | Apakah substitusi memetakan interval dengan benar, dan adakah cabang atau singularitas? |
| CII03 | Apakah integrasi parsial dilakukan pada interval yang memenuhi hipotesis? |
| CII04 | Apakah fungsi trigonometri/radikal berada pada cabang yang dipilih? |
| CII05 | Sudahkah pembagian polinomial dilakukan, dan faktor real yang digunakan memang irreducible? |
| CII06 | Apakah setiap ujung tak wajar ditangani sebagai limit independen? |
| CII07 | Apakah luas bertanda, volume, dan permukaan dibedakan? Adakah overlap? |
| CII08 | Apakah parameter regular saat rumus kelengkungan berlaku? |
| CII09 | Apakah kesimpulan memakai kelengkapan real, atau hanya dugaan dari beberapa suku? |
| CII10 | Apakah uji perbandingan berlaku untuk suku positif, dan apakah deret absolut/bersyarat dibedakan? |
| CII11 | Adakah hipotesis turunan dan sisa Taylor yang sungguh dapat dikontrol? |
| CII12 | Apakah konvergensi titik demi titik diganti seragam tanpa bukti? |
| CII13 | Apakah operasi deret dilakukan di interior disk/interval dan titik ujung diperiksa terpisah? |
| CII14 | Apakah pembuktian irasional/transendensi menjaga integer, divisibilitas, dan galat? |
| CII15 | Apakah konstruksi real hanya menggunakan objek yang sudah tersedia, tanpa sirkularitas? |
| CII16 | Apakah turunan total ada, rank lokal terpenuhi, Hessian dan kendala memang pada titik layak? |
| CII17 | Apakah Fubini atau perubahan koordinat sah pada daerah dan integran tersebut? |
| CII18 | Apakah chart regular dan orientasi normal konsisten; adakah multiplicity? |
| CII19 | Apakah limit/turunan diperiksa dari semua arah; apakah cabang kontinu benar-benar ada? |
| CII20 | Apakah deret formal, konvergen atau asimtotik dinyatakan dengan tepat? |
| CII21 | Apakah pembagian menghilangkan ekuilibrium; adakah interval singular atau solusi tak unik? |
| CII22 | Apakah matriks konstan; apakah blok Jordan diperhitungkan dalam stabilitas? |
| CII23 | Apakah kondisi periodik/adjoint/symplectic yang dipakai benar-benar terpenuhi? |
| CII24 | Apakah solusi alternatif membuktikan klaim sama dengan domain yang sama? |

### 3. Kasus-kasus yang sengaja diperiksa silang

**Integral parsial pecahan dan irreducibility.** Polinomial kuadratik real dengan diskriminan negatif irreducible, tetapi bentuk tingkat empat yang tidak memiliki akar real dapat terurai menjadi dua faktor kuadratik real. Contoh

```math
x^4+4=(x^2+2x+2)(x^2-2x+2).
```

Karena itu pemfaktoran dalam bilangan real bukan hanya pencarian akar real.

**Konvergensi seragam dan turunan.** Fungsi $f_n(x)=\sin(nx)/n$ menuju nol seragam pada garis real. Turunannya $\cos(nx)$ tidak menuju nol di origin (selalu satu). Jadi konvergensi seragam fungsi saja belum menjamin konvergensi turunan, sekalipun semua fungsi halus.

**Titik kritis dan minimum.** Untuk $f(x,y)=x^4-y^4$, Hessian origin adalah matriks nol, tetapi origin saddle. Ketiadaan nilai eigen negatif pada Hessian tidak cukup menyebut minimum bila Hessian hanya semidefinit.

**Spektrum dan stabilitas.** Matriks $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ memiliki nilai eigen nol. Namun $e^{tA}=I+tA$, sehingga tidak semua solusi terbatas. Blok Jordan adalah bagian esensial syarat stabilitas kontinu.

**Cauchy–Riemann dan total differentiability.** Pada CII19 telah dibuktikan fungsi dengan Cauchy–Riemann di satu titik tetapi tanpa turunan kompleks. Kondisi parsial tidak boleh ditafsirkan sebagai teorema kecukupan tanpa hipotesis turunan total real.

**Sistem Hamilton dan energi.** Untuk Hamiltonian bergantung waktu, $dH/dt=\partial H/\partial t$ sepanjang solusi. Invariansi simplektik dari sistem kanonis bukan pernyataan bahwa energi selalu konstan.

### 4. Koreksi dan batas sumber

Pembacaan buku sumber memerlukan pemeriksaan ulang, bukan penyalinan. Contoh spesifik yang telah dikoreksi dalam naskah ini adalah:

- R6 Ch13 hlm.301: keterwakilan fungsi halus oleh Taylor membutuhkan kontrol sisa; fungsi flat merupakan noncontoh.
- R6 Ch14 hlm.325: contoh integral ganda dengan faktor 61 dan integral $(27-1)/9$ menghasilkan $1586/9$, bukan $488/9$.
- R4 Ch29 hlm.597 dan 600: kesamaan himpunan dalam distributivitas memerlukan kedua inklusi, dan operasi supremum untuk bilangan bertanda negatif harus memperhatikan pembalikan urutan.
- R5b hlm.260: titik kritis tunggal tidak otomatis minimum global pada domain umum; cek batas, arah, dan konveksitas.
- R5b hlm.277–282: rumus metrik diperiksa ulang lewat Gram matrix; koreksi suku trigonometri dan suku silang.
- R5b hlm.288: operator $I^{-1}II$ self-adjoint dalam metrik $I$, belum tentu simetris Euclidean pada basis koordinat.
- R5b hlm.294–295: graph kuadratik lokal adalah aproksimasi orde dua dengan remainder, bukan identitas geometri tepat.
- R7 hlm.482–486: argumentasi distribusi prima bersifat motivasional/heuristik; mendiferensialkan ekuivalensi asimtotik tanpa hipotesis tambahan tidak sah.
- R3 Appendix hlm.307: contoh tetrahedron historis dikoreksi oleh sumber menjadi limit kubus untuk konstruksi khusus, bukan bukti umum permukaan fraktal.
- R3 Appendix hlm.321: sumbat dengan penampang segitiga dan volume $\pi$ tidak konveks jika konstruksinya persis seperti model koordinat; titik tengah membantahnya. Hull konveks untuk syarat memuat dasar disk dan rusuk atas telah dihitung terpisah.

Pernyataan yang belum dibuktikan di dalam cakupan buku ditandai sebagaimana adanya: misalnya teorema distribusi prima, identitas produk sinus yang sumber tangguhkan pembuktiannya, teorema isoperimetrik umum, optimalitas geometri Prince Rupert, dan hasil klasik Kakeya. Kita tidak mengubah pelaporan historis menjadi klaim keadaan riset hari ini.

### 5. Remedi per keluarga

Jika salah memilih metode integral, ulangi CII02–06 dan gunakan dua penyelesaian untuk satu objek sederhana. Jika salah membedakan luas dan tanda, ulangi CII07 dan CII17 dengan gambar domain. Jika gagal membuktikan konvergensi, kembali ke kelengkapan Basic Math/Calculus I, CII09–13, dan tuliskan kuantor secara lengkap. Jika tidak percaya pada konstruksi real, baca kembali CII15 dan larang penggunaan bilangan real sebelum dibangun.

Jika kalkulus multivariabel terasa seperti manipulasi matriks, kembali ke Linear Algebra, CII16–18 dan tafsirkan turunan sebagai peta linear. Jika analisis kompleks membingungkan, mulai dari dua koordinat real dan uji semua arah. Jika kesetimbangan sistem tidak dipahami, ulangi konsep eigen, Jordan, eksponensial matriks, dan bedakan stabilitas lokal dengan limit waktu.

## Uji audit

**1.** Klaim: karena $f$ ganjil, $\int_{-a}^a f=0$ selalu. Perbaiki.

**2.** Klaim: jika rasio pada uji deret menuju satu, deret divergen. Berikan dua noncontoh yang berbeda perilaku.

**3.** Klaim: fungsi dengan semua turunan ada pasti sama dengan Taylor di origin. Berikan noncontoh.

**4.** Klaim: Hessian positif semidefinit di suatu titik kritis memastikan minimum lokal. Berikan noncontoh.

**5.** Klaim: setiap parametrisasi permukaan yang kehilangan rank membuktikan permukaan itu singular. Perbaiki.

**6.** Klaim: invers lokal yang dijamin IFT otomatis invers global. Berikan noncontoh.

**7.** Klaim: dua bilangan akar kubik boleh dipilih secara terpisah dalam Cardano. Sebutkan syarat pasangan.

**8.** Klaim: jika eigenvalue matriks semuanya memiliki bagian real nol, setiap solusi waktu kontinu terbatas. Berikan koreksi.

**9.** Klaim: rumus $e^{\int A(t)dt}$ selalu menyelesaikan sistem koefisien berubah. Sebutkan kesulitan.

**10.** Klaim: Hamiltonian bergantung waktu selalu mempertahankan energi. Perbaiki.

**11.** Klaim: jika dua deret divergen mempunyai selisih suku yang konvergen, maka selisih kedua jumlah biasa terdefinisi. Perbaiki.

**12.** Klaim: jika suatu bentuk besar tercapai di dalam kubus, maka bentuk itu maksimum. Apa bukti tambahan diperlukan?

## Pembahasan audit

**1.** Kesimpulan sah bila integral biasa ada pada interval simetris. Untuk improper, kedua bagian harus konvergen sendiri, atau sebut secara terpisah nilai utama. $f=1/x$ menyangkal klaim umum.

**2.** $\sum 1/n$ dan $\sum1/n^2$ sama-sama punya limit rasio satu, tetapi yang pertama divergen dan yang kedua konvergen. Uji rasio tidak konklusif pada batas satu.

**3.** Fungsi $e^{-1/x^2}$ untuk $x\ne0$ dengan nilai nol di origin mempunyai deret Taylor nol, bukan fungsi nol pada lingkungan origin.

**4.** $f(x,y)=x^4-y^4$ mempunyai Hessian nol di origin, tetapi berubah tanda.

**5.** Kegagalan rank bisa berasal dari chart yang buruk, misalnya koordinat bola di kutub atau parametrik bidang $(u^2,v,0)$ pada $u=0$. Cari chart reguler lain sebelum menyimpulkan permukaan singular.

**6.** Fungsi $(x,y)\mapsto(e^x\cos y,e^x\sin y)$ mempunyai determinant Jacobian positif, tetapi periodik dalam $y$ sehingga tidak injektif global.

**7.** Pada kubik $t^3+pt+q=0$, pilihan akar kubik $u,v$ harus memenuhi $uv=-p/3$ dan $u^3+v^3=-q$. Untuk kasus degenerat, tangani akar nol terpisah.

**8.** Semua blok Jordan pada garis imajiner harus berukuran satu agar semua solusi terbatas. Blok dengan nilai eigen nol berukuran dua menghasilkan faktor $t$.

**9.** Untuk matriks berubah waktu, $A(t)$ dapat tidak komutatif dengan integral koefisien atau dengan $A(s)$. Turunan eksponensial tidak mengikuti aturan skalar sederhana. Jika semua koefisien komutatif berpasangan dalam kondisi yang sesuai, formula dapat dibuktikan; jika tidak, gunakan matriks fundamental.

**10.** $dH/dt=\partial H/\partial t$. Untuk sistem otonom, bagian ini nol. Hamiltonian time-dependent dapat tidak mempertahankan energi.

**11.** Limit selisih parsial tertentu bisa ada meskipun masing-masing limit tidak berhingga. Ia harus dihitung sebagai limit tersendiri, bukan pengurangan dua jumlah biasa yang tidak ada.

**12.** Diperlukan ketaksamaan batas atas bagi setiap bentuk yang layak, dan contoh yang mencapai batas tersebut. Konstruksi sendiri hanya memberi batas bawah nilai optimum.

## Gerbang akhir dan sumber

Audit ini mengikuti CII01–24 dan domain prasyarat. Setiap klaim sumber diperiksa ke definisi, metode, bukti, keluarga latihan dan batas penggunaan. Buku yang telah mempunyai naskah lengkap secara ledger berarti unit-unit yang direncanakan mempunyai bukti manuskrip; itu bukan jaminan bahwa pembaca telah menguasai semuanya atau setiap typo matematis mustahil tersisa. Evaluasi akhir berikutnya memeriksa kemampuan pembaca secara mandiri.

Rujukan: Zegarelli Ch1–17 hlm.11–352; Spivak Ch16–17 dan Ch19–30 hlm.324–338 serta 363–606; Thompson–Gardner bagian integral, ODE dan Appendix; Korman §§6.1–7.6 hlm.192–296; Courant–Robbins VIII Supplement hlm.462–486. Kredit rinci per unit disediakan dalam ledger dan register sumber.
