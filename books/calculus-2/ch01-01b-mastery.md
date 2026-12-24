# CII 1.1 B — Gerbang kesiapan dan evaluasi kuadratur

Calculus II tidak dimulai dengan menghafal lebih banyak antiturunan. Kita perlu dapat memperkirakan hasil integral, menyatakan batas galat dan menentukan kapan sebuah rumus tidak sah. Evaluasi ini juga membantu Anda menemukan bagian Calculus I yang perlu diulang tanpa mengulang seluruh buku.

## 1. Peta kesiapan

Sumber R6 Bab 1–4 mengulang sebagian besar Precalculus dan Calculus I. Materi berikut telah dibangun sebelumnya.

| Keterampilan prasyarat | Hal yang harus sanggup dijelaskan | Kembali ke |
|---|---|---|
| Polinomial, pecahan, pangkat dan akar | Domain dan aljabar yang tidak mengubah kesamaan | Basic Math, Precalculus |
| Trigonometri, logaritma dan eksponensial | Identitas dengan domain dan radian | Precalculus |
| Limit dan bentuk tak tentu | Hipotesis L’Hôpital, satu sisi, basis positif untuk bentuk pangkat | Calculus I Bab 2 dan 7 |
| Turunan dan aturan rantai | Turunan fungsi komposisi dan inverse | Calculus I Bab 4–6 |
| Integral tentu dan partisi | Mesh menuju nol, kontinuitas atau Riemann-integrability | Calculus I Bab 9 |
| FTC dan antiturunan | Antiturunan per interval, batas dan konstanta | Calculus I Bab 10 |
| Signed area, kerja dan posisi | Bedakan akumulasi bertanda dan ukuran geometris | Calculus I Bab 11 |

Kuadratur, aturan trapesium/Simpson, error bound dan pilihan langkah pada bab ini adalah materi pendalaman baru. Kita tidak menghitung prasyarat di tabel sebagai unit baru.

Untuk semua aturan berikut, tuliskan $h=(b-a)/n$ bila pembagian seragam. Ketika $n$ genap, Simpson komposit memakai $n$ subinterval, bukan $n$ panel masing-masing dua subinterval. Jangan mencampur kedua konvensi tersebut.

## 2. Soal utama

Empat kelompok dengan masing-masing lima soal. Kerjakan secara manual; jika perlu, pertahankan jawaban sebagai pecahan atau ekspresi eksak. Nilai empat poin per soal: metode, hipotesis, perhitungan dan pemeriksaan.

### A — Kesiapan konseptual

**A1.** Tentukan $\lim_{x\to0^+}x^x$ dengan menunjukkan transformasi pangkat yang sah. Jelaskan mengapa bentuk $0^0$ tidak boleh langsung dianggap nol.

**A2.** Tentukan domain real $f(x)=\log(x^2-1)$ dan jelaskan pada komponen mana antiturunannya dapat berbeda konstanta.

**A3.** Hitung $\int_{-1}^{1}(x-1/2)\,dx$ dan luas geometris antara grafik dan sumbu $x$.

**A4.** Jika $f$ kontinu pada $[a,b]$, jelaskan apakah selalu berlaku bahwa setiap jumlah Riemann baru dengan lebih banyak titik pasti lebih dekat ke integral daripada jumlah sebelumnya.

**A5.** Bedakan tiga masalah: keberadaan integral tentu, keberadaan antiturunan, dan adanya antiturunan dalam fungsi elementer.

### B — Aturan perkiraan

**B1.** Gunakan jumlah kiri, kanan dan titik tengah dengan $n=2$ untuk menghitung perkiraan $\int_0^2 x^2\,dx$. Bandingkan dengan nilai eksak.

**B2.** Hitung aturan trapesium komposit pada partisi tidak seragam $0,1,3$ untuk $\int_0^3 x^2\,dx$.

**B3.** Hitung Simpson dengan dua subinterval untuk $\int_0^2 (x^3-2x+1)\,dx$. Verifikasi nilai eksak.

**B4.** Untuk $f(x)=x^4$ pada $[0,2]$, hitung Simpson $n=2$ serta galat bertanda $I-S_2$.

**B5.** Jika $f$ meningkat pada $[a,b]$ dan partisi seragam, buktikan bahwa selisih jumlah kanan dan kiri ialah $h(f(b)-f(a))$.

### C — Batas galat

Gunakan definisi $M_k=\max_{[a,b]}|f^{(k)}|$ ketika turunan yang diperlukan kontinu.

**C1.** Untuk $\int_0^1 e^x\,dx$, berapa $n$ minimal yang cukup menurut bound trapesium untuk galat absolut tidak lebih dari $1/1000$? Boleh memakai $e\lt 3$ untuk bound sederhana, tetapi bedakan pilihan yang cukup dan pilihan minimal berdasarkan bound eksak.

**C2.** Untuk $\int_0^1 x^2\,dx$, tentukan galat midpoint $n=4$ dan periksa bound teoritis.

**C3.** Untuk $\int_0^1 x^4\,dx$, pilih $n$ genap terkecil yang memenuhi bound Simpson untuk galat absolut paling tinggi $1/10000$.

**C4.** Mengapa memilih $n$ dua kali lebih banyak biasanya menurunkan bound trapesium menjadi seperempat, sedangkan Simpson menjadi seperenam belas? Apakah ini memastikan galat aktual selalu menurun dengan rasio yang tepat?

**C5.** Apakah bound Simpson dengan turunan keempat kontinu dapat langsung digunakan untuk $f(x)=|x|$ pada $[-1,1]$? Berikan alasan dan cara memperbaiki metode.

### D — Validitas dan keputusan metode

**D1.** Buktikan aturan trapesium tepat untuk semua fungsi afin pada suatu interval, termasuk interval tidak seragam.

**D2.** Jelaskan mengapa Simpson tepat untuk setiap polinomial berderajat paling tinggi tiga, walaupun aturan berasal dari interpolasi kuadrat.

**D3.** Pada $[-1,1]$, temukan dua fungsi berbeda yang bernilai sama di ketiga node Simpson $-1,0,1$, tetapi mempunyai integral berbeda.

**D4.** Untuk integral $\int_1^2 \frac1x dx$, metode mana yang lebih masuk akal jika hanya perlu perkiraan kasar: menggunakan FTC, atau banyak panel Simpson? Jelaskan pilihan, dan jika tidak punya antiturunan elementer apa alternatifnya?

**D5.** Setelah melakukan Simpson untuk $f$, seseorang memperoleh hasil yang berubah ketika $n$ ditambah. Apakah hal ini cukup untuk menyatakan bahwa nilai terakhir pasti benar dalam tiga desimal? Apa bukti tambahan yang harus ada?

## 3. Tantangan opsional

**T1.** Turunkan formula Simpson satu panel pada interval $[-h,h]$ dengan mengintegrasikan interpolasi kuadrat melalui ketiga titik $-h,0,h$.

**T2.** Untuk $f\in C^2[a,b]$, buktikan midpoint error bound pada satu interval panjang $h$ menggunakan Taylor orde satu dengan remainder.

**T3.** Untuk $f$ kontinu, buktikan konvergensi jumlah titik tengah saat mesh pergi ke nol menggunakan uniform continuity tanpa menyatakan secara keliru semua perkiraan bertambah akurat monoton.

**T4.** Berikan contoh fungsi kontinu takdiferensiabel yang bisa ditangani kuadratur setelah dipecah menjadi interval halus, lalu turunkan integral eksaknya dari pecahan tersebut.

## 4. Pembahasan A

**A1.** Karena $x\gt 0$, tulis $x^x=e^{x\ln x}$. Eksponen berbentuk $0\cdot(-\infty)$; ubah menjadi $\ln x/(1/x)$. Menurut L’Hôpital,

```math
\lim_{x\to0^+}\frac{\ln x}{1/x}
=\lim_{x\to0^+}\frac{1/x}{-1/x^2}
=\lim_{x\to0^+}(-x)=0.
```

Fungsi eksponensial kontinu, sehingga limit $e^0=1$. Ini bukan penetapan nilai umum untuk $0^0$, melainkan hasil dari fungsi dan arah limit tertentu.

**A2.** Argumen log harus positif, $x^2-1\gt 0$. Domain $(-\infty,-1)\cup(1,\infty)$. Kedua komponen terputus, sehingga antiturunan bila ada boleh mempunyai konstanta independen pada keduanya. Formula yang sama secara simbolik tidak menghubungkan nilai konstanta melintasi titik di luar domain.

**A3.** Antiturunan $x^2/2-x/2$. Nilai tentu $-1$. Luas geometris memisah pada akar $x=1/2$:

```math
\int_{-1}^{1/2}(1/2-x)dx+
\int_{1/2}^{1}(x-1/2)dx=\frac98+\frac18=\frac54.
```

Nilai signed dan luas tidak sama.

**A4.** Tidak. Teorema Riemann menyatakan semua jumlah bertanda dengan mesh cukup kecil mendekati integral dalam toleransi tertentu, bukan bahwa setiap urutan nilai menjadi makin dekat secara monoton. Partisi/tag yang berbeda bisa memberi galat dengan tanda dan besar berbeda. Misalnya jumlah midpoint pada suatu fungsi bisa eksak karena simetri, kemudian suatu partisi lebih halus dengan tag tidak simetris memberi galat kecil yang nonnol.

**A5.** Fungsi kontinu di interval tertutup pasti Riemann-integrabel. Pada interval terbuka, fungsi kontinu memiliki antiturunan melalui FTC dengan satu titik dasar. Akan tetapi bentuk antiturunan itu tidak harus dapat diekspresikan dari fungsi elementer secara berhingga; integral tentu atau antiturunan yang didefinisikan sebagai integral tetap ada. Jadi ketiadaan formula elementer tidak berarti integral tidak ada.

## 5. Pembahasan B

**B1.** $h=1$, node $0,1,2$. Jumlah kiri $0+1=1$, kanan $1+4=5$, midpoint $(1/2)^2+(3/2)^2=5/2$. Nilai eksak $8/3$. Karena $x^2$ meningkat pada interval ini, nilai kiri di bawah dan kanan di atas.

**B2.** Pada subinterval $[0,1]$, trapesium $(1/2)(0+1)=1/2$. Pada $[1,3]$, lebar dua, trapesium $(2/2)(1+9)=10$. Total $21/2$. Integral eksak $9$. Fungsi convex membuat kedua perkiraan trapesium lebih tinggi.

**B3.** $h=1$. Nilai fungsi di $0,1,2$ ialah $1,0,5$. Simpson

```math
S_2=\frac13(1+4(0)+5)=2.
```

Antiturunan $x^4/4-x^2+x$ memberi $4-4+2=2$. Kesesuaian ini juga dijamin exactness untuk kubik.

**B4.** Node memberi $0,1,16$. Maka $S_2=(0+4+16)/3=20/3$. Integral eksak $2^5/5=32/5$. Galat $I-S_2=32/5-20/3=-4/15$; tanda negatif berarti overestimate.

**B5.** Kurangkan kedua jumlah:

```math
R_n-L_n=h\sum_{i=1}^n\big(f(x_i)-f(x_{i-1})\big)
=h(f(b)-f(a)).
```

Suku interior saling membatalkan. Jika $f$ meningkat, selisih nonnegatif dan integral di antara kedua jumlah. Identitas aljabar berlaku pada partisi seragam bahkan tanpa monotonicity; monotonicity menjamin ketaksamaan bound.

## 6. Pembahasan C

**C1.** Bound trapesium komposit adalah $M_2(b-a)^3/(12n^2)$. Untuk $f=e^x$, $M_2=e$, interval panjang satu. Syarat $e/(12n^2)\le1/1000$, atau $n^2\ge1000e/12$. Dengan $e\approx2.71828$, akar batas $\approx15.05$, maka integer minimal berdasarkan bound itu adalah $16$. Menggunakan bound $e\lt 3$ memberi $n^2\ge250$ dan juga $n=16$. Ini tidak menyatakan bahwa galat aktual pasti melampaui toleransi jika $n=15$; hanya bound tersebut belum menjamin.

**C2.** $h=1/4$ dan midpoint $1/8,3/8,5/8,7/8$.

```math
M_4=\frac14\frac{1+9+25+49}{64}=\frac{21}{64}.
```

Integral $1/3$, sehingga $I-M_4=1/3-21/64=1/192$. Bound midpoint $M_2/(24n^2)=2/(24\cdot16)=1/192$, tepat karena turunan kedua konstan.

**C3.** $M_4=24$. Bound Simpson dengan $n$ subinterval genap ialah

```math
\frac{24}{180n^4}\le\frac1{10000}
\quad\Longleftrightarrow\quad
n^4\ge\frac{4000}{3}.
```

$6^4=1296$ belum cukup; $8^4=4096$ cukup. Jadi $n=8$ adalah pilihan genap terkecil menurut bound.

**C4.** Dalam bound trapesium, faktor langkah muncul sebagai $n^{-2}$, sedangkan Simpson $n^{-4}$. Mengganti $n$ dengan $2n$ menurunkan bound masing-masing menjadi $1/4$ dan $1/16$. Ini hanya batas atas untuk galat absolut, bukan rumus galat aktual setiap fungsi. Jika aturan eksak atau leading error terhapus, galat aktual dapat berbeda.

**C5.** Tidak. $|x|$ tidak terdiferensialkan di nol, sehingga hipotesis $C^4$ tidak dipenuhi. Pecah interval di nol. Pada $[-1,0]$, fungsi $-x$; pada $[0,1]$, fungsi $x$. Keduanya afin, sehingga trapesium (atau Simpson) eksak jika diterapkan terpisah.

## 7. Pembahasan D

**D1.** Untuk fungsi afin $f(x)=mx+c$, grafiknya garis. Secara aljabar,

```math
\int_a^b(mx+c)dx
=\frac{b-a}{2}\big(f(a)+f(b)\big).
```

Ini berlaku pada setiap subinterval secara sendiri-sendiri. Jumlahkan untuk partisi apa pun, karena integral aditif. Tidak perlu lebar sama.

**D2.** Pada panel simetris $[-h,h]$, aturan Simpson tepat untuk setiap polinomial derajat nol, satu dan dua karena berasal dari interpolasi kuadrat. Suku kubik $x^3$ ganjil, integral nol, dan node simetris juga memberi jumlah Simpson nol. Jadi aturan tepat sampai kubik. Untuk panel tidak berpusat nol, geser koordinat ke titik tengah; polinomial kubik tetap polinomial kubik.

**D3.** Ambil $f(x)=0$ dan $g(x)=x^2(1-x^2)$. Pada node $-1,0,1$ semuanya nol, sehingga nilai Simpson sama. Tetapi

```math
\int_{-1}^1 g(x)dx=\frac23-\frac25=\frac4{15}\ne0.
```

Sejumlah sampel saja tidak menjamin estimasi tepat untuk semua fungsi kontinu.

**D4.** FTC memberi hasil eksak $\ln 2$ dengan satu perhitungan; ini lebih sederhana. Jika primitif elementer tidak tersedia atau masukan adalah data diskret, metode kuadratur berguna selama informasi regularitas atau galat memadai. Tidak ada keharusan menggunakan metode yang paling rumit.

**D5.** Tidak. Perubahan kecil antardua perkiraan hanya indikator yang kadang berguna, bukan jaminan umum. Dibutuhkan error bound yang terbukti menggunakan estimasi turunan/regularitas, atau metode interval/estimasi dengan kontrol galat. Untuk tiga desimal, pertimbangkan juga jarak hasil ke ambang pembulatan; toleransi galat saja belum menjamin pembulatan benar jika interval galat melintasi ambang.

## 8. Pembahasan tantangan

**T1.** Tulis interpolator kuadrat $p_2(t)=c_0+c_1t+c_2t^2$, dengan nilai di $-h,0,h$ berturut-turut $f_-,f_0,f_+$. Maka $c_0=f_0$ dan $c_2=(f_-+f_+-2f_0)/(2h^2)$. Suku ganjil berintegral nol. Karena itu

```math
\int_{-h}^h p_2(t)dt
=2hf_0+\frac{2h^3}{3}c_2
=\frac h3(f_-+4f_0+f_+).
```

Ini persis Simpson satu panel. Kesalahan hanya berasal dari mengganti $f$ dengan interpolator; untuk kubik, suku ganjil yang tersisa juga terintegral nol.

**T2.** Pada subinterval dengan midpoint $m$, Taylor orde satu memberi $f(m+t)=f(m)+tf'(m)+R(t)$, dengan $|R(t)|\le M_2t^2/2$ sepanjang subinterval. Integral suku linear nol karena interval simetris. Jadi

```math
\left|\int_{m-h/2}^{m+h/2}f(x)dx-hf(m)\right|
\le\frac{M_2}{2}\int_{-h/2}^{h/2}t^2dt
=\frac{M_2h^3}{24}.
```

Jumlahkan atas $n$ subinterval untuk memperoleh bound komposit $M_2(b-a)^3/(24n^2)$.

**T3.** Kontinuitas pada interval kompak memberi modulus uniform: untuk setiap $\epsilon\gt 0$, ada $\delta\gt 0$ sehingga $|f(x)-f(y)|\lt \epsilon/(b-a)$ bila $|x-y|\lt \delta$. Jika mesh partisi kurang dari $\delta$, setiap titik subinterval berjarak kurang dari $\delta$ dari midpoint. Maka selisih integral dan jumlah midpoint dalam nilai absolut paling tinggi

```math
\sum_i\int_{x_{i-1}}^{x_i}|f(x)-f(m_i)|dx
\lt \sum_i\frac{\epsilon}{b-a}(x_i-x_{i-1})=\epsilon.
```

Ini membuktikan konvergensi tanpa klaim monoton terhadap $n$.

**T4.** Misalnya $f(x)=|x-1/3|$ pada $[0,1]$ kontinu dengan sudut di $1/3$. Pecah pada titik itu. Di sebelah kiri, $f(x)=1/3-x$, di sebelah kanan $f(x)=x-1/3$. Kedua bagian afin. Integral

```math
\frac12(1/3)^2+\frac12(2/3)^2=\frac5{18}.
```

Trapesium pada setiap bagian eksak. Pelajarannya adalah memanfaatkan struktur piecewise, bukan memaksakan satu error bound halus pada seluruh domain.

## 9. Gerbang penguasaan dan kredit

Target minimum 64/80 poin utama, serta 14/20 pada setiap kelompok. Jika gagal A, kembali ke bab prasyarat yang sesuai. Jika gagal B–D, ulangi derivasi aturan dan asal bound sebelum menentukan $n$.

R6 Mark Zegarelli, *Calculus II For Dummies*, 2008, Bab 1–4 hlm.11–116, khususnya Bab 3 hlm.73–102; Bab 16–17 hlm.343–352 untuk pemahaman dan pengecekan jawaban. R4 Michael Spivak, *Calculus*, edisi keempat, Bab 19 hlm.399–401 untuk estimasi kuadratur. Seluruh soal dan solusi orisinal, dengan koreksi khusus atas gagasan sumber mengenai kedekatan setiap aproksimasi, definisi indefinite integral dan pembulatan. Materi review tidak dihitung sebagai unit baru; asesmen menguji penggunaannya sebagai prasyarat pendalaman.
