# Bab 11.1 A — Polinomial Taylor dan pengendalian galat

Sebuah fungsi dapat sulit dihitung, walaupun turunannya memiliki pola sederhana. Polinomial jauh lebih mudah dievaluasi, dijumlahkan, dan diintegralkan. Kita akan membangun polinomial yang meniru perilaku fungsi di dekat sebuah titik, serta membuktikan seberapa besar kesalahannya.

Poin penting: dalam bab ini kita berurusan dengan polinomial berhingga. Konvergensi deret pangkat tak hingga dan kesamaan deret dengan fungsi asal adalah dua persoalan terpisah.

## 1. Polinomial Taylor, keunikan, dan orde pendekatan

### Dari garis singgung ke polinomial

Misalkan fungsi real $f$ terdiferensialkan di $a$. Kita sudah mengetahui pendekatan linear

```math
f(x)\approx f(a)+f'(a)(x-a).
```

Jika kita juga ingin meniru turunan kedua di $a$, bentuk polinomial kuadrat yang sesuai ialah

```math
P_2(x)=f(a)+f'(a)(x-a)+\frac{f''(a)}2(x-a)^2.
```

Perhatikan faktor $1/2$. Bila kita mendiferensiasikan suku terakhir dua kali, faktor $2$ muncul dan membatalkan penyebut.

Secara umum, jika turunan hingga orde $n$ di $a$ tersedia, definisikan

```math
P_{n,a}(x)=\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k.
```

Di sini $f^{(0)}=f$, dan $0!=1$. Polinomial ini berderajat paling tinggi $n$, bukan harus tepat $n$.

Polinomial Taylor dinamai dari Brook Taylor. Kasus pusat $a=0$ sering disebut polinomial Maclaurin, menurut Colin Maclaurin.

### Bagaimana koefisien ditentukan?

Misalkan $Q(x)=\sum_{k=0}^n c_k(x-a)^k$ dan kita menuntut $Q^{(j)}(a)=f^{(j)}(a)$ untuk setiap $j=0,\ldots,n$.

Ketika kita mengambil turunan orde $j$ lalu substitusi $x=a$, suku dengan pangkat kurang dari $j$ hilang karena telah terdiferensiasi habis. Suku dengan pangkat lebih besar dari $j$ memiliki faktor $(x-a)$ yang masih tersisa dan bernilai nol.

Hanya suku dengan pangkat tepat $j$ yang tersisa:

```math
Q^{(j)}(a)=j!c_j.
```

Maka $c_j=f^{(j)}(a)/j!$. Jadi ada tepat satu polinomial berderajat paling tinggi $n$ yang memenuhi persyaratan turunan tersebut.

### Arti pendekatan orde n

Notasi

```math
g(x)=o((x-a)^n)\qquad(x\to a)
```

berarti $\lim_{x\to a}g(x)/(x-a)^n=0$. Simbol $o$ kecil dibaca *little-o*. Ia berarti galat menjadi kecil dibandingkan skala pangkat yang disebutkan.

Untuk fungsi yang memiliki turunan hingga orde $n$ dalam lingkungan yang diperlukan, termasuk $f^{(n)}(a)$, berlaku pendekatan Taylor–Peano

```math
\boxed{f(x)=P_{n,a}(x)+o((x-a)^n).}
```

Tidak perlu asumsi turunan orde $n+1$ untuk pernyataan lokal ini.

**Bukti induksi.** Untuk $n=0$, pernyataan adalah kontinuitas di $a$ (diasumsikan jika hanya membahas orde nol). Untuk $n=1$, pernyataan mengikuti definisi turunan.

Andaikan pernyataan berlaku untuk orde $n-1$. Definisikan $g(x)=f(x)-P_{n,a}(x)$. Maka $g(a)=0$ dan, dengan identitas turunan polinomial Taylor,

```math
g'(x)=f'(x)-P_{n-1,a}^{\,f'}(x)=o((x-a)^{n-1}).
```

Untuk $x\ne a$ cukup dekat, teorema nilai rata-rata Cauchy pada $g$ dan $(x-a)^n$ memberi suatu $\xi$ di antara $a$ dan $x$:

```math
\frac{g(x)}{(x-a)^n}
=\frac{g'(\xi)}{n(\xi-a)^{n-1}}.
```

Ruas kanan menuju nol karena $\xi\to a$ saat $x\to a$. Selesai.

### Keunikan berdasarkan orde kontak

Bahkan tanpa menuntut persamaan turunan secara eksplisit, polinomial Taylor unik sebagai polinomial orde pendekatan.

Andaikan dua polinomial $P,Q$ berderajat paling tinggi $n$ sama-sama memenuhi $f(x)-P(x)=o((x-a)^n)$ dan $f(x)-Q(x)=o((x-a)^n)$. Maka $P-Q=o((x-a)^n)$.

Jika selisihnya tidak nol, ambil pangkat terendah $k\le n$ dengan koefisien bukan nol $c$. Berarti

```math
P(x)-Q(x)=(x-a)^k(c+o(1)).
```

Setelah dibagi $(x-a)^n$, hasil tidak mungkin menuju nol: jika $k=n$, limit $c\ne0$; jika $k\lt n$, besar hasil tak terbatas dekat $a$. Kontradiksi.

Namun keberadaan pendekatan polinomial orde tinggi sendiri tidak otomatis membuktikan semua turunan tinggi ada. Contoh, definisikan $f(0)=0$ dan $f(x)=x^3\sin(1/x^2)$ untuk $x\ne0$. Karena $\lvert f(x)\rvert\le|x|^3$, berlaku $f(x)=o(x^2)$.

Turunan pertama di nol ada dan bernilai nol. Untuk $x\ne0$,

```math
f'(x)=3x^2\sin(1/x^2)-2\cos(1/x^2).
```

Hasil bagi $(f'(x)-f'(0))/x$ tidak memiliki limit berhingga: misalnya pada $x_j=(2\pi j)^{-1/2}$, hasilnya $-2/x_j$. Maka $f''(0)$ tidak ada.

Pendekatan orde dua dengan polinomial nol tetap ada. Ini menunjukkan arah implikasi yang tidak boleh dibalik.

### Contoh polinomial nonnol pusat

Untuk $f(x)=\ln x$ dengan pusat $a=2$, turunan pertama, kedua, dan ketiga di 2 masing-masing $1/2,-1/4,1/4$. Jadi

```math
P_{3,2}(x)=\ln2+\frac{x-2}{2}-\frac{(x-2)^2}{8}
+\frac{(x-2)^3}{24}.
```

Pusat harus berada dalam domain fungsi; polinomial Taylor $\ln x$ tidak dapat didefinisikan dengan turunan di $a=0$ karena fungsi asal tidak terdefinisi di sana.

## 2. Turunan tingkat tinggi dan uji ekstrem lokal

### Turunan pertama yang tidak nol

Andaikan $f^{(j)}(a)=0$ untuk setiap $1\le j\lt m$, tetapi $f^{(m)}(a)\ne0$. Pendekatan Taylor–Peano memberi

```math
f(x)-f(a)=\frac{f^{(m)}(a)}{m!}(x-a)^m+o((x-a)^m).
```

Setelah membagi dengan $(x-a)^m$, limitnya adalah konstanta bukan nol. Karena itu, cukup dekat dengan $a$, tanda selisih fungsi ditentukan oleh tanda konstanta tersebut dan pangkat $(x-a)^m$.

- Jika $m$ genap dan turunannya positif, terdapat minimum lokal ketat.
- Jika $m$ genap dan turunannya negatif, terdapat maksimum lokal ketat.
- Jika $m$ ganjil, tanda selisih berbeda pada dua sisi; bukan ekstrem lokal.

Contoh $f(x)=5+x^4-x^5$ pada nol. Turunan pertama sampai ketiga nol; turunan keempat $24\gt 0$. Minimum lokal ketat, walaupun uji turunan kedua tidak dapat memutuskan.

Kata *ekstremum* berasal dari Latin *extremus*, paling ujung. Dalam kalkulus lokal, yang dimaksud tidak selalu nilai terbesar atau terkecil pada semua domain, melainkan pada suatu lingkungan titik.

### Ketika semua turunan nol

Definisikan

```math
h(x)=\begin{cases}
e^{-1/x^2},&x\ne0,\\
0,&x=0.
\end{cases}
```

Untuk setiap bilangan bulat $k\ge0$, $|x|^{-k}e^{-1/x^2}\to0$ ketika $x\to0$. Alasannya: substitusi $t=1/x^2$ menghasilkan $t^{k/2}e^{-t}\to0$, karena eksponensial mengalahkan setiap pangkat tetap. Ini juga dapat dibuktikan dengan L'Hôpital berulang setelah membatasi oleh pangkat bulat.

Setiap turunan $h$ pada $x\ne0$ berupa polinomial dalam $1/x$ dikali $e^{-1/x^2}$, melalui aturan hasil kali dan rantai. Dengan induksi, limit hasil bagi beda setiap turunan di nol tetap nol. Jadi $h$ mulus di seluruh real dan $h^{(k)}(0)=0$ untuk setiap $k$.

Namun $h(x)\gt 0$ untuk semua $x\ne0$, sehingga nol minimum lokal ketat.

Untuk $-h$, nol maksimum lokal ketat. Untuk $xh(x)$, nol bukan ekstrem karena tanda berbeda pada dua sisi. Ketiga fungsi memiliki semua koefisien Taylor di nol sama dengan nol.

Ini membuktikan bahwa uji turunan tingkat tinggi tidak selalu memberikan keputusan. Bahkan jika semua turunan ada, fungsi tidak otomatis sama dengan jumlah tak hingga polinomial Taylor. Deret Taylor $h$ di nol adalah deret nol yang konvergen di mana-mana, tetapi berbeda dari $h$ di luar nol.

### Selisih simetris

Penerapan lain pendekatan orde dua: jika $f''(a)$ ada dengan hipotesis Taylor–Peano setempat, jumlah ekspansi pada $a+h$ dan $a-h$ menghapus suku linear.

```math
\lim_{h\to0}\frac{f(a+h)+f(a-h)-2f(a)}{h^2}=f''(a).
```

Limit ini disebut turunan kedua simetris (atau turunan Schwarz kedua). Konversnya tidak umum. Untuk $f(x)=x|x|$, jumlah simetris di nol adalah nol, tetapi turunan kedua biasa tidak ada karena $f'(x)=2|x|$.

Jika $a$ adalah maksimum lokal, limit simetris berhingga yang ada tidak dapat positif: kedua nilai fungsi di pembilang tidak melebihi $f(a)$ untuk $h$ kecil.

Sifat ini bahkan memberi kriteria affine. Andaikan fungsi kontinu pada $[a,b]$, dan turunan simetris kedua nol di seluruh interior. Kurangi fungsi garis yang menghubungkan nilai kedua ujung, sehingga fungsi baru $g$ memiliki nilai nol di kedua ujung.

Jika $g$ positif di suatu titik interior, pilih $\varepsilon\gt 0$ kecil sehingga $g(x)-\varepsilon(x-a)(b-x)$ masih positif di titik itu. Fungsi baru ini mencapai maksimum positif di interior, tetapi turunan simetris keduanya $2\varepsilon\gt 0$, kontradiksi. Terapkan argumen yang sama pada $-g$ untuk menyingkirkan kemungkinan nilai negatif. Maka $g=0$ dan fungsi awal affine.

## 3. Sisa Taylor dalam bentuk integral

### Mengukur galat secara eksak

Definisikan sisa

```math
R_{n,a}(x)=f(x)-P_{n,a}(x).
```

Ini persamaan eksak, bukan taksiran. Galat pendekatan ialah $\lvert R_{n,a}(x)\rvert$.

Misalkan $f$ memiliki turunan kontinu hingga orde $n+1$ pada interval tertutup antara $a$ dan $x$. Maka

```math
\boxed{
R_{n,a}(x)=\frac1{n!}\int_a^x (x-t)^n f^{(n+1)}(t)\,dt.
}
```

Jika $x\lt a$, integral memiliki orientasi terbalik; tanda dan pangkat $(x-t)$ harus dipertahankan.

### Bukti melalui integrasi parsial

Untuk $n=0$, rumus adalah $f(x)-f(a)=\int_a^x f'(t)\,dt$, teorema dasar kalkulus.

Untuk $n\ge1$, misalkan $I_n=\int_a^x (x-t)^n f^{(n+1)}(t)\,dt/n!$.

Ambil dalam integrasi parsial $u=(x-t)^n/n!$ dan $dv=f^{(n+1)}(t)\,dt$. Maka

```math
I_n=-\frac{(x-a)^n}{n!}f^{(n)}(a)
+\frac1{(n-1)!}\int_a^x (x-t)^{n-1}f^{(n)}(t)\,dt.
```

Suku pada batas $t=x$ hilang karena $n\ge1$. Suku integral terakhir sama dengan $I_{n-1}$. Dengan mengulang hingga $I_0=f(x)-f(a)$, kita memperoleh $f(x)-P_{n,a}(x)$. Identitas orientasi integral juga berlaku ketika $x\lt a$.

### Bentuk tanpa kebingungan tanda

Substitusi $t=a+u(x-a)$ memberi

```math
R_{n,a}(x)=\frac{(x-a)^{n+1}}{n!}
\int_0^1(1-u)^n f^{(n+1)}(a+u(x-a))\,du.
```

Dengan demikian, tanda $x-a$ berada seluruhnya di faktor pangkat di luar integral. Ini berguna saat memperkirakan galat pada nilai negatif.

Jika $\lvert f^{(n+1)}(t)\rvert\le M$ di antara $a$ dan $x$, maka

```math
\lvert R_{n,a}(x)\rvert\le
\frac{M|x-a|^{n+1}}{(n+1)!}.
```

Batas ini belum menentukan tanda jika turunan dapat positif dan negatif.

### Contoh: fungsi polinomial

Untuk $f(x)=x^4$, pusat $a=0$, orde $n=2$, polinomial Taylor nol. Turunan ketiga $24t$.

```math
R_{2,0}(x)=12\int_0^x (x-t)^2t\,dt=x^4.
```

Untuk $x\lt 0$, integran $t(x-t)^2$ negatif di antara $x$ dan nol, tetapi orientasi integral $0$ ke $x$ negatif. Hasil tetap $x^4\ge0$.

## 4. Sisa Lagrange dan Cauchy melalui teorema nilai rata-rata

Bentuk integral memerlukan kontinuitas turunan orde $n+1$ agar integral biasa jelas. Bentuk sisa berikut memerlukan kondisi lebih lemah: $f$ memiliki turunan hingga orde $n$ kontinu pada interval tertutup antara $a$ dan $x$, dan turunan orde $n+1$ ada pada interior. Kita tidak menuntut kontinuitas turunan terakhir.

Tetapkan $x\ne a$. Definisikan fungsi dengan pusat yang berubah, sedangkan titik evaluasi $x$ tetap:

```math
S(t)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(t)}{k!}(x-t)^k.
```

Maka $S(a)=R_{n,a}(x)$ dan $S(x)=0$.

Diferensiasi jumlah berhingga: setiap turunan yang muncul dari $f^{(k)}(t)$ dibatalkan oleh turunan faktor pangkat pada suku indeks $k+1$. Hanya suku terakhir tersisa:

```math
S'(t)=-\frac{f^{(n+1)}(t)}{n!}(x-t)^n.
```

### Bentuk Lagrange

Ambil $H(t)=(x-t)^{n+1}$. Turunannya $-(n+1)(x-t)^n$ tidak nol pada interior antara $a$ dan $x$.

Teorema nilai rata-rata Cauchy memberi suatu $\xi$ di antara $a$ dan $x$ sehingga

```math
\frac{S(x)-S(a)}{H(x)-H(a)}
=\frac{S'(\xi)}{H'(\xi)}.
```

Ruas kiri $R_{n,a}(x)/(x-a)^{n+1}$, ruas kanan $f^{(n+1)}(\xi)/(n+1)!$. Jadi

```math
\boxed{R_{n,a}(x)=
\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}.}
```

Sisa Lagrange dinamai dari Joseph-Louis Lagrange. Nilai $\xi$ dijamin ada, tetapi kita tidak dapat memilih sembarang nilai dalam interval dan mengklaim kesamaan.

### Bentuk Cauchy

Gunakan teorema nilai rata-rata biasa langsung pada $S$. Untuk suatu $\eta$ yang berada di antara $a$ dan $x$,

```math
S(x)-S(a)=S'(\eta)(x-a).
```

Maka

```math
\boxed{
R_{n,a}(x)=
\frac{f^{(n+1)}(\eta)}{n!}(x-\eta)^n(x-a).
}
```

Kedua bentuk sah pada interval terbalik. Titik $\eta$ tidak harus sama dengan $\xi$ pada sisa Lagrange.

Bentuk Cauchy berguna bila turunan orde tinggi bergantung kuat pada lokasi titik sisa. Faktor $(x-\eta)^n$ memungkinkan hubungan antara posisi dan besar turunan diperhitungkan, alih-alih mengambil batas global yang terlalu kasar.

### Contoh tanda

Ambil $f(x)=e^x$, pusat nol, $n=2$, $x\lt 0$. Bentuk Lagrange memberi $R_2(x)=e^\xi x^3/6$ untuk $\xi$ di antara $x$ dan nol. Karena $e^\xi\gt 0$ dan $x^3\lt 0$, polinomial kuadrat $1+x+x^2/2$ melebihi $e^x$ untuk $x\lt 0$.

Ketika $x\gt 0$, sisa positif, sehingga polinomial berada di bawah fungsi.

## 5. Batas eksplisit untuk fungsi dasar dan pemilihan derajat

### Eksponensial

Karena semua turunan $e^x$ sama dengan $e^x$, polinomial Maclaurin

```math
P_n(x)=\sum_{k=0}^n\frac{x^k}{k!}.
```

Pada $|x|\le r$, sisa Lagrange dibatasi oleh $e^r r^{n+1}/(n+1)!$. Untuk $x\le0$, batas yang lebih tajam memakai $e^\xi\le1$:

```math
|R_n(x)|\le\frac{|x|^{n+1}}{(n+1)!}.
```

Contoh untuk $x=-1/2$, gunakan orde $4$:

```math
P_4(-1/2)=\frac{233}{384},\qquad
|R_4(-1/2)|\le\frac1{3840}.
```

Sisa negatif, jadi nilai fungsi berada antara $233/384-1/3840$ dan $233/384$.

Untuk setiap $r$ tetap, batas $e^r r^{n+1}/(n+1)!$ menuju nol saat $n\to\infty$: rasio terhadap batas sebelumnya adalah $r/(n+1)$ dan akhirnya kurang dari $1/2$. Jadi di sini kita benar-benar dapat menjamin polinomial dengan derajat cukup tinggi mendekati fungsi pada interval tersebut.

### Sinus dan kosinus

Dengan radian, turunan sinus dan kosinus berulang dalam siklus empat. Pada pusat nol,

```math
P_{2m+1}^{\sin}(x)=\sum_{k=0}^m\frac{(-1)^k x^{2k+1}}{(2k+1)!},
\qquad
P_{2m}^{\cos}(x)=\sum_{k=0}^m\frac{(-1)^k x^{2k}}{(2k)!}.
```

Karena koefisien berikutnya nol, polinomial sinus orde $2m+2$ sama dengan orde $2m+1$; polinomial kosinus orde $2m+1$ sama dengan orde $2m$.

Gunakan orde yang lebih tinggi tersebut untuk mendapatkan batas tajam:

```math
|R_{2m+1}^{\sin}(x)|\le\frac{|x|^{2m+3}}{(2m+3)!},\qquad
|R_{2m}^{\cos}(x)|\le\frac{|x|^{2m+2}}{(2m+2)!}.
```

Batas ini berlaku untuk seluruh real, karena setiap turunan sinus atau kosinus memiliki besar paling banyak satu.

Contoh: pendekatan $\cos(1/2)$ dengan $1-x^2/2+x^4/24$ memberi $337/384$. Galat tidak melebihi $(1/2)^6/6!=1/46080$. Karena ini sisa orde lima dengan turunan keenam $-\cos\xi\lt 0$ pada interval $[0,1/2]$, pendekatan berada di atas nilai sebenarnya.

### Logaritma

Untuk $f(x)=\ln(1+x)$, domain $x\gt -1$, dan untuk $k\ge1$,

```math
f^{(k)}(x)=\frac{(-1)^{k-1}(k-1)!}{(1+x)^k}.
```

Maka polinomial orde $n$ pada nol adalah

```math
P_n(x)=\sum_{k=1}^n\frac{(-1)^{k-1}x^k}{k}.
```

Untuk $0\le x\le1$, sisa Lagrange memenuhi $|R_n(x)|\le x^{n+1}/(n+1)$, dengan tanda $(-1)^n$ ketika $x\gt 0$.

Untuk $-1\lt x\lt 0$, batas Lagrange yang sah adalah

```math
|R_n(x)|\le
\frac{|x|^{n+1}}{(n+1)(1+x)^{n+1}}.
```

Ia dapat menjadi terlalu besar ketika $x$ mendekati $-1$.

Batas yang lebih berguna berasal dari identitas geometri hingga

```math
\frac1{1+t}=\sum_{k=0}^{n-1}(-t)^k+\frac{(-t)^n}{1+t}.
```

Integrasikan dari $0$ ke $x$, sehingga $R_n(x)=\int_0^x(-t)^n/(1+t)\,dt$. Jika $-1\lt x\lt 0$, ambil $q=|x|$ dan ubah $t=-u$:

```math
R_n(x)=-\int_0^q\frac{u^n}{1-u}\,du,\qquad
|R_n(x)|\le\frac{q^{n+1}}{(n+1)(1-q)}.
```

Ini menunjukkan semua sisa pada sisi negatif bernilai negatif dan batas menuju nol untuk setiap $q\lt 1$ tetap.

### Arctangent

Daripada mendiferensiasikan $\arctan x$ berulang, gunakan penguraian geometri pada turunannya:

```math
\frac1{1+t^2}=\sum_{k=0}^m(-1)^k t^{2k}
+\frac{(-1)^{m+1}t^{2m+2}}{1+t^2}.
```

Integralkan pada interval berhingga:

```math
\arctan x=\sum_{k=0}^m\frac{(-1)^kx^{2k+1}}{2k+1}
+(-1)^{m+1}\int_0^x\frac{t^{2m+2}}{1+t^2}\,dt.
```

Integral sisa memiliki besar tidak melebihi $|x|^{2m+3}/(2m+3)$. Untuk $|x|\le1$, batas menuju nol saat $m\to\infty$; bila $|x|\gt 1$, batas ini tidak memberikan jaminan mendekati nol.

Jika $x\gt 0$, tanda sisa $(-1)^{m+1}$. Jika $x\lt 0$, orientasi integral membalik tanda.

### Derajat dan toleransi

Toleransi berasal dari Latin *tolerare*, menahan atau membiarkan. Dalam pendekatan numerik, toleransi $\varepsilon\gt 0$ menyatakan batas galat yang dapat diterima.

Contoh: kita ingin memperkirakan $\sin(1/2)$ dengan galat kurang dari $10^{-5}$.

Polinomial orde tiga memiliki batas $(1/2)^5/5!=1/3840$, lebih besar dari toleransi. Itu tidak membuktikan galat aktual melebihi toleransi; hanya berarti batas kita belum menjaminnya.

Polinomial orde lima memiliki batas $(1/2)^7/7!=1/645120\lt 10^{-5}$. Maka

```math
\sin(1/2)\approx\frac12-\frac1{48}+\frac1{3840}
=\frac{1841}{3840}.
```

Perkiraan ini disertai jaminan matematis; tidak sekadar membandingkan beberapa angka desimal.

### Aproksimasi integral dan kontrol turunan

Jika $|f(x)-P_n(x)|\le\delta$ pada $[a,b]$, integrasi menjaga batas

```math
\left|\int_a^b f(x)\,dx-\int_a^b P_n(x)\,dx\right|
\le(b-a)\delta.
```

Batas lebih tajam diperoleh dengan mengintegralkan batas galat yang bergantung pada $x$. Contoh:

```math
\left|\int_0^{1/2}e^{-x^2}\,dx-
\int_0^{1/2}(1-x^2+x^4/2)\,dx\right|
\le\int_0^{1/2}\frac{x^6}{6}dx=\frac1{5376}.
```

Substitusi argumen $u=-x^2$ pada batas eksponensial membuat pembuktian ini sah walaupun primitif fungsi tidak elementer.

Taylor juga mengontrol turunan dari besaran fungsi. Misalkan $|f(x)|\le M_0$ dan $|f''(x)|\le M_2$ pada setengah garis $x\gt 0$. Taylor orde satu dari $x$ ke $x+h$, $h\gt 0$, memberi

```math
|f'(x)|\le\frac{2M_0}{h}+\frac{M_2h}{2}.
```

Jika kedua konstanta positif, pilih $h=2\sqrt{M_0/M_2}$ untuk memperoleh $|f'(x)|\le2\sqrt{M_0M_2}$. Bila salah satu nol, simpulan batas nol mengikuti langsung dari fungsi nol atau affine yang terbatas.

Jika $f(x)\to0$ dan $f''$ terbatas, gunakan fakta bahwa $M_0$ pada ekor dapat dibuat arbitrer kecil dan ulangi estimasi tersebut pada ekor. Jadi $f'(x)\to0$. Jika $f$ dan $f''$ memiliki limit berhingga, argumen yang sama setelah mengurangi limit $f$ memberi $f'\to0$; limit $f''$ harus nol, sebab limit positif atau negatif bukan nol akan memaksa $f'$ tumbuh tanpa batas melalui teorema nilai rata-rata.

Secara epistemologis, fakta bahwa polinomial Taylor cocok untuk suatu fungsi pada satu interval tidak memberikan hak untuk mengklaim cocok bagi semua fungsi. Bukti galat harus menyertakan pusat, interval, derajat, dan kondisi fungsi yang dipakai. Polinomial Taylor yang semakin tinggi tidak otomatis memperbaiki pendekatan pada sembarang titik.

## Latihan bertahap

Gunakan radian untuk fungsi trigonometri. Untuk soal galat, tuliskan batas yang sah, bukan sekadar nilai galat perkiraan dari kalkulator.


1. Tentukan polinomial Taylor orde dua $f(x)=x^3$ di $a=1$.
2. Tentukan polinomial Taylor orde tiga $f(x)=x^4$ di $a=2$.
3. Tentukan $P_{2,0}(x)$ untuk $e^{2x}$.
4. Tentukan $P_{3,0}(x)$ untuk $\ln(1+2x)$.
5. Tentukan $P_{3,\pi/2}(x)$ untuk $\sin x$.
6. Tentukan $P_{4,0}(x)$ untuk $\cos x$.
7. Tentukan $P_{2,4}(x)$ untuk $\sqrt x$.
8. Jelaskan mengapa $P_{2,0}(x)$ untuk $f(x)=x^3$ berderajat kurang dari dua.
9. Buktikan bahwa polinomial $c_0+c_1(x-a)+c_2(x-a)^2$ dengan turunan yang sama hingga orde dua mempunyai koefisien unik.
10. Tentukan apakah $x^5=o(x^4)$ saat $x\to0$.
11. Tentukan apakah $x^3=o(x^4)$ saat $x\to0$.
12. Untuk $f(x)=x^3\cos(1/x^2)$ saat $x\ne0$ dan $f(0)=0$, tunjukkan $f=o(x^2)$. Apakah kesimpulan itu sendiri membuktikan $f''(0)$ ada?
13. Klasifikasikan ekstrem lokal $f(x)=2+x^6$ di nol melalui turunan pertama bukan nol.
14. Klasifikasikan $f(x)=2-x^8$ di nol.
15. Klasifikasikan $f(x)=2+x^5$ di nol.
16. Klasifikasikan $f(x)=3+x^4+5x^5$ di nol.
17. Jelaskan mengapa $h(x)=e^{-1/x^2}$ untuk $x\ne0$, $h(0)=0$, tidak identik nol walaupun semua turunan di nol adalah nol.
18. Tentukan sifat ekstrem lokal nol untuk $-h$ dan $xh$.
19. Hitung turunan simetris kedua $f(x)=x|x|$ di nol.
20. Hitung turunan simetris kedua $f(x)=2x^2+3x$ di $x=1$.
21. Untuk maksimum lokal, jelaskan mengapa turunan simetris kedua berhingga yang ada tidak dapat positif.
22. Hitung sisa integral untuk $f(x)=x^3,n=1,a=0$.
23. Hitung sisa integral untuk $f(x)=x^3,n=2,a=1$ tanpa ekspansi polinomial penuh.
24. Tentukan tanda $R_{1,0}(x)$ untuk $e^x$ pada $x\lt 0$ dari bentuk integral yang menggunakan $u$.
25. Tentukan batas sisa orde satu $\sqrt x$ di pusat $a=4$ pada $x=5$.
26. Tentukan batas sisa orde satu fungsi yang memenuhi $|f''(t)|\le6$ pada interval antara $a=3$ dan $x=2$.
27. Untuk $f(x)=x^2$, $a=0,n=1$, periksa bahwa sisa Lagrange benar untuk sembarang $\xi$ dalam interval (kasus khusus karena turunan kedua konstan).
28. Untuk $f(x)=x^3$, $a=0,n=1,x=2$, cari nilai $\xi$ yang memenuhi sisa Lagrange.
29. Pada soal 28, tentukan nilai $\eta$ yang memenuhi sisa Cauchy.
30. Jika $f^{(n+1)}\gt 0$ pada interval dan $x\lt a$, tentukan tanda sisa Lagrange untuk $n$ genap dan $n$ ganjil.
31. Perkirakan $e^{-1}$ dengan $P_4$ dan beri batas galat.
32. Perkirakan $e^{-1/2}$ dengan $P_3$ dan beri batas galat.
33. Jika $|x|\le1$ dan $e\lt 3$, tentukan orde yang menjamin galat polinomial eksponensial kurang dari $0.001$.
34. Tentukan batas galat untuk $\sin(1)$ dengan $x-x^3/6+x^5/120$.
35. Tentukan batas galat untuk $\cos(-1/2)$ dengan $1-x^2/2$.
36. Perkirakan $\cos(1/3)$ menggunakan polinomial orde empat dan nyatakan interval jaminannya.
37. Cari derajat ganjil yang menjamin galat pendekatan $\sin(1)$ kurang dari $10^{-6}$.
38. Tentukan $P_3(x)$ untuk $\ln(1+x)$ dan evaluasi di $x=1/2$.
39. Nyatakan tanda sisa soal 38 dan batas absolutnya.
40. Perkirakan $\ln(3/4)$ dengan polinomial orde tiga $\ln(1+x)$ dan beri batas galat menggunakan bentuk integral.
41. Tentukan batas galat $\ln(1/2)$ melalui polinomial orde lima.
42. Gunakan bentuk geometri hingga untuk turunan $\arctan x$ dan tuliskan sisa setelah $x-x^3/3$.
43. Perkirakan $\arctan(1/2)$ dengan $x-x^3/3+x^5/5$ dan beri batas galat.
44. Tentukan tanda sisa soal 43 ketika argumen $x$ diganti menjadi $-1/2$.
45. Mengapa batas sisa arctangent $|x|^{2m+3}/(2m+3)$ tidak menjamin derajat tinggi membantu untuk $x=2$?
46. Gunakan fungsi $e^{-x^2}$ dan $1-x^2$ untuk menghampiri integral pada $[0,1/2]$. Beri batas galat.
47. Tentukan batas galat integral $\int_0^1\cos x\,dx$ bila fungsi diganti $1-x^2/2$.
48. Bila $|f''|\le2$ dan $|f|\le8$ pada $x\gt 0$, gunakan estimasi Taylor untuk batas $|f'|$.
49. Buktikan jika $f''\gt 0$ pada interval, grafik fungsi berada di atas garis singgung pada setiap titik lain di interval.
50. Jelaskan mengapa mengetahui bahwa batas galat tertentu melebihi toleransi belum membuktikan pendekatan gagal.
51. Berikan contoh fungsi mulus yang deret Taylornya di nol konvergen untuk seluruh $x$, tetapi bukan fungsi asal.
52. Perkirakan $\sin(-1/2)$ dengan orde lima dan beri batas galat.
53. Tentukan batas galat $e^{-0.2}$ melalui polinomial orde tiga.
54. Misalkan $f(x)=\ln x$ pada $[1,2]$. Jelaskan pentingnya memilih pusat $a=1$ atau $a=2$ alih-alih nol.
55. Jika $f'(a)=0$ dan $f''(a)$ tidak ada, tetapi turunan simetris kedua positif, apakah ini saja membuktikan minimum lokal ketat? Berikan alasan atau contoh.

## Pembahasan latihan

1. Turunan di 1 adalah nilai $1$, turunan pertama $3$, dan kedua $6$. Maka $P_2=1+3(x-1)+3(x-1)^2$.
2. $P_3=16+32(x-2)+24(x-2)^2+8(x-2)^3$.
3. $1+2x+2x^2$.
4. $2x-2x^2+8x^3/3$.
5. Di $a=\pi/2$, nilai sinus $1$, turunan pertama dan ketiga nol, turunan kedua $-1$. Hasil $1-(x-\pi/2)^2/2$.
6. $1-x^2/2+x^4/24$.
7. $f(4)=2,f'(4)=1/4,f''(4)=-1/32$. Hasil $2+(x-4)/4-(x-4)^2/64$.
8. Semua turunan hingga orde dua bernilai nol di nol, sehingga polinomial Taylor merupakan polinomial nol.
9. Evaluasi fungsi di $a$ memberi $c_0=f(a)$, evaluasi turunan memberi $c_1=f'(a)$, dan evaluasi turunan kedua memberi $2c_2=f''(a)$. Semua ditentukan secara unik.
10. Ya, karena $x^5/x^4=x\to0$.
11. Tidak, hasil bagi $1/x$ tidak menuju nol.
12. $|f(x)/x^2|\le|x|\to0$. Pendekatan orde dua tidak membuktikan adanya turunan kedua. Bahkan dalam contoh ini, $f'(x)=3x^2\cos(1/x^2)+2\sin(1/x^2)$ untuk $x\ne0$, dan $f'(0)=0$. Pada barisan $x_j=(\pi/2+2\pi j)^{-1/2}$, hasil bagi $f'(x_j)/x_j=2/x_j$ divergen.
13. Turunan pertama tidak nol adalah turunan keenam, positif. Minimum lokal ketat.
14. Orde delapan genap, turunan negatif. Maksimum lokal ketat.
15. Orde lima ganjil, tanda selisih berbeda pada kedua sisi. Bukan ekstrem lokal.
16. Turunan pertama tidak nol orde empat, bernilai $24\gt 0$. Minimum lokal ketat.
17. Eksponensial positif untuk setiap $x\ne0$, sehingga fungsi bukan nol di luar pusat. Semua turunan nol karena eksponensial mengalahkan pangkat.
18. $-h\lt 0$ di luar nol, sehingga maksimum ketat. $xh$ memiliki tanda bergantung sisi nol, sehingga bukan ekstrem.
19. Selisih simetris $h|h|+(-h)|-h|=0$, sehingga limit nol.
20. Selisih simetris langsung menghasilkan $4h^2$; limit $4$.
21. Di maksimum lokal, kedua nilai fungsi pada $a\pm h$ tidak melebihi $f(a)$. Pembilang tidak positif dan penyebut $h^2\gt 0$.
22. $f''(t)=6t$. Rumus memberi $\int_0^x6t(x-t)\,dt=x^3$.
23. Turunan ketiga $6$. Maka $R=(6/2)\int_1^x(x-t)^2dt=(x-1)^3$.
24. Dari bentuk yang dinormalisasi, $R_1(x)=x^2\int_0^1(1-u)e^{ux}du\gt 0$ untuk $x\ne0$.
25. $f''(t)=-1/(4t^{3/2})$; pada $[4,5]$ besar maksimal $1/32$. Batas $1/64$.
26. $|x-a|=1$, sehingga batas $6/2=3$.
27. $P_1=0$, sisa $x^2$. Karena $f''(\xi)=2$, bentuk $2x^2/2=x^2$ untuk setiap $\xi$.
28. Sisa aktual $8$. Bentuk Lagrange $6\xi(2)^2/2=12\xi$. Maka $\xi=2/3$.
29. Bentuk Cauchy $6\eta(2-\eta)2=12\eta(2-\eta)=8$. Persamaan setara $\eta^2-2\eta+2/3=0$. Kedua akar $1\pm1/\sqrt3$ berada dalam $(0,2)$ dan masing-masing memenuhi identitas.
30. Ketika $n$ genap, $n+1$ ganjil sehingga tanda negatif. Ketika $n$ ganjil, pangkat genap sehingga tanda positif.
31. $P_4=1-1+1/2-1/6+1/24=3/8$, batas $1/120$. Karena sisa orde empat pada $x\lt 0$ negatif, nilai fungsi berada di antara $3/8-1/120$ dan $3/8$.
32. $P_3=1-1/2+1/8-1/48=29/48$, batas $(1/2)^4/4!=1/384$. Sisa positif.
33. Untuk $n=6$, batas $3/7!=1/1680\lt 0.001$. Jadi orde enam cukup. Ini adalah jaminan, bukan klaim bahwa orde enam selalu paling kecil untuk semua titik.
34. Dengan memanfaatkan bahwa orde enam sama dengan orde lima, batas $1/7!=1/5040$.
35. Orde tiga sama dengan orde dua, sehingga batas $(1/2)^4/4!=1/384$.
36. $P_4=1-1/18+1/1944=1837/1944$. Galat maksimal $(1/3)^6/6!=1/524880$. Karena sisa negatif pada interval antara nol dan $1/3$, fungsi berada di $[1837/1944-1/524880,1837/1944]$.
37. Orde tujuh memberi batas $1/9!\approx2.76\cdot10^{-6}$, belum memenuhi. Orde sembilan memberi $1/11!\lt 10^{-6}$, sehingga cukup.
38. $P_3(x)=x-x^2/2+x^3/3$; pada $1/2$ hasil $5/12$.
39. Sisa negatif karena $n=3$ dan argumen positif. Batas $(1/2)^4/4=1/64$.
40. $x=-1/4$. $P_3=-1/4-1/32-1/192=-55/192$. Sisa negatif dengan batas $(1/4)^4/[4(3/4)]=1/768$.
41. $x=-1/2$, $n=5$. Batas $(1/2)^6/[6(1/2)]=1/192$.
42. $1/(1+t^2)=1-t^2+t^4/(1+t^2)$. Sisa $\int_0^x t^4/(1+t^2)\,dt$.
43. $P=1/2-1/24+1/160=223/480$. Batas $(1/2)^7/7=1/896$. Sisa negatif.
44. Suku sisa adalah $-\int_0^{-1/2}t^6/(1+t^2)\,dt$, positif karena orientasi terbalik.
45. Untuk $x=2$, pembilang $2^{2m+3}$ tumbuh eksponensial dan penyebut linear. Batas tersebut tidak menuju nol; ia tidak menjamin galat kecil.
46. Integral pendekatan $[x-x^3/3]_0^{1/2}=11/24$. Batas titik $x^4/2$, sehingga galat integral $\le\int_0^{1/2}x^4/2\,dx=1/320$.
47. Batas titik $\lvert x\rvert^4/24$. Batas integral $\int_0^1x^4/24\,dx=1/120$.
48. $M_0=8,M_2=2$ memberi batas $2\sqrt{8\cdot2}=8$.
49. Taylor orde satu pada $a$ memberi $f(x)-f(a)-f'(a)(x-a)=f''(\xi)(x-a)^2/2\gt 0$ jika $x\ne a$, dengan turunan kedua ada di interval dan memenuhi kondisi teorema.
50. Batas atas dapat terlalu longgar. Ia hanya menjamin hasil bila lebih kecil dari toleransi; jika lebih besar, galat aktual mungkin tetap kecil.
51. Fungsi $h$ yang bernilai $e^{-1/x^2}$ di luar nol dan nol di pusat mempunyai semua koefisien nol, tetapi nilainya positif di luar pusat.
52. Polinomial sinus ganjil: $-1841/3840$. Batas $1/645120$.
53. $|R_3(-0.2)|\le(1/5)^4/4!=1/15000$.
54. $\ln x$ terdefinisi dan halus di sekitar 1 dan 2, sehingga koefisiennya ada. Pusat nol tidak berada dalam domain, sehingga konstruksi Taylor di nol tidak berlaku.
55. Tidak. Gunakan $f(x)=2x|x|+x^2$. Turunan pertama di nol adalah nol. Selisih simetris kedua bernilai $2$, namun untuk $x\lt 0$, $f(x)=-x^2\lt 0=f(0)$, dan untuk $x\gt 0$, $f(x)=3x^2\gt 0$. Turunan kedua biasa berbeda pada dua sisi, sehingga tidak ada ekstrem lokal.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Gunakan definisi dan pemberian batas yang eksplisit. Jangan menganggap keberadaan deret tak hingga sebagai prasyarat polinomial Taylor.

1. Untuk $f(x)=x^5$ di pusat $a=1$, tentukan $P_{3,1}(x)$. Buktikan bahwa tidak ada polinomial lain berderajat paling tinggi tiga yang memiliki semua turunan hingga orde tiga sama di titik itu.
2. Jika $P,Q$ keduanya polinomial berderajat paling tinggi dua dengan $f-P=o((x-a)^2)$ dan $f-Q=o((x-a)^2)$, buktikan $P=Q$.
3. Tentukan ekstrem lokal $f(x)=7-2x^6+x^7$ di nol dengan pendekatan orde tinggi.
4. Berikan contoh fungsi mulus dengan seluruh turunan nol di pusat namun tanpa ekstrem lokal di sana. Jelaskan.
5. Turunkan rumus sisa integral melalui integrasi parsial dan jelaskan apa yang terjadi jika $x\lt a$.
6. Turunkan sisa Lagrange melalui fungsi $S(t)=f(x)-\sum_{k=0}^n f^{(k)}(t)(x-t)^k/k!$ dan teorema nilai rata-rata Cauchy.
7. Gunakan sisa Cauchy untuk $f(x)=x^3$, $a=0,n=2,x=1$ dan tentukan sebuah $\eta$ yang memenuhi identitas.
8. Perkirakan $e^{-1/3}$ dengan polinomial orde tiga dan berikan batas galat serta tandanya.
9. Perkirakan $\ln(2/3)$ melalui polinomial orde tiga $\ln(1+x)$ dan berikan batas galat menggunakan bentuk integral.
10. Tentukan polinomial sinus dengan derajat yang menjamin aproksimasi $\sin(1/3)$ mempunyai galat kurang dari $10^{-6}$. Evaluasi polinomial tersebut secara eksak.

## Pembahasan evaluasi

**1.** Koefisiennya dari turunan di satu: $1,5,10,10$. Jadi

```math
P_{3,1}(x)=1+5(x-1)+10(x-1)^2+10(x-1)^3.
```

Jika polinomial lain memiliki turunan yang sama sampai orde tiga, selisih keduanya memiliki nilai dan turunan hingga orde tiga nol di pusat. Menulis selisih sebagai jumlah pangkat $(x-1)^k$, setiap koefisien adalah turunannya yang bersesuaian dibagi $k!$, semuanya nol. Keunikan terbukti.

**2.** Andaikan $P-Q$ bukan nol dan pangkat terendah dengan koefisien tak nol adalah $k\le2$. Selisih dibagi $(x-a)^2$ tidak dapat menuju nol karena berperilaku sebagai konstanta bukan nol jika $k=2$, atau besarnya divergen jika $k\lt 2$. Tetapi dari hipotesis selisih tersebut adalah $o((x-a)^2)$. Kontradiksi.

**3.** $f(x)-7=x^6(-2+x)$. Turunan pertama yang tidak nol orde enam, dengan nilai $-2\cdot6!\lt 0$. Pangkat genap membuat $x^6\gt 0$ di luar nol, dan $-2+x\lt 0$ cukup dekat nol. Maka maksimum lokal ketat.

**4.** Ambil $g(x)=xe^{-1/x^2}$ jika $x\ne0$, dan $g(0)=0$. Setiap turunan pada $x\ne0$ adalah perpaduan suku pangkat $x$ dan $1/x$ dikali eksponensial, sehingga dengan induksi hasil bagi beda di nol menuju nol. Semua turunan di nol nol. Namun tanda $g(x)$ sama dengan tanda $x$, jadi bukan maksimum maupun minimum lokal.

**5.** Untuk $I_n=\int_a^x(x-t)^nf^{(n+1)}(t)\,dt/n!$, integrasi parsial memberi $I_n=I_{n-1}-(x-a)^n f^{(n)}(a)/n!$ untuk $n\ge1$. Karena $I_0=f(x)-f(a)$, induksi menghasilkan $I_n=f(x)-P_n(x)$. Ketika $x\lt a$, integral berorientasi terbalik dan rumus tetap sah; tidak boleh diganti dengan integral tak bertanda.

**6.** Evaluasi batas: $S(a)=R_{n,a}(x)$, $S(x)=0$. Diferensiasi jumlah berhingga dan pembatalan suku berturutan memberi $S'(t)=-f^{(n+1)}(t)(x-t)^n/n!$. Ambil $H(t)=(x-t)^{n+1}$. Teorema nilai rata-rata Cauchy memberi

```math
\frac{R_{n,a}(x)}{(x-a)^{n+1}}=
\frac{S'(\xi)}{H'(\xi)}=\frac{f^{(n+1)}(\xi)}{(n+1)!}.
```

Ini bentuk Lagrange, untuk suatu $\xi$ di interior antara pusat dan titik evaluasi.

**7.** Sisa aktual $1$ karena polinomial orde dua nol. Bentuk Cauchy memberi $6(1-\eta)^2(1)/2=3(1-\eta)^2$. Samakan dengan satu. Karena $\eta\in(0,1)$, pilih $\eta=1-1/\sqrt3$.

**8.** $P_3(-1/3)=1-1/3+1/18-1/162=58/81$. Batas sisa $\le(1/3)^4/4!=1/1944$. Tanda sisa positif karena turunan keempat eksponensial positif dan pangkat keempat positif.

**9.** $x=-1/3$, sehingga $P_3=-1/3-1/18-1/81=-65/162$. Sisa negatif dan batas integral

```math
|R_3(-1/3)|\le
\frac{(1/3)^4}{4(1-1/3)}=\frac1{216}.
```

Jadi nilai fungsi berada pada interval $[P_3-1/216,P_3]$.

**10.** Orde tiga memberi batas $(1/3)^5/5!=1/29160$, belum cukup. Orde lima memberi batas $(1/3)^7/7!=1/11022480\lt 10^{-6}$. Evaluasi

```math
P_5(1/3)=\frac13-\frac1{162}+\frac1{29160}=\frac{9541}{29160}.
```

Batas sisa menjamin pendekatan ini dalam toleransi.

### Kriteria penguasaan

Target minimal $32/40$. Ulangi soal 1–4 jika keunikan, orde kontak dan uji ekstrem belum dipahami. Ulangi soal 5–7 jika pusat $a$, titik evaluasi $x$, serta titik sisa $\xi$ masih tertukar. Soal 8–10 menuntut bukan hanya polinomial yang benar, tetapi juga sertifikat galat yang sah.

## Referensi dan audit cakupan

R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 20 hlm. 411–441: polinomial Taylor, pendekatan orde dan keunikan hlm. 411–420, remainder integral/Lagrange dan batas fungsi dasar hlm. 421–429, masalah tambahan mengenai sisa Cauchy, turunan simetris serta kendali turunan hlm. 430–441. R6 Mark Zegarelli, *Calculus II For Dummies* (2008), Bab 13 hlm. 283–304, terutama perbedaan polinomial hingga dan aproksimasi, serta batas sisa hlm. 300–304.

Klaim bahwa setiap deret Taylor yang konvergen harus sama dengan fungsi asal (R6 hlm. 301) tidak berlaku secara umum; contoh penyangkal berupa fungsi datar di atas memperjelas syarat tambahan. Contoh dan latihan baru; pembuktian sisa Cauchy dan Lagrange memakai pusat bergerak sebagaimana gagasan R4. Deret binomial umum, radius konvergensi, operasi deret pangkat dan pemecahan persamaan diferensial melalui pendekatan polinomial akan dikembangkan pada bagian terkait, bukan dinyatakan selesai di sini.
