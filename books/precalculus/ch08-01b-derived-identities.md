# Bab PC 8.1 B — Identitas turunan: sudut selisih, ganda, setengah dan penjumlahan gelombang

> **Pertanyaan utama:** bagaimana dua rumus penjumlahan sudut yang sederhana dapat menghasilkan banyak identitas baru, dan kapan proses manipulasi itu memerlukan pemeriksaan tanda atau domain?

Pada bab sebelumnya kita telah membuktikan rumus penjumlahan sinus dan kosinus. Sekarang kita mengembangkannya secara sistematis.

Tujuannya bukan menghafal sebanyak mungkin formula. Kita akan belajar menurunkan formula dari prinsip yang telah terbukti, menentukan syaratnya dan membalik perubahan bentuk ketika diperlukan.

## 1. Identitas selisih dan hasil bagi tangen

### 1.1 Rumus dasar dan identitas selisih

Mulai dari dua identitas penjumlahan yang berlaku bagi semua sudut real $u,v$:

```math
\sin(u+v)=\sin u\cos v+\cos u\sin v,
```

```math
\cos(u+v)=\cos u\cos v-\sin u\sin v.
```

Kata identitas berkaitan dengan Latin *identitas*, kesamaan atau keadaan sebagai hal yang sama. Sebuah identitas matematis berlaku untuk semua masukan dalam domain yang telah disebutkan. Sebuah persamaan seperti $\sin x=1/2$, sebaliknya, hanya berlaku pada masukan tertentu.

Untuk memperoleh rumus selisih, ingat bahwa $u-v=u+(-v)$ dan bahwa sinus ganjil sedangkan kosinus genap.

```math
\begin{aligned}
\sin(u-v)
&=\sin u\cos(-v)+\cos u\sin(-v)\\
&=\sin u\cos v-\cos u\sin v.
\end{aligned}
```

Dengan alasan yang sama,

```math
\begin{aligned}
\cos(u-v)
&=\cos u\cos(-v)-\sin u\sin(-v)\\
&=\cos u\cos v+\sin u\sin v.
\end{aligned}
```

Tidak ada pembagian yang perlu dilakukan, sehingga keempat identitas sinus/kosinus tersebut sah untuk seluruh pasangan $(u,v)$ real.

### 1.2 Menghitung nilai sudut yang tidak langsung ada di tabel

Kita tahu nilai sinus dan kosinus untuk $\pi/6,\pi/4,\pi/3$ dan kelipatannya yang sederhana. Rumus selisih membantu memperoleh lebih banyak nilai secara eksak.

Contoh: hitung $\cos(\pi/12)$. Sudut itu sama dengan $\pi/3-\pi/4$.

```math
\begin{aligned}
\cos(\pi/12)
&=\cos(\pi/3)\cos(\pi/4)
+\sin(\pi/3)\sin(\pi/4)\\
&=\frac12\frac{\sqrt2}{2}
+\frac{\sqrt3}{2}\frac{\sqrt2}{2}\\
&=\frac{\sqrt6+\sqrt2}{4}.
\end{aligned}
```

Dengan rumus selisih sinus:

```math
\sin(\pi/12)=
\frac{\sqrt6-\sqrt2}{4}.
```

Nilai kedua fungsi positif karena sudut berada pada kuadran pertama, sesuai dengan hasil simbolik.

Sekarang contoh dengan kuadran lain. Sudut $-\pi/12$ berbeda tanda. Tanpa menghitung ulang, paritas memberikan

```math
\sin(-\pi/12)=-\frac{\sqrt6-\sqrt2}{4},
\qquad
\cos(-\pi/12)=\frac{\sqrt6+\sqrt2}{4}.
```

Pemeriksaan tanda dan kuadran adalah cara sederhana mendeteksi kesalahan aritmetika sebelum melanjutkan.

### 1.3 Tangen penjumlahan dan selisih

Dari definisi tangen, apabila $\cos(u+v)\ne0$,

```math
\tan(u+v)=\frac{\sin u\cos v+\cos u\sin v}
{\cos u\cos v-\sin u\sin v}.
```

Perhatikan rumus ini belum meminta $\tan u$ atau $\tan v$ terdefinisi. Ia merupakan hasil bagi sinus dan kosinus dari sudut jumlah.

Jika lebih lanjut $\cos u\ne0$ dan $\cos v\ne0$, kita boleh membagi pembilang dan penyebut dengan $\cos u\cos v$. Hasilnya:

```math
\tan(u+v)=\frac{\tan u+\tan v}{1-\tan u\tan v}.
```

Rumus tersebut sah jika ketiga syarat ini terpenuhi:

- $\cos u\ne0$ dan $\cos v\ne0$ agar kedua tangen individu terdefinisi.
- $1-\tan u\tan v\ne0$ agar hasil bagi terdefinisi.

Di bawah dua syarat pertama, syarat terakhir ekuivalen dengan $\cos(u+v)\ne0$, karena

```math
1-\tan u\tan v
=\frac{\cos(u+v)}{\cos u\cos v}.
```

Dengan proses yang sama:

```math
\tan(u-v)=\frac{\tan u-\tan v}{1+\tan u\tan v}.
```

Kali ini syarat terakhir ialah $1+\tan u\tan v\ne0$.

### 1.4 Dua jenis masalah domain yang berbeda

Kasus pertama: $u=v=\pi/4$. Tangen 1 terdefinisi pada kedua sudut, tetapi penyebut $1-1\cdot1=0$. Ini cocok dengan sudut jumlah $\pi/2$, yang tangennya tidak terdefinisi.

Kasus kedua: $u=\pi/2,v=\pi/4$. Tangen $u$ tidak terdefinisi, sehingga rumus hasil bagi dua tangen tidak dapat dipakai. Tetapi

```math
\tan(u+v)=\tan(3\pi/4)=-1
```

terdefinisi. Rumus sinus/kosinus sebelum pembagian dengan $\cos u\cos v$ masih sah.

Kesimpulan: suatu formula hasil transformasi dapat lebih sempit domainnya daripada fungsi awal. Ini sama dengan pengalaman kita saat membatalkan faktor pada fungsi rasional. Kita tidak boleh menerima atau menolak nilai sebelum memeriksa formula asal.

### 1.5 Contoh tangen eksak

Hitung $\tan(\pi/12)$ dari $\pi/3-\pi/4$. Tangen masing-masing $\sqrt3$ dan 1. Penyebut $1+\sqrt3$ positif.

```math
\tan(\pi/12)=\frac{\sqrt3-1}{1+\sqrt3}.
```

Kalikan pembilang dan penyebut dengan $\sqrt3-1$ yang bukan nol.

```math
\tan(\pi/12)=
\frac{(\sqrt3-1)^2}{3-1}
=2-\sqrt3.
```

Nilai ini positif, seperti diharapkan untuk sudut kuadran pertama.

## 2. Sudut ganda, setengah, dan reduksi pangkat

### 2.1 Sudut ganda dari penjumlahan dua sudut sama

Ganti $u=v=x$ pada identitas penjumlahan.

```math
\sin 2x=\sin x\cos x+\cos x\sin x
=2\sin x\cos x,
```

```math
\cos 2x=\cos^2x-\sin^2x.
```

Superskrip dua pada $\sin^2x$ berarti $(\sin x)^2$, bukan $\sin(x^2)$ atau $\sin 2x$. Tiga operasi itu berbeda.

Identitas Pythagoras memberi dua bentuk tambahan:

```math
\begin{aligned}
\cos2x&=\cos^2x-(1-\cos^2x)=2\cos^2x-1,\\
\cos2x&=(1-\sin^2x)-\sin^2x=1-2\sin^2x.
\end{aligned}
```

Dengan demikian ada tiga bentuk kosinus ganda yang ekuivalen. Pilih berdasarkan informasi yang tersedia.

Jika hanya $\cos x$ diketahui, bentuk $2\cos^2x-1$ paling langsung. Jika hanya $\sin x$ diketahui, gunakan $1-2\sin^2x$.

Untuk tangen, dari rumus penjumlahan:

```math
\tan2x=\frac{2\tan x}{1-\tan^2x},
```

dengan syarat $\cos x\ne0$ dan $1-\tan^2x\ne0$. Sedangkan $\tan2x$ sendiri masih mungkin sah ketika $\cos x=0$. Sebagai contoh, pada $x=\pi/2$, $\tan2x=\tan\pi=0$, tetapi rumus di atas tidak dapat dievaluasi.

### 2.2 Satu nilai sinus belum menentukan sinus ganda

Misalkan $\sin x=3/5$. Kita memperoleh $\cos^2x=16/25$, tetapi kosinus dapat positif atau negatif.

```math
\cos x=\frac45\quad\text{atau}\quad-\frac45.
```

Maka

```math
\sin2x=2\sin x\cos x=\pm\frac{24}{25}.
```

Kedua pilihan mungkin: titik $(4/5,3/5)$ dan $(-4/5,3/5)$ berada pada lingkaran satuan.

Namun

```math
\cos2x=1-2\sin^2x=1-\frac{18}{25}=\frac7{25}.
```

Jadi $\cos2x$ unik walaupun tanda kosinus awal tidak diketahui. Informasi yang diperlukan oleh kedua formula berbeda.

Bila syarat $x$ berada di kuadran kedua diberikan, $\cos x<0$ sehingga $\sin2x=-24/25$. Pemilihan tanda mengikuti informasi kuadran, bukan kebiasaan mengambil akar positif.

### 2.3 Reduksi pangkat

Istilah *reduction* berasal dari Latin *reducere*, membawa kembali. Di sini reduksi pangkat mengubah kuadrat fungsi trig menjadi jumlah yang tidak memiliki kuadrat eksplisit.

Dari $\cos2x=2\cos^2x-1$, tambahkan 1 dan bagi 2:

```math
\cos^2x=\frac{1+\cos2x}{2}.
```

Dari $\cos2x=1-2\sin^2x$, pindahkan suku dan bagi 2:

```math
\sin^2x=\frac{1-\cos2x}{2}.
```

Kedua formula berlaku untuk semua real $x$. Satu keuntungan ialah untuk ekspresi pangkat tinggi: kita dapat mengurangi kuadrat berulang kali hingga tersisa kombinasi frekuensi yang berbeda.

Contoh:

```math
\sin^4x=\left(\frac{1-\cos2x}{2}\right)^2.
```

Ekspansi menghasilkan $(1-2\cos2x+\cos^22x)/4$. Gunakan reduksi pangkat lagi pada $\cos^22x$:

```math
\sin^4x=\frac38-\frac12\cos2x+\frac18\cos4x.
```

Secara serupa,

```math
\cos^4x=\frac38+\frac12\cos2x+\frac18\cos4x.
```

Kedua identitas bisa diverifikasi di beberapa titik, tetapi pembuktian ekuivalensinya sudah berasal dari ekspansi dan rumus yang sah di semua masukan.

### 2.4 Sudut setengah dan pemilihan tanda akar

Untuk mencari nilai fungsi pada $x/2$, pakai reduksi pangkat dengan mengganti variabel $x$ dalam rumus oleh $x/2$.

```math
\sin^2(x/2)=\frac{1-\cos x}{2},
\qquad
\cos^2(x/2)=\frac{1+\cos x}{2}.
```

Ketika mengambil akar real, kita memperoleh besar nilai:

```math
|\sin(x/2)|=\sqrt{\frac{1-\cos x}{2}},
\qquad
|\cos(x/2)|=\sqrt{\frac{1+\cos x}{2}}.
```

Kita belum boleh menghapus nilai mutlak tanpa informasi tambahan. Akar kuadrat utama selalu nonnegatif; sinus atau kosinus sudut setengah dapat negatif.

Langkah yang tepat:

1. Cari nilai $\cos x$.
2. Tentukan kuadran atau sumbu tempat **sudut $x/2$**, bukan tempat $x$, berada.
3. Tentukan tanda sinus dan kosinus sudut setengah.
4. Pasang tanda di depan akar; jika besar nol, nilainya nol.

Contoh: jika $x\in(\pi,2\pi)$ dan $\cos x=1/3$, maka $x/2\in(\pi/2,\pi)$ (kuadran kedua). Oleh karena itu

```math
\sin(x/2)=\sqrt{\frac{1-1/3}{2}}
=\sqrt{\frac13},
```

```math
\cos(x/2)=-\sqrt{\frac{1+1/3}{2}}
=-\sqrt{\frac23}.
```

Meskipun $\cos x$ positif, $\cos(x/2)$ negatif pada interval yang diberikan.

### 2.5 Contoh mengapa sisa putaran penuh perlu diperhatikan

Sudut $x$ dan $x+2\pi$ memiliki kosinus sama. Namun setengahnya adalah $x/2$ dan $x/2+\pi$, yang berbeda setengah putaran.

Akibatnya,

```math
\sin((x+2\pi)/2)=-\sin(x/2),
```

```math
\cos((x+2\pi)/2)=-\cos(x/2).
```

Jadi mengetahui $\cos x$ saja tidak menentukan tanda kedua fungsi setengah sudut. Bahkan mengetahui sinus dan kosinus $x$ sekaligus belum menghilangkan ambiguitas tanda jika kita tidak mengetahui putaran lengkap $x$.

Nilai $\cos(2\pi/3)=-1/2$ dan $\cos(8\pi/3)=-1/2$ sama. Tetapi kosinus sudut setengah adalah $\cos(\pi/3)=1/2$ dan $\cos(4\pi/3)=-1/2$.

### 2.6 Menghitung sudut setengah secara eksak

Sudut $\pi/10$ merupakan setengah $\pi/5$, tetapi kita belum mempunyai nilai eksak kosinus $\pi/5$ dari tabel standar. Rumus setengah sudut tidak otomatis menyelesaikan semua nilai; kita tetap membutuhkan data sudut awal.

Pilih sudut yang dikenal, misalnya $\pi/3$. Karena $\pi/6$ berada pada kuadran pertama,

```math
\sin(\pi/6)=\sqrt{\frac{1-\cos(\pi/3)}2}
=\frac12.
```

Jika sudut yang ingin kita cari $3\pi/8$, gunakan $3\pi/4$ sebagai sudut penuh. Karena $3\pi/8\in(0,\pi/2)$ kedua tanda positif:

```math
\sin(3\pi/8)=\frac{\sqrt{2+\sqrt2}}2,
\qquad
\cos(3\pi/8)=\frac{\sqrt{2-\sqrt2}}2.
```

Kedua nilai berada dalam interval $[0,1]$, sesuai dengan lingkaran satuan.

### 2.7 Rumus tangen setengah sudut dan tiga domain

Ada lebih dari satu bentuk untuk tangen setengah sudut. Misalkan $\cos(x/2)\ne0$. Dari identitas sudut ganda,

```math
\sin x=2\sin(x/2)\cos(x/2),
```

```math
1+\cos x=2\cos^2(x/2).
```

Maka

```math
\tan(x/2)=\frac{\sin x}{1+\cos x},
```

yang sah tepat ketika $1+\cos x\ne0$, yaitu $x\ne(2n+1)\pi$. Ini sama dengan domain alami $\tan(x/2)$.

Dari bentuk $1-\cos x=2\sin^2(x/2)$ juga diperoleh

```math
\frac{1-\cos x}{\sin x}=\tan(x/2),
```

tetapi hanya ketika $\sin x\ne0$, yaitu $x\ne n\pi$. Ekspresi ini tidak terdefinisi pada $x=2\pi$, walaupun $\tan(\pi)=0$ sah.

Terakhir, jika $\cos(x/2)\ne0$, pembagian kedua formula reduksi menghasilkan

```math
|\tan(x/2)|=\sqrt{\frac{1-\cos x}{1+\cos x}}.
```

Untuk menentukan tanda tangen, periksa kuadran sudut setengah. Ketika sinus atau tangen nol, akar menghasilkan nol dengan sendirinya.

Tiga bentuk ini berkaitan tetapi tidak mempunyai domain yang seluruhnya sama. Jangan berpindah bentuk tanpa mempertahankan syarat asal.

## 3. Sudut kelipatan tiga, empat, lima dan pola berulang

### 3.1 Penurunan sudut rangkap tiga

Dengan menulis $3x=2x+x$, gunakan formula penjumlahan.

```math
\begin{aligned}
\sin3x
&=\sin2x\cos x+\cos2x\sin x\\
&=2\sin x\cos^2x+
(\cos^2x-\sin^2x)\sin x\\
&=3\sin x\cos^2x-\sin^3x.
\end{aligned}
```

Ganti $\cos^2x=1-\sin^2x$:

```math
\sin3x=3\sin x-4\sin^3x.
```

Untuk kosinus:

```math
\begin{aligned}
\cos3x
&=\cos2x\cos x-\sin2x\sin x\\
&=(\cos^2x-\sin^2x)\cos x
-2\sin^2x\cos x\\
&=\cos^3x-3\cos x\sin^2x.
\end{aligned}
```

Ganti $\sin^2x=1-\cos^2x$:

```math
\cos3x=4\cos^3x-3\cos x.
```

Ini menunjukkan bahwa sinus sudut tiga dapat menjadi polinomial dalam $\sin x$, dan kosinus sudut tiga menjadi polinomial dalam $\cos x$. Tetapi fungsi $x\mapsto \sin3x$ sendiri bukan polinomial dalam masukan $x$.

### 3.2 Rekurensi untuk kelipatan bilangan bulat

Rekurensi (*recurrence*, Latin *recurrere*, kembali berulang) adalah aturan yang menghitung suku berikutnya menggunakan suku-suku sebelumnya.

Tetapkan $C_n=\cos(nx)$ dan $S_n=\sin(nx)$ untuk $n$ integer. Rumus penjumlahan memberi

```math
\begin{aligned}
C_{n+1}&=C_n\cos x-S_n\sin x,\\
S_{n+1}&=S_n\cos x+C_n\sin x.
\end{aligned}
```

Dengan nilai awal $C_0=1,S_0=0$, kita dapat menghitung setiap pasangan untuk $n\ge0$. Untuk $n<0$, gunakan paritas $C_{-n}=C_n,S_{-n}=-S_n$.

Kita juga dapat memperoleh rekurensi dua langkah. Tambahkan rumus kosinus $(nx+x)$ dan $(nx-x)$; suku campuran saling menghapus.

```math
C_{n+1}+C_{n-1}=2\cos x\,C_n.
```

Serupa dengan sinus:

```math
S_{n+1}+S_{n-1}=2\cos x\,S_n.
```

Maka

```math
\begin{aligned}
C_{n+1}&=2\cos x\,C_n-C_{n-1},\\
S_{n+1}&=2\cos x\,S_n-S_{n-1}.
\end{aligned}
```

Inilah cara sistematis memperoleh kelipatan tinggi tanpa mengulang seluruh ekspansi dari awal.

### 3.3 Contoh kelipatan empat dan lima

Tuliskan $s=\sin x$ dan $c=\cos x$. Melalui sudut ganda dari $2x$,

```math
\sin4x=2\sin2x\cos2x
=4sc(c^2-s^2).
```

Untuk kosinus empat, gunakan $C_4=2cC_3-C_2$ dengan $C_3=4c^3-3c$ dan $C_2=2c^2-1$.

```math
\cos4x=8c^4-8c^2+1.
```

Gunakan rekurensi lagi untuk kosinus lima:

```math
\begin{aligned}
\cos5x&=2c(8c^4-8c^2+1)-(4c^3-3c)\\
&=16c^5-20c^3+5c.
\end{aligned}
```

Untuk sinus lima, mulai dari $S_4=4sc(c^2-s^2)$ serta $S_3=3sc^2-s^3$.

```math
\begin{aligned}
S_5&=2cS_4-S_3\\
&=8sc^2(c^2-s^2)-3sc^2+s^3.
\end{aligned}
```

Dengan $c^2=1-s^2$ dan ekspansi,

```math
\sin5x=16s^5-20s^3+5s.
```

Kita tidak perlu menghafal ketiga formula panjang. Ingat rumus dasar serta rekurensi dan turunkan kembali bila dibutuhkan.

### 3.4 Interpretasi sebagai rotasi berulang

Rotasi pada bidang telah dipelajari dalam Basic Math. R1 §11.6 memperlihatkan bahwa rotasi sudut $x$ terhadap asal mempunyai representasi matriks:

```math
R_x=
\begin{pmatrix}
\cos x&-\sin x\\
\sin x&\cos x
\end{pmatrix}.
```

Perkalian matriks dengan vektor koordinat memberikan rotasi titik. Contoh:

```math
R_{\pi/2}
\begin{pmatrix}2\\3\end{pmatrix}
=\begin{pmatrix}0&-1\\1&0\end{pmatrix}
\begin{pmatrix}2\\3\end{pmatrix}
=\begin{pmatrix}-3\\2\end{pmatrix}.
```

Karena dua rotasi dengan sudut $u,v$ membentuk rotasi $u+v$, formula penjumlahan sudut tercermin dalam komposisi matriks:

```math
R_uR_v=R_{u+v}.
```

Dengan menerapkan rotasi $n$ kali pada $(1,0)$, kita memperoleh $(C_n,S_n)$. Rekurensi pertama pada §3.2 adalah bentuk koordinat dari tindakan ini.

Contoh: dari $R_x$ kita bisa menghitung $R_{2x}$ dengan perkalian matriks. Elemen kiri atas menjadi $\cos^2x-\sin^2x$ dan elemen kiri bawah menjadi $2\sin x\cos x$. Itu tepat formula sudut ganda.

Hubungan ini menjadi jembatan menuju Linear Algebra (transformasi linear, komposisi, dan matriks ortogonal). Bab ini hanya menggunakan interpretasi koordinat; teori matriks umum belum diajarkan di sini.

## 4. Dari produk menuju jumlah

### 4.1 Mengapa mengubah bentuk?

Ekspresi $\sin u\sin v$ adalah perkalian dua fungsi. Dalam beberapa masalah, seperti membaca campuran perubahan periodik, membandingkan nilai rata-rata, atau kelak mengintegralkan fungsi trigonometri, jumlah lebih mudah diproses daripada produk.

Kita dapat mengubah produk menjadi jumlah menggunakan rumus penjumlahan dan selisih. Tidak ada pembagian oleh fungsi trig, sehingga identitas hasilnya mempunyai domain seluruh real.

### 4.2 Produk dua sinus

Mulai dari

```math
\cos(u-v)=\cos u\cos v+\sin u\sin v,
```

```math
\cos(u+v)=\cos u\cos v-\sin u\sin v.
```

Kurangi yang kedua dari yang pertama. Suku $\cos u\cos v$ saling menghapus. Hasil:

```math
\sin u\sin v
=\frac{\cos(u-v)-\cos(u+v)}{2}.
```

Perhatikan tanda minus di antara kosinus. Misalnya jika $u=v=x$, identitas kembali menjadi $\sin^2x=(1-\cos2x)/2$.

### 4.3 Produk dua kosinus

Jumlahkan dua persamaan kosinus tadi. Suku sinus campuran saling menghapus:

```math
\cos u\cos v
=\frac{\cos(u-v)+\cos(u+v)}2.
```

Untuk $u=v=x$, kita kembali memperoleh reduksi pangkat $\cos^2x=(1+\cos2x)/2$.

### 4.4 Produk sinus dengan kosinus

Tambahkan formula

```math
\sin(u+v)=\sin u\cos v+\cos u\sin v,
```

```math
\sin(u-v)=\sin u\cos v-\cos u\sin v.
```

Suku kedua saling menghapus, sehingga

```math
\sin u\cos v
=\frac{\sin(u+v)+\sin(u-v)}2.
```

Jika yang tertulis $\cos u\sin v$, kita boleh menukar peran $u,v$:

```math
\cos u\sin v
=\frac{\sin(u+v)-\sin(u-v)}2.
```

Tanda minus muncul karena $\sin(v-u)=-\sin(u-v)$.

### 4.5 Contoh dengan kelipatan dan tanda negatif

Ubah $6\sin3x\cos5x$. Formula produk-ke-jumlah memberikan

```math
\begin{aligned}
6\sin3x\cos5x
&=3[\sin8x+\sin(-2x)]\\
&=3\sin8x-3\sin2x.
\end{aligned}
```

Perhatikan tanda pada selisih sudut. Jangan mengganti $(3-5)x$ menjadi $2x$ tanpa menukar tanda sinus.

Ubah $4\sin7x\sin2x$:

```math
4\sin7x\sin2x=2\cos5x-2\cos9x.
```

Ubah $\cos(-4x)\cos x$. Kita dapat memakai paritas dahulu: $\cos(-4x)=\cos4x$, lalu memperoleh

```math
\cos(-4x)\cos x=\frac{\cos3x+\cos5x}{2}.
```

Semua rumus bekerja untuk sudut umum real $u,v$, bukan hanya kelipatan integer dari $x$. Bentuk integer memudahkan melihat pola frekuensi.

## 5. Dari jumlah atau selisih menuju produk

### 5.1 Membalik perubahan variabel sudut

Misalkan kita ingin memfaktorkan

```math
\sin A+\sin B.
```

Produk-ke-jumlah tadi melibatkan dua sudut $u+v$ dan $u-v$. Agar kedua sudut tersebut sama dengan $A$ dan $B$, selesaikan

```math
u+v=A,\qquad u-v=B.
```

Dengan menjumlahkan dan mengurangkan kedua persamaan, diperoleh

```math
u=\frac{A+B}{2},\qquad v=\frac{A-B}{2}.
```

Sekarang kita dapat membalik formula produk-ke-jumlah.

### 5.2 Empat identitas jumlah-ke-produk

Dari formula produk sinus/kosinus:

```math
\sin A+\sin B
=2\sin\frac{A+B}{2}\cos\frac{A-B}{2},
```

```math
\sin A-\sin B
=2\cos\frac{A+B}{2}\sin\frac{A-B}{2}.
```

Dari formula produk kosinus dan produk sinus:

```math
\cos A+\cos B
=2\cos\frac{A+B}{2}\cos\frac{A-B}{2},
```

```math
\cos A-\cos B
=-2\sin\frac{A+B}{2}\sin\frac{A-B}{2}.
```

Pada formula terakhir, tanda minus berasal dari identitas selisih kosinus. Untuk memeriksanya, pilih $A=\pi,B=0$: ruas kiri $-1-1=-2$; ruas kanan $-2(1)(1)=-2$.

Pembuktian seluruh formula menggunakan substitusi linear terhadap dua identitas produk. Karena tidak ada pembagian dengan sinus/kosinus, tidak ada larangan sudut tambahan.

### 5.3 Contoh penyederhanaan

Untuk $\sin7x+\sin3x$:

```math
\sin7x+\sin3x=2\sin5x\cos2x.
```

Untuk $\sin9x-\sin x$:

```math
\sin9x-\sin x=2\cos5x\sin4x.
```

Untuk $\cos8x-\cos2x$:

```math
\cos8x-\cos2x=-2\sin5x\sin3x.
```

Perubahan ini berguna ketika hendak mencari nol suatu jumlah. Misalnya jika $\sin7x+\sin3x=0$, maka $2\sin5x\cos2x=0$, sehingga paling sedikit salah satu faktor harus nol. Tidak ada pembagian yang membuang akar. Penyelesaian seluruh persamaan berkala dengan restriksi interval akan diperdalam pada bab berikutnya.

### 5.4 Dua periodisitas berdekatan dalam satu produk

Ambil

```math
f(x)=\sin11x+\sin9x=2\sin10x\cos x.
```

Sisi kiri menggambarkan dua frekuensi sudut yang berbeda. Sisi kanan menunjukkan satu sinus dengan frekuensi sudut 10 dan faktor skala yang berubah menurut $2\cos x$.

Secara eksak,

```math
|f(x)|\le2|\cos x|.
```

Jadi grafiknya berada di antara selubung $-2|\cos x|$ dan $2|\cos x|$. Ketika $\cos x=0$, kedua selubung sama dengan nol dan $f(x)$ pun nol.

Ini merupakan ilustrasi matematis superposisi, yaitu penjumlahan beberapa komponen. Kita belum menyimpulkan bahwa faktor selubung selalu merupakan amplitudo aktual setiap titik; yang terbukti adalah batas nilai absolut dan identitas perkalian.

## 6. Dekomposisi sinus dan kosinus berfrekuensi sama

### 6.1 Menyatukan dua komponen menjadi satu

Kita ingin menulis

```math
F(x)=A\sin x+B\cos x
```

sebagai satu sinus yang digeser. Koefisien $A,B$ bilangan real tetap.

Definisikan

```math
R=\sqrt{A^2+B^2}.
```

Jika $R=0$, maka $A=B=0$ dan fungsi identik nol. Dalam kasus ini fase tidak teridentifikasi: tidak ada sudut yang khas.

Jika $R>0$, pasangan $(A/R,B/R)$ terletak pada lingkaran satuan karena jumlah kuadratnya 1. Maka ada sudut $\phi$ sehingga

```math
\cos\phi=A/R,\qquad \sin\phi=B/R.
```

Dengan rumus penjumlahan sinus:

```math
R\sin(x+\phi)
=R\sin x\cos\phi+R\cos x\sin\phi.
```

Substitusikan kedua rasio:

```math
F(x)=R\sin(x+\phi).
```

Kita menyebut $R$ amplitudo nonnegatif dari representasi ini dan $\phi$ fase relatif terhadap sinus. *Amplitude* berasal dari Latin *amplitudo*, besarnya atau keluasannya. Fase berkaitan dengan istilah Yunani *phasis*, penampakan atau kemunculan.

Pembuktian menggunakan pilihan titik lingkaran satuan, sehingga sah untuk semua tanda $A,B$ dan tidak perlu membagi oleh salah satu koefisien.

### 6.2 Menentukan fase dari kuadran, bukan tangen saja

Contoh:

```math
F(x)=-\sqrt3\sin x+\cos x.
```

Amplitudo $R=\sqrt{3+1}=2$. Fase memenuhi $\cos\phi=-\sqrt3/2$ dan $\sin\phi=1/2$. Ini kuadran kedua; salah satu nilai yang tepat adalah $\phi=5\pi/6$.

```math
F(x)=2\sin(x+5\pi/6).
```

Jika kita hanya menghitung $\tan\phi=B/A=-1/\sqrt3$, kita mungkin memilih $-\pi/6$. Namun pilihan itu mempunyai tanda kosinus positif dan sinus negatif, berlawanan dengan yang diminta.

Fase unik hanya sampai kelipatan putaran penuh ketika $R>0$. Kita membatasi fase pada interval tertentu jika ingin menyajikan satu nilai kanonik, misalnya $[0,2\pi)$.

### 6.3 Representasi dengan kosinus dan tanda fase

Bentuk yang sama dapat ditulis sebagai kosinus yang digeser. Kita ingin

```math
A\sin x+B\cos x=R\cos(x-\psi).
```

Rumus selisih kosinus memberi $R\cos x\cos\psi+R\sin x\sin\psi$. Jadi pilih $\cos\psi=B/R$, $\sin\psi=A/R$.

Perhatikan bahwa kedua konvensi fase berbeda:

```math
R\sin(x+\phi)
=R\cos\left(x+\phi-\frac\pi2\right).
```

Maka kita dapat memilih $\psi=\pi/2-\phi$ hingga kelipatan putaran penuh.

Contoh $F(x)=3\cos x-4\sin x$. Jika memakai representasi sinus, $A=-4,B=3$. Maka $\cos\phi=-4/5,\sin\phi=3/5$, fase kuadran kedua.

Jika memakai kosinus selisih, $\cos\psi=3/5,\sin\psi=-4/5$, fase di kuadran keempat. Kedua bentuk benar; salah apabila kita mencampur koefisien antara dua konvensi.

### 6.4 Maksimum, minimum dan pembatasan

Dari $F(x)=R\sin(x+\phi)$ dan range sinus $[-1,1]$,

```math
-R\le F(x)\le R.
```

Maksimum $R$ dicapai saat $x+\phi=\pi/2+2n\pi$. Minimum $-R$ dicapai saat $x+\phi=3\pi/2+2n\pi$.

Kita juga dapat membuktikan batas tanpa memilih fase. Identitas

```math
(A\sin x+B\cos x)^2+
(A\cos x-B\sin x)^2=A^2+B^2
```

diperoleh dengan ekspansi dan Pythagoras. Kedua kuadrat taknegatif, sehingga $|F(x)|\le R$.

Perhatikan perbedaannya: identitas kuadrat membuktikan batas, sedangkan representasi fase memperlihatkan bahwa batas itu benar-benar dapat dicapai pada domain real penuh.

Pada domain yang dibatasi, misalnya $0\le x\le\pi/6$, fase maksimum/minimum yang dibutuhkan mungkin tidak termasuk interval. Maka kita mencari kandidat dalam domain dan tidak langsung melaporkan $\pm R$ sebagai ekstremum domain terbatas.

Contoh geometris yang aman:

Sebuah panel persegi panjang dibentuk dengan panjang sisi $6\sin\theta$ meter dan $8\cos\theta$ meter, dengan $0<\theta<\pi/2$. Luasnya

```math
L(\theta)=48\sin\theta\cos\theta=24\sin2\theta.
```

Karena $2\theta\in(0,\pi)$, luas maksimum 24 meter persegi terjadi ketika $2\theta=\pi/2$, yakni $\theta=\pi/4$. Ini menggunakan identitas sudut ganda untuk mengubah produk menjadi fungsi yang ekstremumnya telah diketahui, tanpa kalkulus.

### 6.5 Frekuensi sama, frekuensi berbeda, dan kasus nol

Untuk $\omega$ real, bentuk

```math
A\sin(\omega t)+B\cos(\omega t)
=R\sin(\omega t+\phi)
```

mengikuti dari substitusi $x=\omega t$ dalam identitas yang sama. Untuk $\omega\ne0$, sudut $\omega t+\phi$ mencakup seluruh real ketika $t$ real, sehingga range $[-R,R]$ jika $R>0$.

Untuk $\omega=0$, fungsi awal konstan $B$ dan representasi menjadi $R\sin\phi=B$. Dalam kasus ini $R$ bukan amplitudo variasi grafik: grafik tidak berubah terhadap waktu.

Jika frekuensi berbeda, misalnya $3\sin2x+4\cos5x$, satu fase tetap pada satu frekuensi tidak dapat diperoleh melalui pembuktian di atas. Syarat kedua komponen mempunyai masukan sudut yang sama merupakan bagian dari identitas.

Terdapat kondisi khusus ketika salah satu koefisien nol atau fungsi-fungsi secara aljabar sebenarnya memiliki frekuensi sama. Jangan menganggap penjumlahan dua frekuensi selalu dapat menjadi satu sinus melalui formula amplitudo ini.

## 7. Ringkasan cara memakai identitas

| Tujuan | Pilihan metode |
| --- | --- |
| Nilai sudut baru dari sudut dikenal | penjumlahan atau selisih |
| Sudut dua kali lebih besar | identitas sudut ganda |
| Menurunkan pangkat fungsi trig | reduksi pangkat |
| Menentukan nilai setengah sudut | reduksi pangkat ditambah pemeriksaan kuadran |
| Pangkat tangen/hasil bagi sudut | cek domain sebelum pembagian |
| Kelipatan tiga, empat, lima, dan seterusnya | rekursi rumus penjumlahan |
| Produk dua trig menjadi jumlah | produk-ke-jumlah |
| Jumlah/selisih menjadi produk | jumlah-ke-produk |
| Satu sinus dari dua komponen berfrekuensi sama | dekomposisi amplitudo–fase |

Identitas bukan manipulasi simbol tanpa syarat. Setiap perubahan bentuk harus mempertahankan kesamaan pada domain yang dimaksud. Jika kita mengambil akar, menentukan tanda adalah langkah tambahan. Jika membagi, penyebut harus bukan nol.

**Kredit sumber.** R1 Serge Lang, *Basic Mathematics* (1971), §§11.4–11.5 hlm. 266–277: tangen, identitas selisih, sudut ganda, reduksi pangkat, setengah sudut beserta tanda, sudut kelipatan tinggi, dan produk-ke-jumlah (khususnya Latihan 13 hlm. 277). Latihan 12 hlm. 277 menerapkan batas $2\sin x\cos x$; bab ini memakai contoh luas panel geometri orisinal. R1 §11.6 hlm. 277–280: rotasi koordinat, matriks dan komposisi; interpretasi matriks diambil sebagai jembatan, sedangkan teori rotasi lebih luas dipelajari dalam Basic Math dan Linear Algebra. R7 Courant, Robbins dan Stewart, *What Is Mathematics?* edisi 2, II §5 hlm. 88–103 dan Appendix hlm. 525–526 (cakupan sumber sebelumnya telah diaudit tim): identitas, geometri trigonometri, dan representasi komponen sudut. Rumus jumlah-ke-produk, rekursi, analisis domain dan dekomposisi dikembangkan dalam uraian asli ini dari formula dasar.

Asal istilah dapat ditelusuri melalui entri [identity](https://www.etymonline.com/word/identity), [reduction](https://www.etymonline.com/word/reduction), [recurrence](https://www.etymonline.com/word/recurrence), [amplitude](https://www.etymonline.com/word/amplitude) dan [phase](https://www.etymonline.com/word/phase). Etimologi membantu mengingat konsep; pembenaran identitas tetap berupa bukti aljabar dan geometri.

## 8. Latihan bertingkat

Tuliskan identitas yang dipakai, syarat domain bila ada pembagian, dan alasan tanda jika mengambil akar. Kerjakan dalam bentuk eksak. Pada fase, cukup satu perwakilan sudut yang memenuhi kedua koefisien.

### A. Selisih sudut dan tangen

1. Turunkan $\sin(u-v)$ dari rumus penjumlahan dan paritas sinus/kosinus.
2. Turunkan $\cos(u-v)$ dengan cara yang sama.
3. Hitung $\sin(11\pi/12)$ menggunakan $\pi-\pi/12$ dan identitas selisih.
4. Hitung $\cos(13\pi/12)$ menggunakan $\pi+\pi/12$.
5. Hitung $\tan(5\pi/12)$ menggunakan $\pi/4+\pi/6$.
6. Jika $\sin u=5/13$, $\cos u>0$ dan $\sin v=-3/5$, $\cos v>0$, hitung $\sin(u-v)$ dan $\cos(u-v)$.
7. Untuk $\tan u=2$ dan $\tan v=-1/3$, hitung $\tan(u+v)$ serta $\tan(u-v)$. Periksa penyebut.
8. Jika $\tan u=3$ dan $\tan v=1/3$, apakah rumus $\tan(u+v)$ memberi nilai real?
9. Untuk $u=\pi/2,v=-\pi/6$, hitung $\tan(u+v)$ melalui sudut jumlah. Jelaskan mengapa bentuk jumlah dua tangen tidak berlaku.
10. Buktikan

```math
\tan u-\tan v
=\frac{\sin(u-v)}{\cos u\cos v}
```

dengan menyatakan domain.

### B. Sudut ganda, setengah dan reduksi

11. Turunkan ketiga bentuk $\cos2x$ mulai dari rumus penjumlahan.
12. Jika $\sin x=8/17$ dan $x\in(\pi/2,\pi)$, hitung $\sin2x,\cos2x$.
13. Jika $\cos x=-7/25$ tanpa informasi kuadran, tentukan semua kemungkinan $\sin2x$ dan nilai unik $\cos2x$.
14. Jika $\tan x=-3/5$, hitung $\tan2x$ dan periksa domain.
15. Mengapa formula $\tan2x=2\tan x/(1-\tan^2x)$ tidak berlaku di $x=\pi/4$? Apa status $\tan2x$ di titik itu?
16. Bandingkan $\sin^2(\pi/3)$, $\sin((\pi/3)^2)$ dan $\sin(2\pi/3)$. Tentukan dua yang mudah dihitung secara eksak dan jelaskan perbedaan operasi.
17. Ubah $\cos^22x$ menjadi kombinasi konstanta dan kosinus.
18. Ubah $\sin^2x\cos^2x$ menjadi kombinasi konstanta dan kosinus dengan memakai $\sin2x$.
19. Ubah $\cos^4x-\sin^4x$ menjadi formula tanpa pangkat empat.
20. Jika $\cos x=3/5$ dan $0<x<\pi/2$, hitung $\sin(x/2)$ dan $\cos(x/2)$.
21. Untuk nilai kosinus yang sama tetapi $3\pi/2<x<2\pi$, hitung kedua nilai setengah sudut lagi.
22. Hitung $\sin(5\pi/8)$ dan $\cos(5\pi/8)$ dari kosinus $5\pi/4$.
23. Berikan dua sudut $x_1,x_2$ dengan sinus dan kosinus awal sama tetapi kosinus setengah sudut berbeda tanda.
24. Untuk $x=2\pi$, evaluasi $\tan(x/2)$, $\sin x/(1+\cos x)$, dan $(1-\cos x)/\sin x$ bila terdefinisi.
25. Jika $\cos x=-3/5$ dan $x\in(\pi,3\pi/2)$, tentukan $\tan(x/2)$ dan periksa tanda.

### C. Kelipatan, rekurensi dan rotasi

26. Turunkan $\sin3x=3\sin x-4\sin^3x$ memakai formula penjumlahan.
27. Jika $\sin x=1/3$, hitung $\sin3x$ tanpa menentukan kuadran.
28. Jika $\cos x=-2/3$, hitung $\cos3x$ tanpa menentukan kuadran.
29. Nyatakan $\cos4x$ sebagai polinomial dari $\cos x$ dan evaluasi untuk $\cos x=1/2$.
30. Turunkan rekurensi $C_{n+1}=2\cos x\,C_n-C_{n-1}$.
31. Gunakan rekurensi kosinus untuk mencari $C_5$ ketika $x=\pi/3$, dimulai dari $C_0=1$, $C_1=1/2$.
32. Gunakan formula sudut lima untuk mencari $\sin5x$ jika $\sin x=1/2$.
33. Rotasikan titik $(2,-1)$ melalui sudut $\pi/6$ berlawanan arah jarum jam dengan matriks rotasi.
34. Sebuah titik dirotasi berturut-turut sebesar $\pi/3$ dan $-\pi/6$ terhadap pusat yang sama (titik asal). Tulis matriks total dan hasil rotasi titik $(0,4)$.

### D. Produk-ke-jumlah, jumlah-ke-produk dan dekomposisi

35. Ubah $8\sin6x\sin x$ menjadi selisih kosinus.
36. Ubah $10\cos4x\cos7x$ menjadi jumlah kosinus.
37. Ubah $4\sin2x\cos5x$ menjadi jumlah atau selisih sinus.
38. Ubah $6\cos5x\sin3x$ menjadi jumlah atau selisih sinus.
39. Sederhanakan $\sin8x+\sin2x$ dalam bentuk produk.
40. Sederhanakan $\sin10x-\sin4x$ dalam bentuk produk.
41. Sederhanakan $\cos9x+\cos3x$ dalam bentuk produk.
42. Sederhanakan $\cos6x-\cos(-2x)$ dalam bentuk produk.
43. Nyatakan $\sin7x+\sin5x$ sebagai satu produk dan tentukan satu selubung nilai absolutnya.
44. Nyatakan $\sqrt3\sin x-\cos x$ sebagai $R\sin(x+\phi)$ dengan $R>0$, $\phi\in[0,2\pi)$. Tentukan maksimum global dan satu masukan pencapaiannya.
45. Nyatakan $-\sin x-\sqrt3\cos x$ sebagai $R\sin(x+\phi)$ dengan syarat fase yang sama.
46. Nyatakan $4\cos x+3\sin x$ sebagai $R\cos(x-\psi)$. Berikan $\cos\psi,\sin\psi$ dan range fungsi.
47. Untuk $G(t)=2\sin5t+2\sqrt3\cos5t$, tulis representasi satu sinus, range dan satu masukan saat mencapai maksimum.
48. Sebuah panel memiliki panjang sisi $10\sin\theta$ meter dan $4\cos\theta$ meter dengan $0<\theta<\pi/2$. Tentukan luas maksimum tanpa kalkulus, serta sudut pencapaiannya.
49. Buktikan batas $|A\sin x+B\cos x|\le\sqrt{A^2+B^2}$ dengan mengembangkan penjumlahan dua kuadrat, bukan memakai dekomposisi fase.
50. Untuk $F(x)=3\sin0x+4\cos0x$, tentukan range. Apakah $\sqrt{3^2+4^2}$ masih merupakan nilai maksimum yang dicapai?

## 9. Solusi latihan

### A. Selisih sudut dan tangen

**1.** Ganti $v$ dengan $-v$ dalam rumus penjumlahan. Paritas kosinus memberi $\cos(-v)=\cos v$, sedangkan paritas sinus memberi $\sin(-v)=-\sin v$. Maka

```math
\sin(u-v)=\sin u\cos v-\cos u\sin v.
```

**2.** Ganti $v$ dengan $-v$ dalam formula kosinus penjumlahan. Tanda minus awal bertemu tanda minus sinus, menghasilkan

```math
\cos(u-v)=\cos u\cos v+\sin u\sin v.
```

**3.** Sudut $11\pi/12=\pi-\pi/12$. Rumus selisih sinus memberikan $\sin(\pi-\pi/12)=\sin(\pi/12)$, yaitu $(\sqrt6-\sqrt2)/4$.

**4.** Putaran setengah membalik tanda kosinus:

```math
\cos(13\pi/12)=-\cos(\pi/12)
=-\frac{\sqrt6+\sqrt2}{4}.
```

**5.** Karena $\tan(\pi/4)=1$, $\tan(\pi/6)=1/\sqrt3$ dan penyebut $1-1/\sqrt3\ne0$,

```math
\tan(5\pi/12)
=\frac{1+1/\sqrt3}{1-1/\sqrt3}
=2+\sqrt3.
```

**6.** $\cos u=12/13$, $\cos v=4/5$ karena keduanya positif.

```math
\sin(u-v)=\frac5{13}\frac45-\frac{12}{13}\frac{-3}{5}
=\frac{56}{65},
```

```math
\cos(u-v)=\frac{12}{13}\frac45+\frac5{13}\frac{-3}{5}
=\frac{33}{65}.
```

Kedua hasil positif dan memenuhi identitas Pythagoras.

**7.** Untuk jumlah, penyebut $1-2(-1/3)=5/3$ bukan nol, pembilang $2-1/3=5/3$. Jadi $\tan(u+v)=1$.

Untuk selisih, penyebut $1+2(-1/3)=1/3$, pembilang $2+1/3=7/3$. Maka $\tan(u-v)=7$.

**8.** Penyebut $1-3(1/3)=0$. Di bawah syarat bahwa kedua tangen individu terdefinisi, ini berarti $\cos(u+v)=0$. Jadi $\tan(u+v)$ tidak terdefinisi.

**9.** Sudut jumlah $\pi/3$, sehingga tangennya $\sqrt3$. Tangen $u=\pi/2$ sendiri tidak terdefinisi, jadi penggunaan rumus jumlah dua tangen akan tidak sah.

**10.** Pada $\cos u\ne0,\cos v\ne0$, satukan penyebut:

```math
\begin{aligned}
\tan u-\tan v
&=\frac{\sin u\cos v-\sin v\cos u}
{\cos u\cos v}\\
&=\frac{\sin(u-v)}{\cos u\cos v}.
\end{aligned}
```

Berbeda dari formula $\tan(u-v)$, identitas ini tidak memerlukan $\cos(u-v)\ne0$.

### B. Sudut ganda, setengah dan reduksi

**11.** Langsung dari penjumlahan $\cos2x=\cos^2x-\sin^2x$. Gunakan Pythagoras untuk mengganti sinus kuadrat menjadi $1-\cos^2x$, atau mengganti kosinus kuadrat menjadi $1-\sin^2x$. Hasilnya berturut-turut $2\cos^2x-1$ dan $1-2\sin^2x$.

**12.** Kuadran kedua memaksa $\cos x=-15/17$. Maka

```math
\sin2x=2\frac8{17}\frac{-15}{17}=-\frac{240}{289},
```

```math
\cos2x=1-2\frac{64}{289}=\frac{161}{289}.
```

**13.** Besar sinus $24/25$, tandanya belum diketahui. Karena kosinus $-7/25$, sinus ganda mempunyai dua kemungkinan $\pm336/625$. Kosinus ganda unik:

```math
2(49/625)-1=-527/625.
```

**14.** Tangen individu sah. Penyebut $1-9/25=16/25\ne0$. Maka

```math
\tan2x=\frac{-6/5}{16/25}=-\frac{15}{8}.
```

**15.** Tangen $x$ sendiri 1, tetapi penyebut menjadi nol. Di sudut ganda $\pi/2$, kosinus nol sehingga tangen memang tidak terdefinisi.

**16.** $\sin^2(\pi/3)=(\sqrt3/2)^2=3/4$, sedangkan $\sin(2\pi/3)=\sqrt3/2$. Ekspresi $\sin((\pi/3)^2)=\sin(\pi^2/9)$ mempunyai sudut berbeda dan tidak dapat diganti dengan salah satu nilai tersebut melalui hukum pangkat. Ia tetap dapat dinyatakan eksak dengan formula itu. Bahkan karena $3<\pi<4$, kita mempunyai $\pi/3<\pi^2/9<\pi/2$. Sinus naik ketat pada interval itu, sehingga $\sin(\pi^2/9)>\sqrt3/2>3/4$. Urutan ketiganya: $\sin^2(\pi/3)<\sin(2\pi/3)<\sin((\pi/3)^2)$.

**17.** Ganti $x$ pada formula reduksi oleh $2x$: $\cos^22x=(1+\cos4x)/2$.

**18.** $\sin^2x\cos^2x=\sin^22x/4$. Reduksi sudut ganda memberi

```math
\sin^2x\cos^2x=\frac{1-\cos4x}{8}.
```

**19.** Gunakan selisih dua kuadrat:

```math
(\cos^2x-\sin^2x)(\cos^2x+\sin^2x)=\cos2x.
```

**20.** Sudut setengah berada di kuadran pertama. Jadi $\sin(x/2)=\sqrt{(1-3/5)/2}=1/\sqrt5$ dan $\cos(x/2)=\sqrt{(1+3/5)/2}=2/\sqrt5$.

**21.** Sekarang $x/2\in(3\pi/4,\pi)$, kuadran kedua. Sinus tetap $1/\sqrt5$, kosinus berubah menjadi $-2/\sqrt5$.

**22.** Kosinus $5\pi/4=-\sqrt2/2$. Sudut setengah $5\pi/8$ di kuadran kedua. Maka

```math
\sin(5\pi/8)=\frac{\sqrt{2+\sqrt2}}2,\qquad
\cos(5\pi/8)=-\frac{\sqrt{2-\sqrt2}}2.
```

**23.** Misalnya $x_1=\pi/3,x_2=7\pi/3$. Keduanya berbeda satu putaran penuh. Sudut setengah $\pi/6$ dan $7\pi/6$ menghasilkan kosinus $\sqrt3/2$ dan $-\sqrt3/2$.

**24.** $\tan(\pi)=0$. Bentuk $\sin2\pi/(1+\cos2\pi)=0/2=0$. Bentuk $(1-\cos2\pi)/\sin2\pi=0/0$ tidak terdefinisi.

**25.** Kuadran setengah adalah kedua, maka tangen negatif. Dari rumus besar nilai tangen setengah,

```math
|\tan(x/2)|=\sqrt{\frac{1+3/5}{1-3/5}}=2.
```

Maka $\tan(x/2)=-2$.

### C. Kelipatan, rekurensi dan rotasi

**26.** Mulai $\sin3x=\sin2x\cos x+\cos2x\sin x$. Substitusi sudut ganda memberi $3\sin x\cos^2x-\sin^3x$. Ganti $\cos^2x=1-\sin^2x$ untuk memperoleh $3\sin x-4\sin^3x$.

**27.**

```math
\sin3x=3(1/3)-4(1/27)=23/27.
```

Sudut tiga sinus hanya bergantung pada sinus awal melalui polinomial yang sama, sehingga informasi tambahan kuadran tidak diperlukan.

**28.**

```math
\cos3x=4(-2/3)^3-3(-2/3)
=-32/27+2=22/27.
```

**29.** $\cos4x=8\cos^4x-8\cos^2x+1$. Masukkan $c=1/2$:

```math
8(1/16)-8(1/4)+1=-1/2.
```

**30.** Dari formula penjumlahan dan selisih:

```math
\begin{aligned}
C_{n+1}&=C_n\cos x-S_n\sin x,\\
C_{n-1}&=C_n\cos x+S_n\sin x.
\end{aligned}
```

Jumlahkan untuk memperoleh $C_{n+1}+C_{n-1}=2\cos x\,C_n$, lalu pindahkan $C_{n-1}$.

**31.** Karena $2\cos(\pi/3)=1$, rekurensinya $C_{n+1}=C_n-C_{n-1}$. Dengan $C_0=1,C_1=1/2$:

```math
C_2=-1/2,\quad C_3=-1,\quad C_4=-1/2,\quad C_5=1/2.
```

**32.** $\sin5x=16s^5-20s^3+5s$. Untuk $s=1/2$, hasil

```math
16/32-20/8+5/2=1/2.
```

**33.** Matriks rotasi sudut $\pi/6$ memuat kosinus $\sqrt3/2$ dan sinus $1/2$. Hasil:

```math
\begin{pmatrix}
\sqrt3/2&-1/2\\
1/2&\sqrt3/2
\end{pmatrix}
\begin{pmatrix}2\\-1\end{pmatrix}
=
\begin{pmatrix}
\sqrt3+1/2\\
1-\sqrt3/2
\end{pmatrix}.
```

**34.** Sudut total $\pi/3-\pi/6=\pi/6$. Matriksnya

```math
\begin{pmatrix}
\sqrt3/2&-1/2\\
1/2&\sqrt3/2
\end{pmatrix}.
```

Diterapkan pada $(0,4)$ memberikan $(-2,2\sqrt3)$.

### D. Produk-ke-jumlah, jumlah-ke-produk dan dekomposisi

**35.** $4(\cos5x-\cos7x)$.

**36.** $5(\cos3x+\cos11x)$ karena $\cos(-3x)=\cos3x$.

**37.** $2(\sin7x-\sin3x)$. Tanda minus dari $\sin(-3x)$.

**38.** $6\sin3x\cos5x=3(\sin8x-\sin2x)$.

**39.** Rata-rata kedua sudut $5x$ dan setengah selisih $3x$, sehingga $2\sin5x\cos3x$.

**40.** Rata-rata $7x$ dan setengah selisih $3x$, sehingga $2\cos7x\sin3x$.

**41.** Hasil $2\cos6x\cos3x$.

**42.** Gunakan $\cos(-2x)=\cos2x$, lalu formula selisih: $-2\sin4x\sin2x$. Menggunakan sudut $6x$ dan $-2x$ langsung juga menghasilkan produk yang sama.

**43.** Produk $2\sin6x\cos x$. Karena $|\sin6x|\le1$, besar fungsi tidak melebihi $2|\cos x|$. Selubung dapat ditulis $-2|\cos x|$ dan $2|\cos x|$.

**44.** $R=\sqrt{3+1}=2$, $\cos\phi=\sqrt3/2$, $\sin\phi=-1/2$. Fase dalam interval yang diminta $11\pi/6$. Bentuknya $2\sin(x+11\pi/6)$, maksimum 2. Pilih $x=2\pi/3$, sebab $2\pi/3+11\pi/6=5\pi/2$, tempat sinus 1.

**45.** $R=2$, $\cos\phi=-1/2$, $\sin\phi=-\sqrt3/2$. Fase $4\pi/3$. Bentuknya $2\sin(x+4\pi/3)$.

**46.** $R=5$, $\cos\psi=4/5$, $\sin\psi=3/5$. Dengan sudut yang memenuhi kedua syarat tersebut, bentuk $5\cos(x-\psi)$ dan range $[-5,5]$.

**47.** $R=\sqrt{4+12}=4$, $\cos\phi=1/2$, $\sin\phi=\sqrt3/2$, fase $\pi/3$. Bentuk $4\sin(5t+\pi/3)$. Range $[-4,4]$. Salah satu maksimum dicapai ketika $5t+\pi/3=\pi/2$, yaitu $t=\pi/30$.

**48.** Luas $40\sin\theta\cos\theta=20\sin2\theta$. Nilai maksimum 20 meter persegi pada $\theta=\pi/4$, yang berada dalam domain.

**49.** Ekspansi memberi

```math
\begin{aligned}
&(A\sin x+B\cos x)^2+(A\cos x-B\sin x)^2\\
&=A^2(\sin^2x+\cos^2x)+B^2(\cos^2x+\sin^2x)\\
&=A^2+B^2.
\end{aligned}
```

Kuadrat kedua taknegatif, jadi kuadrat pertama paling tinggi $A^2+B^2$. Ambil akar nonnegatif untuk memperoleh batas yang diminta.

**50.** Karena $\sin0=0$ dan $\cos0=1$, $F(x)=4$ untuk seluruh $x$. Range $\{4\}$. Besaran 5 masih batas atas, tetapi tidak dicapai dan bukan maksimum fungsi.

## 10. Evaluasi penguasaan

1. Hitung $\sin(5\pi/12)$ dengan penjumlahan $\pi/4+\pi/6$, dan jelaskan tanda.
2. Untuk $u=\pi/4$ dan $v=3\pi/4$, periksa apakah $\tan(u+v)$ dan $\tan(u-v)$ sah. Jelaskan melalui penyebut formula.
3. Jika $\sin x=-9/41$ dan $x$ di kuadran keempat, hitung $\sin2x,\cos2x$.
4. Jika $\cos x=-5/13$ dan $x\in(\pi,3\pi/2)$, tentukan $\sin(x/2),\cos(x/2)$ dan $\tan(x/2)$.
5. Tuliskan $\sin^4x+\cos^4x$ sebagai kombinasi konstanta dan $\cos4x$.
6. Buktikan bahwa $\cos3x=4\cos^3x-3\cos x$ dari rumus penjumlahan. Evaluasi ketika $\cos x=1/4$.
7. Ubah $2\sin8x\cos3x$ menjadi jumlah, lalu ubah $\cos8x-\cos2x$ menjadi produk.
8. Dekomposisikan $-\cos x+\sin x$ menjadi $R\sin(x+\phi)$ untuk $R>0,0\le\phi<2\pi$. Tentukan range dan semua masukan yang menghasilkan maksimum.
9. Untuk $F(t)=5\sin2t-12\cos2t$, cari amplitudo dan nilai sinus/kosinus fase yang tepat. Buktikan bahwa maksimum tercapai dan tuliskan satu persamaan yang menentukan semua masukan maksimum.
10. Model luas $A(\theta)=18\sin\theta\cos\theta$ hanya berlaku pada interval $0<\theta\le\pi/6$. Tentukan maksimum pada domain itu serta jelaskan mengapa nilai maksimum dari fungsi pada seluruh real tidak otomatis sah.

## 11. Solusi evaluasi

**1.**

```math
\begin{aligned}
\sin(5\pi/12)
&=\sin(\pi/4)\cos(\pi/6)+\cos(\pi/4)\sin(\pi/6)\\
&=(\sqrt6+\sqrt2)/4.
\end{aligned}
```

Kedua suku positif karena sudut berada pada kuadran pertama.

**2.** Tangen $u=1$ dan tangen $v=-1$. Untuk jumlah, penyebut $1-1(-1)=2$ bukan nol dan pembilang nol, maka $\tan(u+v)=0$, sesuai dengan $u+v=\pi$. Untuk selisih, penyebut $1+1(-1)=0$, maka $\tan(u-v)$ tidak terdefinisi, sesuai dengan $u-v=-\pi/2$.

**3.** Kuadran keempat memberi $\cos x=40/41$. Maka

```math
\sin2x=2(-9/41)(40/41)=-720/1681,
```

```math
\cos2x=1-2(81/1681)=1519/1681.
```

**4.** Sudut setengah berada di kuadran kedua. Maka

```math
\sin(x/2)=3/\sqrt{13},\qquad
\cos(x/2)=-2/\sqrt{13}.
```

Tangen $-3/2$.

**5.** Gunakan $(\sin^2x+\cos^2x)^2=1$. Jadi $\sin^4x+\cos^4x=1-2\sin^2x\cos^2x$.

Karena $\sin^2x\cos^2x=(1-\cos4x)/8$, hasil

```math
\sin^4x+\cos^4x=\frac34+\frac14\cos4x.
```

**6.** Dari $\cos3x=\cos2x\cos x-\sin2x\sin x$, substitusi sudut ganda:

```math
\cos3x=\cos^3x-3\cos x\sin^2x
=4\cos^3x-3\cos x.
```

Untuk $\cos x=1/4$, hasil $4/64-3/4=-11/16$.

**7.** Produk pertama $\sin11x+\sin5x$. Selisih berikutnya $-2\sin5x\sin3x$.

**8.** $A=1,B=-1,R=\sqrt2$. Fase memenuhi $\cos\phi=1/\sqrt2,\sin\phi=-1/\sqrt2$, sehingga $\phi=7\pi/4$. Bentuk $\sqrt2\sin(x+7\pi/4)$ dan range $[-\sqrt2,\sqrt2]$. Maksimum tercapai saat $x+7\pi/4=\pi/2+2n\pi$, yaitu

```math
x=-5\pi/4+2n\pi,\qquad n\in\mathbb Z.
```

**9.** $R=\sqrt{25+144}=13$. Dalam konvensi sinus, $\cos\phi=5/13,\sin\phi=-12/13$ (kuadran keempat). Bentuk $13\sin(2t+\phi)$. Karena masukan $2t+\phi$ mencakup seluruh real, maksimum 13 dicapai tepat ketika

```math
2t+\phi=\pi/2+2n\pi,\qquad n\in\mathbb Z.
```

**10.** $A(\theta)=9\sin2\theta$. Domain sudut ganda $(0,\pi/3]$ terletak pada interval sinus naik ketat. Maka maksimum dicapai pada $\theta=\pi/6$ dan bernilai $9\sqrt3/2$. Nilai global 9 membutuhkan $\theta=\pi/4$ hingga pengulangan periode yang tidak termasuk domain model. Jadi batas harus dibaca bersama domain.

### Gerbang kesiapan

Anda siap mempelajari persamaan trig berkala jika mampu menurunkan identitas selisih, sudut ganda, dan produk-ke-jumlah; memilih tanda akar setengah sudut secara konsisten; serta memeriksa setiap penyebut ketika memakai tangen.

Cobalah membentuk satu sinus dari $A\sin x+B\cos x$ tanpa menghafal letak fase. Definisikan $R$, tentukan dua koordinat lingkaran satuan, pilih kuadran yang sesuai, lalu kembangkan kembali untuk memastikan kedua koefisien benar. Ini merupakan pemeriksaan yang dapat digunakan pada rangkaian matematika berikutnya.
