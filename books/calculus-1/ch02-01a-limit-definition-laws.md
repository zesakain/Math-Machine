# Bab CI 2.1 A — Limit formal dan hukum limit

Prasyarat: nilai mutlak, pertidaksamaan, fungsi dan domain, logika kuantor, serta limit barisan pada Precalculus.

Dalam Bab ini kita akan membangun pengertian limit fungsi satu variabel. Kita tidak akan menganggap suatu limit ada hanya karena gambar atau beberapa nilai numerik terlihat meyakinkan. Kita akan memperoleh cara untuk membuktikan kapan suatu limit ada, bagaimana nilainya ditentukan, dan atas dasar apa hukum perhitungan limit boleh digunakan.

## 2.1 A.1 — Kedekatan yang dapat diuji

Misalkan suatu fungsi pengukuran telah dikalibrasi sebagai $f(t)=5t-2$. Ketika masukan mendekati $t=4$, keluaran terlihat mendekati $18$.

Seberapa dekat masukan harus dipilih agar galat keluaran lebih kecil daripada $0.01$?

```math
\lvert f(t)-18\rvert=5\lvert t-4\rvert.
```

Jika kita membatasi galat masukan di bawah $0.002$, pernyataan tersebut dijamin. Jika galat keluaran harus di bawah $10^{-6}$, kita tinggal memperkecil batas galat masukan menjadi $2\cdot10^{-7}$.

Perhatikan urutannya: **tentukan tuntutan pada keluaran terlebih dahulu**, baru cari batas masukan yang menjaminnya. Pilihan itu harus menangani semua masukan yang diizinkan, bukan hanya satu masukan yang berhasil.

Kata *limit* berasal dari bahasa Latin *limes*, batas. Namun, limit fungsi bukan selalu nilai maksimum, bukan penghalang yang tak pernah dilalui, dan bukan nilai yang selalu berada di ujung domain. Limit adalah nilai yang dapat dikendalikan dengan tuntutan kedekatan tertentu.

### Domain dan titik akumulasi

Ambil $D\subseteq\mathbb R$ dan fungsi $f:D\to\mathbb R$. Kita menyebut $a\in\mathbb R$ **titik akumulasi** (*accumulation point*, dari Latin *accumulare*, menghimpun) dari $D$ jika

```math
\forall r>0\ \exists x\in D:\quad 0<\lvert x-a\rvert<r.
```

Dengan kata lain, setiap lingkungan berlubang di sekitar $a$ mengandung setidaknya satu anggota $D$. Lingkungan berlubang berjari-jari $r$ adalah himpunan $(a-r,a+r)\setminus\{a\}$.

Contoh:

- $D=\mathbb R\setminus\{4\}$: angka $4$ adalah titik akumulasi meskipun $4$ bukan anggota $D$.
- $D=[0,\infty)$: angka $0$ adalah titik akumulasi dari titik-titik positif.
- $D=\{2\}\cup[5,6]$: angka $2$ bukan titik akumulasi. Untuk $r=1$, lingkungan berlubangnya kosong.
- $D=\{1/n:n\in\mathbb N,\ n\ge1\}$: angka $0$ adalah titik akumulasi, walaupun domainnya bukan interval.

Dalam Spivak, Ch. 5 umumnya menggunakan fungsi yang terdefinisi pada seluruh lingkungan berlubang. Kita memakai konvensi limit relatif terhadap $D$, yang mencakup kasus tersebut serta domain seperti akar dan barisan. Jika kedua sisi harus tersedia, Bab 2.1 B akan menjelaskan kapan pendekatan kiri dan kanan masing-masing ada.

Syarat titik akumulasi mencegah kebenaran kosong (*vacuous truth*). Jika kita membiarkan titik terisolasi tanpa syarat, implikasi definisi limit bisa selalu benar untuk setiap calon $L$, karena tidak ada $x$ yang memenuhi premis. Akibatnya, kita kehilangan ketunggalan limit.

### Definisi epsilon–delta

Huruf Yunani $\varepsilon$ (epsilon) dan $\delta$ (delta) adalah nama huruf, bukan nama besaran fisik khusus. Di sini epsilon menyatakan toleransi positif pada keluaran; delta menyatakan radius positif pada masukan.

Definisi:

```math
\lim_{\substack{x\to a\\x\in D}}f(x)=L
```

berarti $a$ adalah titik akumulasi $D$, dan

```math
\forall\varepsilon>0\ \exists\delta>0\ \forall x\in D:
\quad 0<\lvert x-a\rvert<\delta
\Longrightarrow \lvert f(x)-L\rvert<\varepsilon.
```

Notasi di bawah tanda limit sering disingkat menjadi $x\to a$ jika domain sudah jelas. Istilah *epsilon–delta* menyebut struktur kuantor, bukan satu formula khusus untuk memilih $\delta$.

Bacalah sebagai sebuah tantangan:

1. Lawan boleh menentukan sembarang toleransi $\varepsilon>0$.
2. Kita harus menentukan satu $\delta>0$, boleh bergantung pada $\varepsilon$, $a$, dan fungsi yang sedang dipelajari.
3. Setelah $\delta$ ditentukan, lawan boleh mengambil **sembarang** $x\in D$ dalam lingkungan berlubang.
4. Keluaran harus memenuhi tuntutan yang sama untuk setiap pilihan tersebut.

Delta tidak harus terbesar dan tidak harus tunggal. Jika suatu delta bekerja, setiap delta positif yang lebih kecil juga bekerja. Delta tidak boleh dipilih ulang hanya karena kita melihat sebuah $x$ yang menyulitkan.

Garis vertikal $a-\delta$ dan $a+\delta$ membentuk jendela masukan. Garis horizontal $L-\varepsilon$ dan $L+\varepsilon$ membentuk pita keluaran. Grafik dalam jendela berlubang harus berada di dalam pita keluaran.

Kedekatan bukan perjalanan yang benar-benar dilakukan variabel $x$. Di garis nyata tidak ada bilangan berikutnya yang langsung menyusul suatu bilangan. Definisi ini adalah pernyataan statis yang dapat diperiksa; inspirasi gerak tidak digunakan sebagai premis pembuktian. Ini adalah alasan epistemologis penting dari pembahasan Courant–Robbins, VI §3, hlm. 305–307.

### Nilai pada pusat

Misalkan

```math
f(x)=
\begin{cases}
2x+1,&x\ne3,\\
-8,&x=3.
\end{cases}
```

Untuk $x\ne3$ berlaku $\lvert f(x)-7\rvert=2\lvert x-3\rvert$. Jadi $\delta=\varepsilon/2$ membuktikan limit $7$, meskipun $f(3)=-8$.

Anda dapat mengganti $-8$ dengan bilangan apa pun, atau menghapus titik $3$ dari domain. Limit tetap sama. Sebaliknya, nilai limit boleh dicapai sebelum masukan mencapai pusat, misalnya pada fungsi konstan.

**Jangan menyamakan** $0<\lvert x-a\rvert$ dengan $0<\lvert f(x)-L\rvert$. Syarat pertama menyingkirkan satu masukan; syarat kedua tidak ada dalam definisi.

**Rujukan:** R4, Bab 5, hlm. 90–99 dan 105–106 (konstruksi definisi, nilai di pusat, batas domain); R7, VI §3, hlm. 303–307 (hubungan limit barisan dan fungsi, makna statis definisi).

## 2.1 A.2 — Kuantor, ketunggalan dan penyangkalan

### Bentuk setara dan bentuk yang keliru

Kita boleh mengganti tuntutan keluaran $\lvert f(x)-L\rvert<\varepsilon$ dengan $\lvert f(x)-L\rvert\le\varepsilon$. Arah pertama langsung. Untuk arah sebaliknya, gunakan tuntutan lemah dengan $\varepsilon/2$, sehingga galat menjadi lebih kecil atau sama dengan $\varepsilon/2<\varepsilon$.

Faktor konstan positif pada toleransi juga tidak mengubah definisi: jika tuntutan galat $c\varepsilon$ selalu dapat dipenuhi untuk $c>0$, pilih toleransi internal $\varepsilon/c$ untuk memperoleh tuntutan asli.

Kita boleh mengubah $\lvert x-a\rvert<\delta$ menjadi $\lvert x-a\rvert\le\delta$ pada definisi, sambil tetap mengecualikan pusat: gunakan radius setengah dari radius asli.

Tetapi pertukaran kuantor tidak selalu sah. Misalnya, jika seseorang meminta "untuk setiap $\delta>0$ ada $\varepsilon>0$ sehingga galat kecil di jendela itu," fungsi konstan $f(x)=100$ akan memenuhi pernyataan itu dengan $L=0$ dan $\varepsilon=101$, padahal limitnya bukan nol.

Implikasi terbalik juga tidak setara. Syarat keluaran yang kecil belum tentu menentukan masukan mendekati pusat; suatu fungsi dapat bernilai $L$ di seluruh domain. Bahkan jika keluaran tidak pernah mendekati $L$, implikasi terbalik bisa benar karena premis kosong.

### Limit tunggal

*Ketunggalan* (*uniqueness*, Latin *unicus*, satu-satunya) berarti paling banyak satu nilai mungkin memenuhi definisi.

Andaikan $L$ dan $M$ keduanya limit $f$ di $a$ dan $L\ne M$. Pilih

```math
\varepsilon=\frac{\lvert L-M\rvert}{3}>0.
```

Dari dua definisi, kita memperoleh $\delta_L,\delta_M>0$. Ambil $\delta=\min(\delta_L,\delta_M)$. Karena $a$ adalah titik akumulasi, terdapat suatu $x\in D$ dengan $0<\lvert x-a\rvert<\delta$.

Ketaksamaan segitiga menghasilkan

```math
\begin{aligned}
\lvert L-M\rvert
&\le\lvert L-f(x)\rvert+\lvert f(x)-M\rvert\\
&<2\varepsilon
=\tfrac23\lvert L-M\rvert.
\end{aligned}
```

Kontradiksi. Karena itu $L=M$. Bukti ini menerangkan mengapa kita dapat memperlakukan limit yang ada sebagai suatu bilangan tunggal.

### Cara menyangkal calon limit

Negasi dari pernyataan limit $L$, dengan $a$ titik akumulasi tetap, adalah

```math
\exists\varepsilon_0>0\ \forall\delta>0\ \exists x\in D:
\quad 0<\lvert x-a\rvert<\delta
\quad\text{dan}\quad
\lvert f(x)-L\rvert\ge\varepsilon_0.
```

Tidak cukup memperlihatkan bahwa beberapa delta pilihan gagal. Harus ada satu toleransi yang tidak bisa dijamin oleh **delta mana pun**.

Contoh: calon limit $0$ untuk $f(x)=4$ di $a=2$ salah. Ambil $\varepsilon_0=2$. Untuk setiap $\delta>0$, pilih $x=2+\delta/2$; galatnya selalu $4\ge2$.

Ini hanya menyangkal calon $0$, bukan menyangkal keberadaan limit. Limit fungsi itu sebenarnya $4$.

Untuk contoh limit tidak ada, definisikan $f(x)=-2$ untuk $x<0$ dan $f(x)=4$ untuk $x>0$. Ambil sembarang calon $L$. Setidaknya salah satu dari $\lvert L+2\rvert$ atau $\lvert L-4\rvert$ tidak kurang dari $3$ (ketaksamaan segitiga). Dalam setiap jendela berlubang, ambil titik pada sisi dengan galat tersebut, misalnya $-\delta/2$ atau $\delta/2$. Jadi untuk $\varepsilon_0=3$ setiap $\delta$ gagal.

Karena argumennya berlaku untuk **semua** calon $L$, tidak ada limit real hingga.

**Rujukan:** R4, Bab 5, hlm. 98–102, soal 25–26 hlm. 111. Contoh dan susunan pembuktian di atas ditulis ulang secara orisinal.

## 2.1 A.3 — Menemukan delta secara langsung

Gunakan galat keluaran, bukan tebakan tentang nilai delta.

### Fungsi linear

Untuk $f(x)=7x+4$ di $a=-1$, calon limitnya $-3$. Kita hitung

```math
\lvert 7x+4-(-3)\rvert
=7\lvert x+1\rvert.
```

Untuk setiap $\varepsilon>0$, pilih $\delta=\varepsilon/7$. Jika $0<\lvert x+1\rvert<\delta$, maka galat kurang dari $7\delta=\varepsilon$.

Untuk fungsi $mx+b$ dengan $m=0$, cukup pilih $\delta=1$: galat selalu nol. Rumus $\varepsilon/\lvert m\rvert$ tidak digunakan ketika $m=0$.

### Polinomial: batasi faktor tambahan

Buktikan $\lim_{x\to -2}x^3=-8$.

```math
\lvert x^3+8\rvert
=\lvert x+2\rvert\,\lvert x^2-2x+4\rvert.
```

Faktor kedua bergantung pada $x$. Jangan menjadikan delta bergantung pada $x$. Sebaliknya, kita membuatnya **terbatas secara lokal**, yaitu memiliki batas tetap dalam jendela masukan.

Syarat awal $\lvert x+2\rvert<1$ memberi $\lvert x\rvert<3$. Maka

```math
\lvert x^2-2x+4\rvert
\le \lvert x\rvert^2+2\lvert x\rvert+4<19.
```

Pilih $\delta=\min(1,\varepsilon/19)$. Saat $0<\lvert x+2\rvert<\delta$, galat kurang dari $19\delta\le\varepsilon$.

Untuk $x^n$ dekat $a$, mulai dengan $\lvert x-a\rvert<1$ sehingga $\lvert x\rvert<\lvert a\rvert+1$. Dengan identitas selisih pangkat,

```math
x^n-a^n=(x-a)\sum_{k=0}^{n-1} x^{n-1-k}a^k.
```

Setiap suku dalam jumlah nilai mutlak dibatasi oleh $(\lvert a\rvert+1)^{n-1}$. Karenanya untuk $n\ge1$,

```math
\delta=\min\left(1,\frac{\varepsilon}{n(\lvert a\rvert+1)^{n-1}}\right)
```

adalah pilihan yang bekerja. Rumus itu tidak selalu paling besar; kita hanya membutuhkan satu pilihan yang sah.

### Pecahan: jaga penyebut menjauh dari nol

Buktikan $\lim_{x\to -4}3/x=-3/4$. Galatnya

```math
\left\lvert\frac3x+\frac34\right\rvert
=\frac{3\lvert x+4\rvert}{4\lvert x\rvert}.
```

Kita harus mengendalikan penyebut dari bawah. Jika $\lvert x+4\rvert<2$ maka $\lvert x\rvert>2$.

Ambil $\delta=\min(2,8\varepsilon/3)$. Galat kurang dari $3\delta/8\le\varepsilon$.

Secara umum, untuk $g(x)=1/x$ dan $a\ne0$, gunakan $\lvert x-a\rvert<\lvert a\rvert/2$, lalu $\lvert x\rvert>\lvert a\rvert/2$. Galat $1/x-1/a$ dibatasi ketat oleh $2\lvert x-a\rvert/\lvert a\rvert^2$. Pilihan sah adalah

```math
\delta=\min\left(\frac{\lvert a\rvert}{2},
\frac{\varepsilon\lvert a\rvert^2}{2}\right).
```

### Akar: gunakan domain atau pasangan sekawan

Pada $D=[0,\infty)$, $\lim_{x\to 0,\ x\in D}\sqrt{x}=0$. Jika $0<x<\varepsilon^2$ maka $\sqrt{x}<\varepsilon$. Pilih $\delta=\varepsilon^2$.

Untuk pusat positif, misalnya $a=9$, gunakan pasangan sekawan:

```math
\left\lvert\sqrt{x}-3\right\rvert
=\frac{\lvert x-9\rvert}{\sqrt{x}+3}
\le\frac{\lvert x-9\rvert}{3}.
```

Dengan $x\in D$, $\delta=3\varepsilon$ sudah cukup. Bila dikehendaki jendela penuh yang positif, pilih $\min(4,3\varepsilon)$.

### Osilasi yang diredam

*Osilasi* berasal dari Latin *oscillare*, berayun. Nilai $\cos(2/x)$ berayun tanpa mendekati satu bilangan di sekitar nol. Namun untuk $x\ne0$,

```math
\lvert x^2\cos(2/x)\rvert\le x^2.
```

Untuk setiap epsilon positif, $\delta=\sqrt{\varepsilon}$ membuktikan bahwa $x^2\cos(2/x)$ berlimit nol.

Tidak perlu membuktikan limit $\cos(2/x)$ lebih dahulu. Informasi terbatas $-1\le\cos(2/x)\le1$ sudah memadai. Pembuktian sistematis fenomena tanpa limit disusul dalam Bab 2.1 B.

### Cara merencanakan pembuktian

Analisis biasanya mundur: mulai dari galat yang ingin dijadikan kecil, faktorkan atau batasi, lalu temukan calon delta. Penulisan bukti berjalan maju: ambil $\varepsilon>0$, tetapkan delta positif, ambil sembarang $x$ yang memenuhi syarat, lalu simpulkan galat.

Uji angka dapat membantu memeriksa pilihan delta, tetapi tidak menggantikan kuantor universal.

**Rujukan:** R4, Bab 5, hlm. 92–96, 104–105, soal 3 hlm. 108; R7, VI §3, hlm. 303–305 (pencarian radius eksplisit). Identitas aljabar dari Basic Math digunakan sebagai prasyarat.

## 2.1 A.4 — Prinsip lokal, substitusi dan variabel terikat

### Prinsip lokal

Istilah *lokal* berasal dari Latin *locus*, tempat; dalam kasus limit, cukup mengetahui perilaku fungsi pada lingkungan berlubang yang tertentu.

Misalkan $f,g$ mempunyai domain yang sama dekat $a$ dan pada suatu radius $r>0$ memenuhi $f(x)=g(x)$ untuk $0<\lvert x-a\rvert<r$. Andaikan $f$ berlimit $L$ dengan radius $\delta_f$ untuk toleransi tertentu. Pilih $\delta=\min(r,\delta_f)$. Karena $f(x)=g(x)$ di jendela ini, $g$ juga berlimit $L$. Arah sebaliknya identik.

Contoh:

```math
\lim_{x\to5}\frac{x^2-25}{x-5}
=\lim_{x\to5}(x+5)=10.
```

Pembatalan faktor sah hanya saat $x\ne5$. Ini tidak membuat pecahan semula terdefinisi di $5$.

### Variabel terikat dan penggeseran

Nama variabel di bawah tanda limit adalah variabel terikat (*bound variable*): menggantinya dengan nama baru tidak mengubah nilai limit, selama tidak bertabrakan dengan parameter lain. Dalam $\lim_{x\to a}(x+u^2)$, $u$ adalah parameter tetap; dalam $\lim_{u\to a}(x+u^2)$, $x$ tetap.

Dengan $h=x-a$ dan domain $D-a$,

```math
\lim_{x\to a}f(x)=\lim_{h\to0}f(a+h)
```

dalam arti keberadaan dan kesamaan nilai pada kedua sisi setara. Alasannya $\lvert h\rvert=\lvert x-a\rvert$; radius yang sama bekerja pada kedua sisi. Begitu juga $f(x)\to L$ tepat ketika $f(x)-L\to0$; galat kedua pernyataan persis sama.

Untuk $b\ne0$, perubahan $u=bh$ dari $h$ menuju nol memberi $\lvert u\rvert=\lvert b\rvert\lvert h\rvert$ dan memetakan kedua lingkungan berlubang satu-ke-satu. Jadi jika $f(u)\to L$ saat $u\to0$ maka $f(bh)\to L$. Sebaliknya, gunakan $h=u/b$. Radius berubah dengan faktor $\lvert b\rvert$.

Jika $f(u)/u\to M$, maka untuk $b\ne0$,

```math
\frac{f(bh)}h=b\frac{f(bh)}{bh}\longrightarrow bM.
```

Jika $b=0$, pembatalan itu tidak berlaku. $f(0)/h$ berlimit nol bila $f(0)=0$; bila $f(0)\ne0$ tidak berlimit real hingga; bila $f(0)$ tidak terdefinisi, ungkapannya sendiri tidak terdefinisi.

### Substitusi pangkat

Untuk $u=h^3$, relasi $\lvert u\rvert=\lvert h\rvert^3$ dan invers akar kubik membawa setiap $u\ne0$ kecil ke $h\ne0$ kecil. Jika $f$ memiliki domain $\mathbb R$ (atau kita mengangkut domain dengan tepat), maka

```math
\lim_{u\to0}f(u)=\lim_{h\to0}f(h^3).
```

Radius pada arah pertama adalah akar kubik radius semula. Pada arah balik, gunakan kubik radius. Ini kesetaraan keberadaan dan nilai limit.

Untuk $u=h^2$, nilai negatif tidak pernah dikunjungi. Misalkan $f(u)=-3$ untuk $u<0$ dan $f(u)=2$ untuk $u>0$. Limit $f(h^2)$ adalah $2$, tetapi limit dua sisi $f(u)$ di nol tidak ada. Substitusi yang tidak mencakup titik dari kedua sisi kehilangan informasi.

**Rujukan:** R4, Bab 5, hlm. 101–102 dan soal 9–11, 14 hlm. 109. Penyesuaian domain di atas menggunakan konvensi relatif yang sudah diperkenalkan.

## 2.1 A.5 — Hukum limit dan pembuktiannya

Hukum limit bukan aturan yang dibenarkan karena berhasil pada sejumlah contoh. Ia adalah teorema yang mengikuti definisi. Sepanjang bagian ini, fungsi $f,g$ berbagi domain $D$ secara lokal, $a$ titik akumulasi, dan

```math
\lim_{x\to a}f(x)=L,\qquad
\lim_{x\to a}g(x)=M.
```

### Jumlah, selisih, dan kelipatan

Untuk setiap $\varepsilon>0$, masing-masing fungsi mempunyai jendela di mana galatnya kurang dari $\varepsilon/2$. Ambil radius minimum kedua jendela.

Ketaksamaan segitiga memberi

```math
\begin{aligned}
\lvert(f+g)(x)-(L+M)\rvert
&\le\lvert f(x)-L\rvert+\lvert g(x)-M\rvert\\
&<\varepsilon.
\end{aligned}
```

Selisih identik dengan mengganti tanda pada suku kedua. Untuk konstanta $c\ne0$, tuntut galat $f$ lebih kecil dari $\varepsilon/\lvert c\rvert$; untuk $c=0$ galat nol. Jadi

```math
\lim(f\pm g)=L\pm M,\qquad \lim(cf)=cL.
```

### Keterbatasan lokal

Karena limit $f$ ada, untuk toleransi $1$ terdapat radius $r>0$ sehingga $\lvert f(x)-L\rvert<1$. Dengan ketaksamaan segitiga,

```math
\lvert f(x)\rvert<\lvert L\rvert+1.
```

Ini disebut **keterbatasan lokal** (*local boundedness*): suatu batas hingga berlaku di lingkungan berlubang. Batas tersebut tidak harus berlaku di seluruh domain. Fungsi $1/x$ terbatas lokal dekat $a=2$, tetapi tidak terbatas pada seluruh domainnya.

### Hasil kali

Untuk produk, kita harus mengendalikan dua jenis galat dan satu faktor tambahan. Tulis

```math
f(x)g(x)-LM=f(x)(g(x)-M)+M(f(x)-L).
```

Ambil jendela keterbatasan lokal $\lvert f(x)\rvert<\lvert L\rvert+1$. Perkecil jendela agar

```math
\lvert g(x)-M\rvert<
\frac{\varepsilon}{2(\lvert L\rvert+1)},\qquad
\lvert f(x)-L\rvert<
\frac{\varepsilon}{2(\lvert M\rvert+1)}.
```

Kedua syarat dan keterbatasan lokal berlaku bersamaan jika radiusnya minimum ketiga radius. Maka

```math
\begin{aligned}
\lvert f(x)g(x)-LM\rvert
&\le\lvert f(x)\rvert\lvert g(x)-M\rvert
+\lvert M\rvert\lvert f(x)-L\rvert\\
&<\varepsilon.
\end{aligned}
```

Hasil kali berlimit $LM$. Angka $1$ yang ditambahkan pada penyebut menghindari pembagian nol, serta memberi batas yang mudah digunakan.

### Kebalikan dan hasil bagi

Jika $M\ne0$, ambil radius yang membuat $\lvert g(x)-M\rvert<\lvert M\rvert/2$. Ketaksamaan segitiga terbalik memberi

```math
\lvert g(x)\rvert\ge\lvert M\rvert-\lvert g(x)-M\rvert
>\frac{\lvert M\rvert}{2}.
```

Jadi $g(x)\ne0$ secara lokal. Kita boleh membentuk kebalikannya, dan

```math
\left\lvert\frac{1}{g(x)}-\frac1M\right\rvert
=\frac{\lvert g(x)-M\rvert}{\lvert g(x)\rvert\lvert M\rvert}
<\frac{2\lvert g(x)-M\rvert}{\lvert M\rvert^2}.
```

Perkecil radius agar $\lvert g(x)-M\rvert<\varepsilon\lvert M\rvert^2/2$. Maka $1/g$ berlimit $1/M$. Dari hukum produk,

```math
\lim\frac{f(x)}{g(x)}=\frac LM,\qquad M\ne0.
```

Perhatikan bahwa teorema membuktikan pula penyebut aman di jendela yang cukup kecil. Jika $M=0$, teorema tidak menyimpulkan apa pun tentang hasil bagi.

Contoh pada $x\to0$:

- $x^2/x=x$ untuk $x\ne0$, limitnya nol.
- $x/x=1$ untuk $x\ne0$, limitnya satu.
- $1/x$ tidak punya limit real hingga.
- $x\cos(1/x)/x=\cos(1/x)$ tetap berosilasi.

Jadi tulisan $0/0$ bukan sebuah nilai limit; itu memberi tanda bahwa substitusi atas kedua limit secara terpisah tidak menentukan hasil.

### Polinomial dan rasional

Dari definisi mudah dibuktikan limit fungsi konstan $c$ adalah $c$, dan limit fungsi identitas $x$ di $a$ adalah $a$, dengan delta masing-masing $1$ dan $\varepsilon$. Hukum produk berulang memberikan limit pangkat bulat nonnegatif. Hukum jumlah menggabungkannya menjadi

```math
\lim_{x\to a}\sum_{k=0}^n c_kx^k
=\sum_{k=0}^n c_ka^k.
```

Jika $P,Q$ polinomial dan $Q(a)\ne0$, hukum hasil bagi berlaku. Bila $Q(a)=0$, coba faktorisasi atau pasangan sekawan, lalu gunakan prinsip lokal. Jangan menghapus batas domain pada fungsi semula.

Contoh:

```math
\begin{aligned}
\lim_{x\to4}\frac{\sqrt{x+5}-3}{x-4}
&=\lim_{x\to4}\frac{1}{\sqrt{x+5}+3}\\
&=\frac16.
\end{aligned}
```

Pembatalan berlaku saat $x\ne4$ dan $x+5\ge0$. Limit akar diperoleh dari estimasi sekawan seperti sebelumnya. Penyebut baru mendekati $6\ne0$, sehingga hukum hasil bagi sah.

### Menggabungkan radius yang telah diketahui

Anda memperoleh dua sertifikat: jika $0<\lvert x-a\rvert<\eta^2$, galat $f$ dari $L=3$ kurang dari $\eta$, dan jika $0<\lvert x-a\rvert<\eta/4$, galat $g$ dari $M=2$ kurang dari $\eta$.

Untuk menjamin galat jumlah kurang dari $\varepsilon$, pasangkan tuntutan $\eta=\varepsilon/2$ pada masing-masing, lalu pilih

```math
\delta=\min\left(\frac{\varepsilon^2}{4},\frac{\varepsilon}{8}\right).
```

Ini memperlihatkan bahwa bukti teorema menghasilkan prosedur menyusun radius, bukan sekadar angka limit.

### Apakah aturan bisa dibalik?

Jika limit $f$ dan limit $f+g$ ada, limit $g=(f+g)-f$ ada. Jika hanya limit $f$ ada sedangkan limit $g$ tidak, jumlah tidak mungkin mempunyai limit hingga, karena seandainya ada, pengurangan tersebut akan memberi kontradiksi.

Untuk produk, bila limit $f$ ada dan **tidak nol**, serta limit $fg$ ada, limit $g$ ada: bagi produk oleh $f$ di jendela yang penyebutnya aman. Kondisi tidak nol tidak boleh dihapus. Misalnya $f(x)=x$, $g(x)=\cos(1/x)$, produknya berlimit nol, tetapi $g$ tidak.

Dua fungsi tanpa limit masih dapat memiliki jumlah atau produk dengan limit. Gunakan $g(x)=1$ untuk $x>0$ dan $g(x)=-1$ untuk $x<0$; $g+(-g)=0$ dan $g^2=1$.

**Rujukan:** R4, Bab 5, hlm. 102–105, lemma dan Teorema 2, soal 1–3, 6–8, 18, 21 hlm. 107–111. Latihan trig khusus dan fungsi patologis lanjutan belum diklaim selesai dalam bagian ini.

## 2.1 A.6 — Urutan, teorema apit dan nilai mutlak

### Hukum urutan

Misalkan $f(x)\le g(x)$ pada suatu lingkungan berlubang dan kedua limit ada. Maka $L\le M$.

Bukti dengan kontradiksi: andaikan $L>M$. Pilih $\varepsilon=(L-M)/3>0$. Untuk $x$ cukup dekat dengan $a$,

```math
f(x)>L-\varepsilon>M+\varepsilon>g(x),
```

bertentangan dengan hipotesis. Titik semacam itu ada karena syarat akumulasi.

Namun $f(x)<g(x)$ di jendela tidak menjamin $L<M$. Contoh: $0<x^2$ untuk $x\ne0$, tetapi kedua limit di nol adalah nol.

Sebaliknya, apabila $L<M$, bukti serupa dengan $\varepsilon=(M-L)/3$ menunjukkan $f(x)<g(x)$ di jendela cukup kecil. Sebagai kasus khusus, limit positif menjamin nilai fungsi positif dekat pusat.

### Teorema apit

*Teorema apit* (*squeeze theorem*) menyebut argumen pembatasan dari bawah dan atas. Misalkan pada suatu lingkungan berlubang

```math
p(x)\le f(x)\le q(x),\qquad \lim p(x)=\lim q(x)=L.
```

Untuk toleransi $\varepsilon>0$ pilih dua radius dari limit pembatas. Di jendela minimum kedua radius dan radius keberlakuan pertidaksamaan,

```math
L-\varepsilon<p(x)\le f(x)\le q(x)<L+\varepsilon.
```

Jadi $\lvert f(x)-L\rvert<\varepsilon$, yang membuktikan limit $f$ adalah $L$. Hipotesis kedua pembatas berlimit sama sangat penting; tanpa kesamaan, pita keluaran tidak harus menyempit menuju satu titik.

Contoh:

```math
-4x^2\le x^2(1+3\sin(5/x))\le4x^2\quad(x\ne0).
```

Kedua pembatas menuju nol, sehingga fungsi tengah juga menuju nol.

### Terbatas dikali menghilang

Jika $g(x)\to0$ dan $\lvert f(x)\rvert\le C$ secara lokal dengan $C\ge0$, maka $f(x)g(x)\to0$.

Bila $C=0$, produknya nol lokal. Bila $C>0$, tuntut $\lvert g(x)\rvert<\varepsilon/C$. Lalu galat produk kurang dari $\varepsilon$. Tidak diperlukan keberadaan limit $f$. Ini lebih umum daripada menerapkan hukum hasil kali biasa.

### Nilai mutlak, maksimum, minimum

Ketaksamaan segitiga terbalik memberi

```math
\bigl\lvert\,\lvert f(x)\rvert-\lvert L\rvert\,\bigr\rvert
\le\lvert f(x)-L\rvert.
```

Jika $f\to L$, radius dari limit $f$ juga membuktikan $\lvert f\rvert\to\lvert L\rvert$. Sebaliknya tidak selalu berlaku bila limit nilai mutlak positif: fungsi tanda memiliki nilai mutlak $1$, tetapi tidak berlimit di nol. Jika nilai mutlak berlimit nol, maka $\lvert f(x)-0\rvert=\lvert f(x)\rvert$ membuktikan $f\to0$.

Identitas aljabar berikut berlaku untuk setiap dua bilangan real $u,v$:

```math
\max(u,v)=\frac{u+v+\lvert u-v\rvert}{2},\qquad
\min(u,v)=\frac{u+v-\lvert u-v\rvert}{2}.
```

Buktikan dengan memisahkan kasus $u\ge v$ dan $u<v$. Jika $f\to L$ dan $g\to M$, hukum jumlah, selisih, kelipatan serta nilai mutlak kemudian memberi

```math
\lim\max(f,g)=\max(L,M),\qquad
\lim\min(f,g)=\min(L,M).
```

### Peta kesalahan umum

- Menghitung sejumlah sampel bukan bukti limit.
- Menetapkan $x=a$ dalam definisi menghilangkan justru kasus fungsi berlubang yang penting.
- Memilih $\delta$ setelah melihat $x$ melanggar urutan kuantor.
- Radius tidak harus optimal dan tidak harus memiliki rumus tertutup.
- Membagi oleh nilai yang mendekati nol tidak diizinkan oleh hukum hasil bagi.
- Kesamaan lokal setelah pembatalan tidak memperluas domain awal.
- Suatu batas atas tetap pada fungsi bukan berarti fungsi tersebut punya limit.
- Tanda ketat tidak selalu bertahan di bawah limit.

**Rujukan:** R4, Bab 5, soal 12–13, 16, 18, 21 hlm. 109–111. R7, VI §3, hlm. 307–309 juga memakai pertidaksamaan apit untuk limit trig, yang akan dibuktikan lengkap dalam Bab 2.1 B.

## Latihan bertingkat

Kerjakan sendiri sebelum membuka kunci. Untuk soal pembuktian, tulis kuantor, radius yang dipilih, dan ketaksamaan yang berlaku untuk setiap masukan yang memenuhi syarat.

### A — Definisi dan logika

1. Apakah $3$ titik akumulasi $D=\{3\}\cup[7,9]$?
2. Apakah $3$ titik akumulasi $D=(3,8)$?
3. Tentukan apakah $0$ titik akumulasi $D=\{2/n:n\ge1\}$.
4. Apa masalah jika limit relatif di titik terisolasi didefinisikan tanpa syarat akumulasi?
5. Jika $f(x)=6x-2$ untuk $x\ne1$ dan $f(1)=20$, tentukan limit di 1 dan delta.
6. Tunjukkan limit fungsi konstan $-7$ di setiap titik akumulasi domainnya.
7. Apakah harus $f(x)\ne L$ pada setiap lingkungan berlubang? Jelaskan.
8. Tuliskan negasi definisi limit $L=5$ di $a=2$ pada $D=\mathbb R$.
9. Sangkal calon limit 8 untuk $f(x)=10$ di 0.
10. Fungsi berharga 3 di kiri nol dan 7 di kanan nol. Buktikan tidak ada limit dua sisi hingga.
11. Apakah ketunggalan limit bisa dibuktikan dengan epsilon $\lvert L-M\rvert/2$?
12. Buktikan bentuk definisi dengan galat keluaran $\le 2\varepsilon$ setara dengan bentuk baku.
13. Buat kontra-contoh klaim: jika suatu delta bekerja untuk epsilon, setengah delta pasti bekerja untuk setengah epsilon.
14. Buktikan definisi menggunakan $0<\lvert x-a\rvert\le\delta$ setara dengan bentuk baku.
15. Berikan kontra-contoh implikasi terbalik: $\lvert f(x)-L\rvert<\varepsilon$ menjamin $0<\lvert x-a\rvert<\delta$.
### B — Radius eksplisit

16. Cari delta untuk limit $4x-1$ di $a=3$.
17. Cari delta untuk limit $-9x+2$ di $a=-2$.
18. Buktikan $\lim_{x\to4}x^2=16$ dengan radius awal 2.
19. Buktikan $\lim_{x\to1}(x^2+4x)=5$.
20. Buktikan $\lim_{x\to0}x^4=0$ langsung.
21. Cari radius untuk $x^5$ di $a=2$ menggunakan faktor pangkat umum.
22. Buktikan $\lim_{x\to3}2/x=2/3$ langsung.
23. Buktikan $\lim_{x\to -1}5/x=-5$.
24. Buktikan limit $\sqrt{x}$ di 16 secara relatif.
25. Tentukan delta untuk $\sqrt{2x}$ di 0 pada $[0,\infty)$.
26. Buktikan limit $\lvert x\rvert^{1/3}$ di 0.
27. Buktikan limit $3x\sin(4/x)$ di 0.
28. Buktikan limit $(x-2)^4\cos(1/(x-2))$ di 2.
29. Buktikan limit $x/(5+\sin(2/x))$ di nol.
### C — Prinsip lokal dan substitusi

30. Hitung limit $(x^2-36)/(x-6)$ di 6 dan sebutkan domain fungsi asal.
31. Hitung limit $(x^3+27)/(x+3)$ di $-3$.
32. Hitung limit $(x^4-16)/(x-2)$ di 2.
33. Hitung limit $(\sqrt{x+7}-4)/(x-9)$ di 9.
34. Hitung limit $(1-\sqrt{1-4x^2})/x^2$ di 0.
35. Tuliskan $\lim_{x\to-5}f(x)$ sebagai limit $h\to0$.
36. Jika $\lim_{u\to0}f(u)=9$, berapa limit $f(-6h)$ saat $h\to0$?
37. Jika $\lim_{u\to0} f(u)/u=-2$, berapa limit $f(7h)/h$?
38. Jika $f(0)=5$ tetapi $f(u)/u\to3$ saat $u\to0$, apakah $f(0h)/h\to0$?
39. Jika $\lim_{h\to0}f(h^3)=6$, simpulkan tentang $f(u)$ di 0 dengan domain $\mathbb R$.
40. Buat fungsi $f$ agar $f(h^2)$ berlimit 8 tetapi $f(u)$ tidak punya limit di nol.
### D — Hukum aljabar

41. Diketahui $f\to-4$, $g\to3$. Tentukan limit $2f-5g$.
42. Dengan data yang sama, tentukan limit $(f^2+g)/(g-f)$.
43. Diketahui $f\to -9$. Beri batas lokal nilai mutlak $f$.
44. Diketahui $g\to -6$. Buktikan kebalikannya terdefinisi dekat pusat.
45. Sertifikat $f\to1$: radius $\eta/3$ untuk galat kurang dari $\eta$; $g\to4$: radius $\eta^2$. Susun radius jumlah.
46. Jika limit $f+g$ adalah 12, limit $f$ adalah −1, tentukan limit $g$.
47. Jika $fg\to10$, $f\to-2$, tentukan limit $g$.
48. Beri contoh $f\to0$ dan $fg\to0$, tetapi $g$ tanpa limit.
### E — Urutan dan apit

49. Jika $f(x)<g(x)$ dekat $a$, bolehkah disimpulkan $\lim f<\lim g$?
50. Jika $f\to-3$ dan $g\to-1$, buktikan $f(x)<g(x)$ cukup dekat pusat.
51. Jika $-7x^2\le h(x)\le 2x^2$ dekat 0, hitung limit $h$.
52. Jika $\lvert h(x)\rvert\le12$ dekat pusat dan $g\to0$, buktikan produk menuju nol.
53. Jika $\lvert f(x)\rvert\to0$, simpulkan limit $f$.
54. Jika $f\to-5$, $g\to-2$, hitung limit $\lvert f-g\rvert$, $\max(f,g)$, $\min(f,g)$.
55. Hukum maksimum mengharuskan kedua limit ada. Beri contoh maksimum berlimit tetapi salah satu operand tidak.

## Kunci dan pembahasan latihan

1. Tidak. Radius 1 membuat lingkungan berlubang tidak memuat anggota $D$.

2. Ya. Untuk $r>0$, titik $3+\min(r/2,1)$ berada di $D$ dan berjarak positif kurang dari $r$.

3. Ya. Untuk setiap $r>0$, pilih bilangan bulat $n>2/r$.

4. Semua calon limit memenuhi implikasi kosong untuk radius yang tidak memuat titik selain pusat. Ketunggalan gagal.

5. Limit $4$; galat $6\lvert x-1\rvert$, jadi $\delta=\varepsilon/6$.

6. Galat terhadap $-7$ selalu nol; radius 1 sah untuk semua epsilon positif.

7. Tidak. Fungsi konstan $L$ menjadi contoh; yang dipersyaratkan adalah $x\ne a$.

8. Ada $\varepsilon_0>0$ sehingga untuk setiap $\delta>0$ terdapat $x$ dengan $0<\lvert x-2\rvert<\delta$ dan $\lvert f(x)-5\rvert\ge\varepsilon_0$.

9. Pilih $\varepsilon_0=1$; untuk setiap delta ambil $x=\delta/2$, galatnya 2.

10. Untuk setiap calon $L$, salah satu jarak ke 3 atau 7 sekurangnya 2. Ambil epsilon 2 dan pilih sisi yang sesuai dengan $x=\pm\delta/2$.

11. Ya, jika $L\ne M$, gunakan radius minimum dan titik akumulasi. Ketaksamaan segitiga memberi $\lvert L-M\rvert<2\varepsilon=\lvert L-M\rvert$.

12. Baku langsung memenuhi bentuk lemah. Untuk arah balik, tuntut bentuk lemah dengan toleransi internal $\varepsilon/4$, sehingga galat $\le\varepsilon/2<\varepsilon$.

13. Ambil $f(x)=\sqrt{\lvert x\rvert}$ di $a=0$. Untuk epsilon 1, delta 1 sah, namun pada delta 1/2, $x=1/3$ memberi galat $\sqrt{1/3}>1/2$.

14. Arah dari bentuk tertutup ke baku langsung. Untuk arah balik, jika radius baku $r$ bekerja, pilih $\delta=r/2$, sehingga jarak yang tidak melebihi delta tetap kurang dari $r$.

15. Fungsi konstan $L$ memiliki limit $L$ tetapi semua titik jauh dari pusat juga memenuhi tuntutan keluaran. Tidak ada delta yang membuat implikasi terbalik benar pada $\mathbb R$.

16. Limit 11, galat $4\lvert x-3\rvert$; pilih $\delta=\varepsilon/4$.

17. Limit 20; $\delta=\varepsilon/9$.

18. Dengan $\lvert x-4\rvert<2$, $\lvert x\rvert<6$ sehingga $\lvert x+4\rvert<10$. Pilih $\delta=\min(2,\varepsilon/10)$.

19. Galat $\lvert x-1\rvert\lvert x+5\rvert$. Jika jarak ke 1 kurang dari 1, $\lvert x+5\rvert<7$. Pilih $\min(1,\varepsilon/7)$.

20. Ambil $\delta=\varepsilon^{1/4}$; $\lvert x\rvert^4<\varepsilon$.

21. Limit 32. Rumus umum memberi $\min(1,\varepsilon/(5\cdot3^4))=\min(1,\varepsilon/405)$.

22. Jika jarak ke 3 kurang dari $3/2$, $\lvert x\rvert>3/2$. Galat $2\lvert x-3\rvert/(3\lvert x\rvert)<4\lvert x-3\rvert/9$. Pilih $\min(3/2,9\varepsilon/4)$.

23. Jarak ke −1 kurang dari 1/2 memberi $\lvert x\rvert>1/2$. Galat $5\lvert x+1\rvert/\lvert x\rvert<10\lvert x+1\rvert$. Pilih $\min(1/2,\varepsilon/10)$.

24. Limit 4; galat $\lvert x-16\rvert/(\sqrt{x}+4)\le\lvert x-16\rvert/4$. Pilih $4\varepsilon$.

25. Limit nol. Pilih $\delta=\varepsilon^2/2$ karena $2x<\varepsilon^2$.

26. Limit nol; $\delta=\varepsilon^3$.

27. Galat dari nol $\le3\lvert x\rvert$; delta $\varepsilon/3$.

28. Galat dari nol $\le\lvert x-2\rvert^4$; delta $\varepsilon^{1/4}$.

29. Penyebut sedikitnya 4, galat $\le\lvert x\rvert/4$. Ambil $\delta=4\varepsilon$.

30. Limit 12 dengan pembatalan $x+6$ pada $x\ne6$; domain $\mathbb R\setminus\{6\}$.

31. Faktor $x+3$ dibatalkan pada jendela berlubang; fungsi tersisa $x^2-3x+9$ dengan limit 27.

32. Faktor $(x-2)(x+2)(x^2+4)$ memberi limit $4\cdot8=32$.

33. Pasangan sekawan memberi $1/(\sqrt{x+7}+4)$, limit $1/8$.

34. Sekawan memberi $4/(1+\sqrt{1-4x^2})$ pada $0<\lvert x\rvert\le1/2$; limit 2.

35. $\lim_{h\to0} f(-5+h)$, domain dipindah sesuai $h=x+5$.

36. 9, substitusi invertibel $u=-6h$ dan radius lama dibagi 6.

37. $7(-2)=-14$, karena $h\ne0$ memungkinkan membagi dengan $7h$.

38. Tidak. Itu $5/h$, tidak memiliki limit real hingga. Limit $f(u)/u$ tidak membatasi $f(0)$.

39. Limit 6, gunakan substitusi balik $h=\sqrt[3]{u}$ dan kubik radius.

40. Misalnya $f(u)=8$ untuk $u>0$, $f(u)=1$ untuk $u<0$. Substitusi kuadrat hanya mengunjungi titik positif.

41. $2(-4)-5(3)=-23$.

42. Pembilang 19, penyebut 7 bukan nol, hasil $19/7$.

43. Untuk toleransi 1 ada radius dengan $\lvert f(x)+9\rvert<1$, jadi $\lvert f(x)\rvert<10$.

44. Dengan galat kurang dari 3, $\lvert g(x)\rvert>3$, sehingga tidak nol. Limit kebalikan $-1/6$.

45. Masing-masing memakai $\eta=\varepsilon/2$; radius $\min(\varepsilon/6,\varepsilon^2/4)$.

46. $g=(f+g)-f$, sehingga limit $13$.

47. $g=(fg)/f$ secara lokal, limit −5.

48. Ambil $f(x)=x$, $g(x)=1$ untuk $x>0$ dan $-1$ untuk $x<0$; produk $\lvert x\rvert\to0$.

49. Tidak. $f(x)=0$, $g(x)=(x-a)^2$ di lingkungan berlubang memiliki limit sama 0.

50. Untuk galat masing-masing kurang dari $1/2$, $f(x)<-2.5<-1.5<g(x)$. Ambil radius minimum.

51. Nol, kedua batas menuju nol.

52. Untuk galat produk kurang dari epsilon, tuntut $\lvert g(x)\rvert<\varepsilon/12$ dan gunakan radius minimum dengan jendela batas.

53. Limit nol karena galat $\lvert f(x)-0\rvert$ sama dengan $\lvert f(x)\rvert$.

54. Berturut-turut $3,-2,-5$.

55. Ambil $f(x)$ berharga $-1$ atau $-2$ menurut tanda $x$, dan $g(x)=0$. Maksimum selalu nol, tetapi $f$ tidak mempunyai limit di 0.

## Evaluasi penguasaan

Selesaikan tanpa melihat kunci latihan. Untuk soal bukti, jawaban angka tanpa hipotesis dan argumen delta belum cukup.

1. Pada $D=\{0\}\cup\{3/n:n\ge1\}$, jelaskan apakah $0$ titik akumulasi dan buktikan limit $f(x)=4x+1$ di 0.
2. Pilih epsilon tetap untuk menyangkal setiap calon limit fungsi yang bernilai −7 di kiri 0 dan 5 di kanan 0.
3. Buktikan $\lim_{x\to 2}(3x^2-x)=10$ dengan delta eksplisit.
4. Buktikan $\lim_{x\to -3}4/x=-4/3$ langsung.
5. Hitung $\lim_{x\to1}(x^5-1)/(x-1)$ sambil menjaga definisi fungsi asal.
6. Buktikan jika $f\to L$ dan $L<0$, maka $f$ negatif di suatu lingkungan berlubang.
7. Diberi $f\to2$ dan $g\to-3$. Susun tuntutan galat konkret untuk membuktikan $fg\to-6$.
8. Jika $g\to4$, pilih dua tuntutan galat yang menjamin $1/g\to1/4$ tanpa mengutip teorema hasil bagi.
9. Tentukan $\lim_{x\to0} [\max(2,x^2\cos(1/x))-\min(-1,x^2\cos(1/x))]$.
10. Misalkan $f\to0$ dan $g$ tidak mempunyai limit. Apakah produk selalu menuju nol? Beri dua contoh yang membedakannya.

## Pembahasan evaluasi

1. Ya: untuk setiap radius pilih $n>3/r$. Limit 1, radius $\varepsilon/4$ menjamin galat pada semua titik domain yang diizinkan.

2. Untuk calon $L$, jarak ke salah satu nilai minimal 6 karena kedua nilai berjarak 12. Ambil $\varepsilon_0=6$ dan titik di sisi tersebut dengan jarak $\delta/2$ untuk setiap delta.

3. Galat $\lvert (x-2)(3x+5)\rvert$. Jika $\lvert x-2\rvert<1$, maka $\lvert x\rvert<3$, sehingga $\lvert 3x+5\rvert<14$. Ambil $\min(1,\varepsilon/14)$.

4. Jarak ke −3 kurang dari $3/2$ memberi $\lvert x\rvert>3/2$. Galat kurang dari $8\lvert x+3\rvert/9$. Pilih $\min(3/2,9\varepsilon/8)$.

5. Pada $x\ne1$ pecahan sama dengan $x^4+x^3+x^2+x+1$. Prinsip lokal dan hukum polinomial menghasilkan 5; fungsi asal tetap tidak terdefinisi di 1.

6. Tuntut $\lvert f(x)-L\rvert<-L/2$. Maka $f(x)<L+(-L)/2=L/2<0$.

7. Minta $\lvert f-2\rvert<\min(1,\varepsilon/8)$ dan $\lvert g+3\rvert<\varepsilon/6$. Maka $\lvert f\rvert<3$ dan $\lvert fg+6\rvert\le\lvert f\rvert\lvert g+3\rvert+3\lvert f-2\rvert<\varepsilon/2+3\varepsilon/8<\varepsilon$. Ambil radius minimum.

8. Minta $\lvert g-4\rvert<\min(2,8\varepsilon)$. Maka $\lvert g\rvert>2$ dan $\lvert1/g-1/4\rvert<\lvert g-4\rvert/8<\varepsilon$.

9. Fungsi osilasi dikali $x^2$ menuju nol. Hukum maksimum dan minimum memberi $\max(2,0)-\min(-1,0)=3$.

10. Tidak. Pada $x\to0$, $f=x$, $g=1/x$ memberi produk 1; $f=x$, $g$ fungsi tanda memberi produk $\lvert x\rvert\to0$. Untuk produk berlimit nol diperlukan misalnya keterbatasan lokal $g$.


## Cek kesiapan mandiri

Anda siap maju bila dapat membedakan limit dan nilai fungsi, menjelaskan syarat titik akumulasi dan urutan kuantor, membuktikan ketunggalan, menemukan radius pada contoh linear, pangkat, pecahan maupun akar, dan menerapkan hukum limit dengan penyebut aman serta prinsip lokal. Jika Anda hanya dapat menghitung nilai limit, ulangi soal pembuktian sebelum melanjutkan.

## Catatan sumber

- R4, Michael Spivak, *Calculus*, edisi keempat, Bab 5 hlm. 90–114; bagian ini menggunakan definisi, Teorema 1–2, lemma estimasi, contoh langsung, sifat lokal, substitusi, urutan dan soal 1–16, 18, 21, 25–26 yang relevan. Limit satu sisi/tak hingga, contoh patologis lanjutan serta keluarga soal trig disusul pada bagian B. Tidak dinyatakan bahwa seluruh Bab 5 telah selesai.
- R7, Richard Courant dan Herbert Robbins (revisi Ian Stewart), *What Is Mathematics?*, edisi kedua, VI §3 hlm. 303–310; bagian ini mencakup artikel 1–2 terutama hlm. 303–307, sementara artikel 3–4 tetap untuk bagian B.
- Definisi relatif terhadap domain ditambahkan sebagai penjelasan konvensi; contoh, latihan dan pembuktian disusun dalam bahasa Indonesia dengan ekspresi baru.
