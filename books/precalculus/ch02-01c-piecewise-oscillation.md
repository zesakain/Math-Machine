# Bab PC 2.1 C — Grafik yang tidak dapat digambar dengan satu garis

Pada bagian sebelumnya, kita mempelajari transformasi grafik. Kini kita akan membuat fungsi dengan memilih aturan yang berbeda pada wilayah masukan yang berbeda. Kita juga akan melihat grafik yang memiliki terlalu banyak titik atau terlalu banyak perubahan untuk diwakili dengan gambar yang sempurna.

**Prasyarat:** interval, bilangan bulat dan real, pecahan dalam bentuk paling sederhana, nilai mutlak, grafik fungsi, dan komposisi. Pengetahuan tentang sinus cukup sebatas lingkaran satuan; pembahasan trigonometri sistematis menyusul.

## 1. Memilih aturan berdasarkan masukan

Bayangkan biaya yang berbeda untuk penggunaan di bawah dan di atas ambang tertentu. Jika biaya untuk 3 jam ialah 6 satuan, dan setiap jam sesudahnya dihitung dengan tarif lain, satu rumus saja mungkin tidak nyaman.

Kita dapat menggunakan *fungsi per bagian* (piecewise function): satu fungsi yang merumuskan keluarannya dengan beberapa aturan, masing-masing berlaku pada himpunan masukan tertentu. Kata *piece* dalam bahasa Inggris berarti bagian; *-wise* menunjukkan cara. Pemilihan kasus adalah bagian dari definisi, bukan prosedur menebak dari gambar.

Contoh:

```math
F(x)=
\begin{cases}
2x,&0\le x<3,\\
6+(x-3),&3\le x.
\end{cases}
```

Untuk masukan $x=2$, gunakan aturan pertama dan dapatkan $F(2)=4$. Untuk $x=3$, gunakan aturan kedua dan dapatkan $F(3)=6$. Kedua rumus menghasilkan 6 di batas, meskipun aturan pertama tidak berlaku tepat di sana.

Untuk $x=5$, aturan kedua memberikan $F(5)=8$. Masukan negatif tidak termasuk domain.

### Partisi, celah, dan tumpang tindih

Himpunan kasus yang tidak beririsan dan gabungannya sama dengan domain dinamakan *partisi*. Istilah *partition* berkaitan dengan membagi menjadi bagian. Misalnya interval $(-\infty,0)$ dan $[0,\infty)$ mempartisi $\mathbb R$.

- Jika suatu titik domain tidak masuk kasus mana pun, fungsi belum terdefinisi di titik itu.
- Jika suatu titik masuk dua kasus dengan keluaran berbeda, definisi gagal menjadi fungsi.
- Jika dua kasus beririsan tetapi memberi hasil sama pada seluruh irisan, aturan tetap menentukan fungsi; partisinya dapat diperbaiki supaya lebih jelas.

Contoh bermasalah: jika $G(x)=x-1$ untuk $x\le 2$ dan $G(x)=x+1$ untuk $x\ge 2$, maka $G(2)$ sekaligus menjadi 1 dan 3. Menggambar dua titik tidak menyelesaikan masalah definisi.

Jika kedua syarat diganti menjadi $x<2$ dan $x>2$, tidak ada aturan pada $x=2$. Ini boleh sebagai fungsi dengan domain $\mathbb R\setminus\{2\}$, tetapi tidak boleh jika domain yang dijanjikan adalah $\mathbb R$.

### Menggabungkan aturan dengan domain yang sah

Anggap kita menginginkan

```math
H(x)=
\begin{cases}
\sqrt{x+1},&x\le 2,\\
\frac{1}{x-4},&x>2.
\end{cases}
```

Aturan pertama memerlukan $x+1\ge0$, sehingga domain bagian pertama adalah $[-1,2]$.

Aturan kedua memerlukan $x\ne4$; domainnya menjadi $(2,4)\cup(4,\infty)$.

Gabungan dua domain tersebut adalah

```math
[-1,4)\cup(4,\infty).
```

Syarat kasus tidak menghapus syarat operasi seperti akar real dan larangan membagi nol. Jika dikehendaki nilai $H(4)$, tambahkan kasus yang terpisah dengan suatu keluaran yang dipilih secara eksplisit.

### Fungsi tanda dan penjepitan nilai

Fungsi tanda (*sign function*) memberi informasi apakah masukan negatif, nol, atau positif:

```math
\operatorname{sgn}(x)=
\begin{cases}
-1,&x<0,\\
0,&x=0,\\
1,&x>0.
\end{cases}
```

Kita dapat menyatakan nilai mutlak melalui tanda: $|x|=x\operatorname{sgn}(x)$ untuk seluruh $x\in\mathbb R$. Pembuktiannya cukup memeriksa ketiga kasus, bukan mengandaikan $x$ selalu positif.

Fungsi $M(x)=\max(x-3,0)$ meniadakan nilai negatif. Bila $x<3$, keluaran 0; bila $x\ge3$, keluaran $x-3$. Pada batas, kedua nilai sama.

Fungsi $C(x)=\min(\max(x,0),2)$ membatasi keluaran di antara 0 dan 2. Kita mendapatkan 0 untuk $x<0$, $x$ untuk $0\le x\le2$, dan 2 untuk $x>2$. Ini kerap dinamakan penjepitan (*clamping*). Makna matematisnya adalah memilih minimum dan maksimum sesuai urutan.

**Kredit:** R4, Spivak, *Calculus*, edisi 4 (2008), Bab 4, hlm. 60–65; R7, Courant–Robbins, revisi Stewart, *What Is Mathematics?*, edisi 2 (1996), Bab VI §1, hlm. 273–289.

## 2. Menempelkan grafik pada batas

Misalkan kita hendak menggambar

```math
P(x)=
\begin{cases}
x+2,&x<1,\\
5-x,&x\ge1.
\end{cases}
```

Garis pertama mendekati titik $(1,3)$, tetapi titik itu tidak menjadi anggota grafik. Tandai dengan lingkaran kosong. Garis kedua memuat titik $(1,4)$, sehingga tandai dengan titik penuh. Kedua tanda ini adalah konvensi gambar mengenai keanggotaan, bukan bentuk geometris baru.

Bila kita mengubah tanda ketaksamaan dari $x<1$ menjadi $x\le1$ dan dari $x\ge1$ menjadi $x>1$, nilai pada $x=1$ berubah dari 4 menjadi 3. Grafik yang lain tetap sama. Dengan resolusi gambar yang terbatas, perbedaan satu titik mudah terlewat.

Untuk menyambungkan dua bagian supaya keluaran di ambang sama, kita dapat menyelesaikan persamaan. Misalkan

```math
K(x)=
\begin{cases}
2x-1,&x<4,\\
ax+3,&x\ge4.
\end{cases}
```

Kelanjutan aturan pertama pada $x=4$ memberi $7$. Agar aturan kedua cocok di batas, selesaikan $4a+3=7$, sehingga $a=1$. Kesamaan keluaran batas membantu kedua garis bertemu; kesamaan arah atau kemiringan adalah persoalan terpisah.

### Interpolasi garis per interval

Kita dapat membangun grafik melalui titik yang nilainya ditentukan, tanpa satu polinomial global. Untuk titik $(u,A)$ dan $(v,B)$ dengan $u<v$, garis melalui keduanya mempunyai aturan

```math
L(x)=A+\frac{B-A}{v-u}(x-u).
```

Apabila $x=u$, hasilnya $A$. Apabila $x=v$, hasilnya $B$. Jadi rumus ini terverifikasi pada kedua ujung.

Sebagai contoh baru, ambil titik $t_n=2^{-n}$ untuk bilangan bulat $n\ge0$, dengan tinggi $w_n=(-1)^n$. Hubungkan titik berurutan menggunakan $L$ pada $[t_{n+1},t_n]$:

```math
Q(x)=w_{n+1}+\frac{w_n-w_{n+1}}{t_n-t_{n+1}}(x-t_{n+1}).
```

Aturan tetangga sepakat pada ujung bersama karena sama-sama menggunakan tinggi $w_n$. Setiap $x$ di $(0,1]$ termasuk setidaknya satu interval, dan tiap interval memberikan keluaran unik. Nilai $x=0$ belum ditentukan. Untuk menggambar bagian negatif, kita boleh mendefinisikan $Q(-x)=Q(x)$; di luar $[-1,1]$ kita boleh memilih tinggi 1.

Grafik ini berganti antara tinggi 1 dan -1 berulang kali pada interval yang semakin kecil. Ia tidak bisa digambar sempurna dekat nol. Gambar ruas hanya menunjukkan pola yang didefinisikan secara eksak oleh rumus.

Dalam versi sumber R4, titik-titik disusun menurut kebalikan bilangan bulat, bukan pangkat dua seperti contoh di atas. Metode menentukan garis pada setiap interval sama.

**Kredit:** R4, Bab 4, hlm. 61–65, khususnya konstruksi ruas garis dan perbedaan satu titik batas. Rumus serta titik latihan di sini merupakan konstruksi baru.

## 3. Fungsi lantai

Fungsi lantai (*floor function*) mengambil bilangan bulat terbesar yang tidak melampaui masukan. Istilah lantai dipakai sebagai metafora: kita turun ke tingkat bilangan bulat yang menahan kita dari bawah. Menurut MacTutor, Kenneth E. Iverson menggunakan istilah floor dan ceiling serta notasi khususnya pada 1962. Notasi lama dalam R4 menggunakan kurung siku.

```math
\lfloor x\rfloor=n
\quad\Longleftrightarrow\quad
n\in\mathbb Z,\ n\le x<n+1.
```

Kita tidak membulatkan ke bilangan bulat terdekat. Contoh:

- $\lfloor 4.8\rfloor=4$, sebab $4\le4.8<5$.
- $\lfloor -4.8\rfloor=-5$, sebab $-5\le-4.8<-4$.
- $\lfloor -2\rfloor=-2$.

Keberadaan sebuah bilangan bulat pembatas mengikuti sifat Archimedes bilangan real; keunikan mengikuti jarak antara bilangan bulat berurutan. Jadi notasi ini benar-benar menentukan fungsi di seluruh $\mathbb R$.

Untuk setiap $n\in\mathbb Z$, grafik memiliki segmen horizontal $y=n$ pada $[n,n+1)$. Titik kiri penuh, titik kanan kosong. Pada $x=n+1$ muncul segmen berikutnya. Titik berbatas ini harus diperhatikan juga di sisi negatif.

Berikut sifat yang berguna. Jika $m\in\mathbb Z$ dan $n=\lfloor x\rfloor$, maka

```math
n+m\le x+m<n+m+1.
```

Definisi lantai langsung memberi

```math
\lfloor x+m\rfloor=\lfloor x\rfloor+m.
```

Syarat $m$ bulat penting. Untuk $x=0.6$ dan $m=0.6$, lantai jumlahnya 1, sedangkan jumlah masing-masing lantai adalah 0.

### Bagian pecahan

Definisikan bagian pecahan (fractional part) dengan simbol $\operatorname{frac}(x)$:

```math
\operatorname{frac}(x)=x-\lfloor x\rfloor.
```

Karena $\lfloor x\rfloor\le x<\lfloor x\rfloor+1$, kita memperoleh

```math
0\le\operatorname{frac}(x)<1.
```

Contoh negatif: $\operatorname{frac}(-3.2)=-3.2-(-4)=0.8$. Bagian pecahan bukan angka yang disalin dari belakang tanda desimal pada bilangan negatif.

Pada interval $[n,n+1)$, grafik bagian pecahan adalah $y=x-n$. Di kiri tingginya 0; di kanan ia mendekati 1 tanpa mencapai nilai tersebut. Setelah melewati bilangan bulat berikutnya, grafik kembali ke 0. Pola ini disebut gigi gergaji (*sawtooth*).

Identitas lantai tambah bilangan bulat menunjukkan $\operatorname{frac}(x+m)=\operatorname{frac}(x)$ untuk $m\in\mathbb Z$. Secara khusus panjang satu ulangan pola adalah 1.

### Akar dari bagian pecahan, dan lantai dari akar

Dua fungsi di bawah menggunakan akar tetapi urutan operasinya berbeda:

```math
A(x)=\sqrt{\operatorname{frac}(x)},\qquad
B(x)=\lfloor\sqrt{x}\rfloor.
```

Fungsi $A$ terdefinisi pada semua real karena bagian pecahan tidak negatif. Pada $[n,n+1)$, rumusnya $\sqrt{x-n}$. Nilainya 0 di kiri dan mendekati 1 di kanan.

Fungsi $B$ hanya terdefinisi pada $x\ge0$. Untuk $k$ bilangan bulat nonnegatif,

```math
B(x)=k
\quad\Longleftrightarrow\quad
k^2\le x<(k+1)^2.
```

Jadi segmen tangga memiliki panjang $2k+1$, semakin panjang ketika $k$ naik. Bandingkan dengan $A$, yang selalu berulang setiap satu satuan.

Kita juga boleh menambahkan kembali bagian bulat:

```math
T(x)=\lfloor x\rfloor+\sqrt{\operatorname{frac}(x)}.
```

Pada $[n,n+1)$, rumusnya $n+\sqrt{x-n}$. Tingginya mulai dari $n$ dan mendekati $n+1$. Bagian berikutnya mulai tepat pada tinggi $n+1$. Ini berbeda dari $A$, yang melompat kembali ke nol.

**Kredit:** R4, Bab 4, problem 17, hlm. 72; R3, Thompson dan Gardner, *Calculus Made Easy*, edisi perluasan 1998, hlm. 15–16, fungsi bilangan bulat terbesar.

## 4. Tangga dari fungsi rasional dan jarak ke bilangan bulat

Sebelum mengambil lantai, periksa apakah rumus di dalamnya terdefinisi. Misalkan $U(x)=\lfloor 2/x\rfloor$. Domainnya $\mathbb R\setminus\{0\}$. Untuk tinggi bulat $k$:

```math
U(x)=k\quad\Longleftrightarrow\quad
k\le\frac2x<k+1.
```

Jika $x>0$, dan $k\ge1$, kalikan dengan $x$, lalu bagi dengan bilangan positif. Hasilnya

```math
\frac{2}{k+1}<x\le\frac2k.
```

Untuk $k=0$, syarat positif memberi $x>2$. Di sisi negatif, $U(x)\le-1$. Jangan mengalikan tanpa memperhatikan tanda $x$; itu akan membalik arah ketaksamaan.

Contoh tinggi -2: $-2\le 2/x<-1$ dengan $x<0$. Kedua ketaksamaan setara dengan $x\le-1$ dan $x>-2$, sehingga bagian grafiknya berada pada $(-2,-1]$. Untuk $k=-1$, kita memperoleh $x\le-2$.

Jika pengambilan kebalikan dilakukan sesudah lantai, perilaku berbeda. Ambil $V(x)=1/\lfloor x\rfloor$. Fungsi ini tidak terdefinisi di $[0,1)$, bukan hanya di nol. Pada $[n,n+1)$ dengan $n\ne0$, nilainya tetap $1/n$.

Konstruksi lantai terhadap hasil bagi lain memakai langkah yang sama. Misalnya $W(x)=\lfloor x/(x-1)\rfloor$ tidak mempunyai nilai di 1. Untuk menemukan setiap tingkat, selesaikan $k\le x/(x-1)<k+1$ dengan memisahkan $x<1$ dan $x>1$.

### Jarak ke bilangan bulat terdekat

Untuk menghindari benturan notasi dengan bagian pecahan, definisikan

```math
d(x)=\min_{m\in\mathbb Z}|x-m|.
```

Ambil $n=\lfloor x\rfloor$. Bilangan bulat terdekat hanya mungkin $n$ atau $n+1$. Bilangan bulat yang lebih kecil dari $n$ lebih jauh ke kiri, yang lebih besar dari $n+1$ lebih jauh ke kanan.

Maka

```math
d(x)=\min(\operatorname{frac}(x),1-\operatorname{frac}(x)).
```

Jika $x=n$, jaraknya nol. Jika $x=n+1/2$, ada dua bilangan bulat terdekat, tetapi jarak minimumnya tetap unik, yaitu $1/2$.

Di setiap $[n,n+1]$ grafik membentuk segitiga. Tingginya naik dari 0 ke $1/2$ pada setengah pertama, lalu turun lagi ke 0 pada setengah kedua. Tidak ada lompatan nilai di ujung.

Sifat simetri: karena $m$ bulat jika dan hanya jika $-m$ bulat, $d(-x)=d(x)$. Sifat pengulangan: karena $x+m$ menggeser semua jarak dengan cara yang sama, $d(x+m)=d(x)$ untuk $m\in\mathbb Z$.

### Menumpuk pola kecil

Fungsi $d(2x)$ mempunyai dua segitiga pada $[0,1]$, dan $d(4x)$ mempunyai empat. Jika kita menumpuk $d(x)$, $d(2x)/2$, serta $d(4x)/4$, titik-titik perubahan arah berada pada kelipatan $1/8$. Batas atas jumlah itu adalah $7/8$, meskipun puncak tiap lapis tidak semuanya dapat terjadi bersamaan. Misalnya pada $x=1/2$, lapis pertama mencapai $1/2$ tetapi dua lapis berikutnya bernilai nol.

Fungsi $d(3x)$ mempunyai segitiga sebanyak tiga kali dalam satu interval panjang 1. Untuk memperoleh tinggi yang lebih kecil, kalikan dengan $1/3$.

Definisikan gabungan tiga lapis:

```math
S(x)=d(x)+\frac13d(3x)+\frac19d(9x).
```

Untuk menggambar, tandai dahulu titik ketika setiap argumen $x,3x,9x$ menjadi bilangan bulat atau setengah bulat. Di antara titik-titik tersebut, semua suku adalah linear. Hitung $S$ pada batas, lalu hubungkan.

Karena $0\le d(x)\le1/2$, kita mendapat batas

```math
0\le S(x)\le\frac12\left(1+\frac13+\frac19\right)=\frac{13}{18}.
```

Batas atas ini belum tentu dicapai untuk sembarang pilihan lapisan. Dalam contoh ini, $x=1/2$ membuat semua argumen menjadi setengah bulat sehingga benar-benar mencapai $13/18$.

Setiap jumlah berhingga yang dibangun seperti ini mempunyai grafik per bagian linear. Pola bertingkat tidak dengan sendirinya membuktikan suatu sifat fraktal. Untuk jumlah tak berhingga, kita perlu teori barisan dan deret yang belum diajarkan.

Untuk bentuk $x\mapsto\lfloor1/x\rfloor$ dan $x\mapsto\lfloor1/\lfloor x\rfloor\rfloor$, gunakan prosedur serupa. Pada bentuk kedua, domain mengecualikan $[0,1)$; jika $\lfloor x\rfloor=n$ dengan $n>1$, keluarannya 0, jika $n=1$ keluarannya 1, dan jika $n<0$ keluarannya -1. Bentuk ini berbeda dari $1/\lfloor x\rfloor$ karena ada langkah lantai tambahan.

**Kredit:** R4, Bab 4, problems 17–18, hlm. 72. Rumus lapis tiga di sini memakai faktor tiga, berbeda dari lapisan faktor dua dalam sumber.

## 5. Lubang, lompatan, dan perubahan yang terus berulang

Kita memakai kata *diskontinuitas* untuk membicarakan kegagalan kontinuitas. Secara intuitif, grafik kontinu pada suatu wilayah tanpa gangguan dapat ditelusuri dengan gerakan mulus atau setidaknya tanpa perlu mengangkat pensil. Namun gambaran pensil tidak merupakan definisi yang berlaku untuk setiap domain.

Kita membedakan empat gejala secara informal:

- Lubang: nilai pada satu titik hilang atau tidak cocok dengan perilaku bagian grafik di sekitarnya.
- Lompatan: tinggi yang didatangi dari kiri berbeda dengan tinggi yang didatangi dari kanan.
- Osilasi: grafik berubah bergantian terus-menerus; osilasi bisa mereda atau tidak.
- Pertumbuhan tanpa batas: tinggi atau magnitudo grafik dapat melebihi setiap batas yang diberikan dekat titik tertentu.

Contoh lubang:

```math
R(x)=\frac{(x-2)(x+3)}{x-2},\qquad x\ne2.
```

Penyederhanaan memberi $R(x)=x+3$ hanya untuk $x\ne2$. Titik $(2,5)$ tidak termasuk grafik. Memasukkan $R(2)=5$ melalui aturan baru akan menutup lubang. Kita menyebutnya perluasan fungsi, bukan akibat melakukan pencoretan pada nol.

Contoh lompatan adalah $\lfloor x\rfloor$ di setiap bilangan bulat. Nilai sebelah kiri $n$ berada dekat tinggi $n-1$, sedangkan tepat di $n$ dan cukup dekat di kanannya berada pada tinggi $n$.

Contoh perilaku tak berbatas: $1/(x-2)^2$. Untuk bilangan positif $M$, pilih $0<|x-2|<1/\sqrt M$. Maka $1/(x-2)^2>M$. Ini adalah argumen aljabar eksplisit tentang tinggi, bukan sekadar pengamatan gambar.

Contoh lain lompatan ialah $\arctan(1/x)$ untuk $x\ne0$. Pada cabang sudut antara $-\pi/2$ dan $\pi/2$, tangen adalah rasio koordinat vertikal terhadap horizontal. Maka fungsi invers tangen pada argumen positif yang sangat besar memberi sudut dekat $\pi/2$; argumen negatif yang sangat besar magnitudonya memberi sudut dekat $-\pi/2$. Kedua sisi nol memberi tinggi berbeda. Ini intuisi geometris, bukan bukti limit formal.

Kita belum mengatakan bahwa fungsi yang tidak didefinisikan di suatu titik “tidak kontinu di titik itu” secara formal. Pembahasan kontinuitas pada domainnya, limit, dan definisi satu sisi akan dibahas pada bagian kalkulus. Saat ini kita mendeskripsikan perilaku grafik sekitar titik.

**Kredit:** R4, Bab 4, hlm. 60–65; R3, hlm. 15–16, analogi pensil dan keterbatasannya; R7, Bab VI §1, hlm. 273–289.

## 6. Osilasi sinus dan selubung

Dengan radian, suatu putaran penuh mempunyai besar $2\pi$. Definisi sinus dari lingkaran satuan memberi $-1\le\sin t\le1$ untuk semua sudut real $t$.

Pertimbangkan fungsi

```math
f(x)=\sin(1/x),\qquad x\ne0.
```

Semakin kecil magnitudo $x$, semakin besar magnitudo sudut $1/x$. Grafik tidak hanya semakin miring, melainkan berulang kali mencapai tinggi yang sama.

Untuk $n\ge1$, ambil masukan berikut:

```math
a_n=\frac1{2n\pi+\pi/2},\qquad
b_n=\frac1{2n\pi+3\pi/2},\qquad
c_n=\frac1{n\pi}.
```

Kita mendapatkan $f(a_n)=1$, $f(b_n)=-1$, serta $f(c_n)=0$. Semua masukan tersebut positif dan dapat dibuat sekecil yang kita kehendaki dengan memilih $n$ besar.

Artinya, untuk setiap lebar lingkungan positif di sebelah kanan nol, kita dapat menemukan keluaran 1, -1, dan 0 di dalamnya. Memilih satu nilai $f(0)$ tidak membuat seluruh perubahan ini mereda.

### Menurunkan amplitudo perubahan

Amplitudo adalah tinggi maksimum simpangan dari suatu nilai pusat dalam pola osilasi sederhana. Untuk contoh yang tingginya mengecil, lebih bermanfaat membicarakan *selubung* (envelope), yaitu batas atas dan bawah yang mengapit grafik.

```math
g(x)=x\sin(1/x),\qquad
h(x)=x^2\sin(1/x),\qquad x\ne0.
```

Karena $|\sin(1/x)|\le1$, kita dapat mengalikan dengan bilangan nonnegatif $|x|$ dan $x^2$:

```math
-|x|\le g(x)\le|x|,
\qquad
-x^2\le h(x)\le x^2.
```

Untuk $0<|x|<1$, batas kedua tidak lebih besar daripada batas pertama. Grafik $h$ terjepit lebih rapat.

Sebagai contoh, jika $|x|<0.01$, seluruh nilai $g(x)$ berada antara -0.01 dan 0.01; seluruh nilai $h(x)$ berada antara -0.0001 dan 0.0001. Tidak perlu menghitung sinus dari sudut yang sangat besar.

Kedua grafik masih memiliki tak terhingga banyak pergantian tanda. Pengurangan amplitudo tidak menghilangkan osilasi. Akan tetapi dengan memilih $g(0)=h(0)=0$, kita dapat menyambung nilai pusat tanpa lonjakan tinggi.

Argumen batas yang barusan digunakan menyiapkan intuisi teorema apit. Definisi limit yang tepat, pembuktiannya, perilaku saat $|x|$ besar, serta persoalan kemiringan dekat nol disimpan untuk kalkulus dan trigonometri. Kita tidak melakukan pembuktian turunan di sini.

**Kredit:** R4, Bab 4, hlm. 61–65, konstruksi osilasi, sinus resiprokal dan selubung.

## 7. Konvensi desimal dan fungsi dari digit

Bilangan desimal dapat mempunyai dua representasi ketika ekspansi berakhir. Contoh: $0.25000\ldots=0.24999\ldots$. Kesamaan akan mendapat pembuktian lebih rinci melalui deret; sebagai pengetahuan dasar, perhatikan bahwa potongan $0.249$, $0.2499$, $0.24999$ mendekati $0.25$ dari bawah.

R4 memilih representasi yang berakhir dengan deretan 9. Di bagian buku ini kita mengikuti konvensi itu **khusus untuk fungsi digit pada domain $(0,1]$**. Dengan demikian $1=0.999\ldots$, dan setiap $x$ ditulis $0.d_1d_2d_3\ldots$. Untuk $0$ dapat ditambahkan kasus semua digit nol; ia tidak termasuk domain saat ini.

Jangan mencampurkan konvensi ini dengan representasi desimal yang biasa berakhir dengan nol. Tanpa aturan baku, fungsi digit dapat memberikan dua nilai pada satu bilangan.

### Digit pertama dan kedua

Definisikan $D_1(x)=d_1$ dan $D_2(x)=d_2$. Pada domain kita, $D_1(x)=j$ untuk

```math
\frac j{10}<x\le\frac{j+1}{10},\quad j=0,\ldots,9.
```

Perhatikan ujung kanan tertutup, berbeda dari fungsi lantai. Sebagai contoh, $D_1(0.3)=2$ karena $0.3=0.2999\ldots$.

Untuk dua digit awal membentuk bilangan $k$ antara 0 dan 99, intervalnya adalah

```math
\frac k{100}<x\le\frac{k+1}{100}.
```

Digit kedua sama dengan sisa pembagian $k$ oleh 10. Contoh $x=0.47$ ditulis $0.46999\ldots$ sehingga $D_1(x)=4$ dan $D_2(x)=6$.

Kita bisa mendapatkan indeks awalan $k$ dari fungsi langit-langit (*ceiling*, bilangan bulat terkecil yang tidak kurang dari masukan): $k=\lceil100x\rceil-1$.

### Banyak kemunculan, kemunculan pertama, dan pemotongan

Untuk digit yang dipilih, misalnya 4, definisikan $C_4(x)$ sebagai jumlah kemunculan digit tersebut jika jumlahnya berhingga, dan 0 jika tak berhingga. Ada dua alasan keluaran 0: digit 4 tidak muncul sama sekali, atau digit 4 muncul tak berhingga kali. Fungsi $C_4$ saja tidak membedakan kedua keadaan tersebut.

Definisikan juga $I_4(x)=1$ jika digit 4 muncul tak berhingga kali dan 0 jika tidak. Contoh $x=0.\overline{41}$ memiliki $C_4(x)=0$ dan $I_4(x)=1$. Contoh $x=0.414=0.41399\ldots$ memiliki $C_4(x)=1$ dan $I_4(x)=0$.

Fungsi $N_4(x)$ menghasilkan posisi positif tempat pertama digit 4 muncul, atau 0 bila digit itu tidak pernah muncul. Misalnya $0.26348$ memiliki $N_4=4$. Karena di antara posisi yang mengandung 4 ada posisi terkecil, fungsi ini unik ketika digit 4 muncul.

Definisikan $P_4(x)$ dengan mempertahankan digit sampai digit 4 yang pertama, mengganti seluruh digit setelahnya dengan 0. Jika tidak ada digit 4, tetapkan $P_4(x)=x$. Contoh $P_4(0.26348)=0.2634$. Keluaran 0.2634 adalah sebuah bilangan real; ketika kelak dibaca lagi sebagai masukan fungsi digit, representasi kanonik harus dipakai lagi.

Untuk grafis fungsi posisi pertama, kita bisa mencirikan secara eksak setiap bagian grafik dengan awalan digit yang belum mengandung 4 dan diakhiri 4. Namun untuk jumlah semua kemunculan digit dalam ekspansi tak berhingga, pemeriksaan sejumlah digit awal saja tidak menentukan hasil. Data yang tidak terlihat bisa berisi lebih banyak kemunculan.

**Kredit:** R4, Bab 4, problem 19, hlm. 73, konvensi ekor 9 dan jenis fungsi digit. Digit 4, nilai contoh, dan domain kerja dipilih di sini; bukan reproduksi soal sumber.

## 8. Grafik indikator rasional dan fungsi Thomae

Fungsi indikator suatu himpunan $A$ bernilai 1 pada anggota $A$, dan 0 pada bukan anggota. Kata indikator berasal dari *indicate*, menunjukkan; ia menunjukkan keanggotaan, bukan mengukur jarak ke himpunan.

Untuk bilangan rasional, definisikan

```math
D(x)=
\begin{cases}
1,&x\in\mathbb Q,\\
0,&x\notin\mathbb Q.
\end{cases}
```

Syarat kasus membentuk partisi real. Setiap masukan mempunyai tepat satu nilai keluaran; seluruh grafik terkandung pada dua garis horizontal, tetapi tidak satu pun garis itu seluruhnya termasuk grafik.

### Mengapa kedua jenis bilangan muncul di antara titik yang berbeda?

Ambil sembarang dua bilangan real $a<b$. Pilih bilangan bulat positif $n$ cukup besar agar $n(b-a)>1$. Tetapkan $m=\lfloor na\rfloor+1$.

Dari definisi lantai,

```math
na<m\le na+1<nb.
```

Bagi dengan $n$ untuk memperoleh $a<m/n<b$. Maka setiap interval terbuka yang tidak kosong memuat suatu bilangan rasional.

Untuk bilangan irasional, ambil rasional $r$ dalam interval $(a-\sqrt2,b-\sqrt2)$. Bilangan $r+\sqrt2$ berada dalam $(a,b)$. Ia irasional karena, andaikan ia rasional, selisihnya dengan $r$ akan membuat $\sqrt2$ rasional, bertentangan dengan hasil Basic Math.

Sifat ini disebut *kepadatan* dalam garis real. Artinya bukan bahwa dua himpunan memiliki jumlah anggota yang sama. Kita belum memakai teori ukuran himpunan.

Jadi pada setiap interval terbuka, indikator $D$ mengambil kedua nilai 0 dan 1. Tidak ada cara menggambar dua garis utuh sebagai grafiknya secara eksak.

### Thomae: ketinggian yang bergantung pada penyebut

Definisikan fungsi Thomae pada $\mathbb R$:

```math
T(x)=
\begin{cases}
1/q,&x=p/q,\ p\in\mathbb Z,\ q\in\mathbb Z_{>0},\
\gcd(|p|,q)=1,\\
0,&x\notin\mathbb Q.
\end{cases}
```

Syarat $\gcd(|p|,q)=1$ berarti pembilang dan penyebut tidak mempunyai faktor bersama positif selain 1. Penyebut positif dan bentuk paling sederhana membuat $q$ unik; tanpa syarat tersebut, $1/2=2/4$ dapat menghasilkan dua tinggi berbeda.

Contoh: $T(3/8)=1/8$, $T(-16/12)=1/3$, $T(0)=1$ karena $0=0/1$, dan $T(\sqrt3)=0$.

Untuk membangun grafik pada $[0,1]$, pilih penyebut menurut urutan:

- $q=1$: tandai titik pada $x=0,1$, tinggi 1.
- $q=2$: $x=1/2$, tinggi $1/2$.
- $q=3$: $x=1/3,2/3$, tinggi $1/3$.
- $q=4$: $x=1/4,3/4$, tinggi $1/4$. Jangan ulangi $2/4$ dengan tinggi berbeda.
- $q=5$: $x=1/5,2/5,3/5,4/5$, tinggi $1/5$.
- Pada seluruh absis irasional, tinggi 0.

Gambar dengan batas penyebut hanyalah hasil parsial. Ia bukan grafik lengkap, dan titik yang belum digambar belum tentu memiliki tinggi nol.

### Kenapa puncak tinggi semakin jarang?

Untuk setiap ambang $h>0$, tinggi $T(x)\ge h$ pada suatu titik rasional mengharuskan $q\le1/h$. Pada interval terbatas $[A,B]$, hanya ada berhingga banyak pilihan $q$ demikian. Untuk tiap $q$, pembilang memenuhi $qA\le p\le qB$, dan pilihan bulatnya pun berhingga.

Jadi di interval terbatas hanya ada berhingga banyak titik dengan tinggi setidaknya $h$. Sementara itu, rasional dan irasional keduanya padat.

Ini memberi penjelasan yang tidak dapat diperoleh dari sekadar menaburkan titik di gambar.

Dekat suatu irasional, kita dapat menghindari semua puncak tinggi dalam interval lokal karena jumlahnya berhingga dan tidak ada tepat di irasional tersebut. Dekat suatu rasional dengan tinggi positif, ada banyak titik irasional dengan tinggi 0. Bukti kontinuitas formal Thomae, termasuk definisi limit, dikerjakan kelak; yang telah kita buktikan adalah kepadatan dan pembatasan jumlah puncak.

**Kredit:** R4, Bab 4, hlm. 65 dan problem 20 hlm. 73. Bukti kepadatan menggunakan lantai, sifat Archimedes, dan irasionalitas akar dua dari Basic Math. Grafik Thomae dibuat dengan enumerasi penyebut.

## 9. Catatan istilah dan batas pengetahuan

- **Partisi** berasal dari akar Latin *partire*, membagi menjadi bagian.
- **Osilasi** berkaitan dengan Latin *oscillare*, bergerak berayun. Perubahan tinggi yang naik-turun adalah makna yang kita gunakan.
- **Amplitudo** berkaitan dengan Latin *amplus*, besar atau luas. Di sini ukurannya ialah simpangan.
- **Kontinuitas** berkaitan dengan Latin *continuus*, yang tidak terputus. Prefiks dis- menunjukkan pembedaan atau pemisahan. Intuisi gambar belum sama dengan definisi formal.
- **Desimal** berkaitan dengan Latin *decimus*, kesepuluh; sistem nilai tempatnya memakai pangkat sepuluh.
- **Kanonik** berkaitan dengan kata *canon*, aturan atau ukuran baku. Pemilihan ekor 9 adalah konvensi representasi, bukan pernyataan bahwa representasi ekor 0 salah.
- **Thomae** adalah nama eponim fungsi. Penyebut yang paling sederhana menentukan tinggi, bukan nama historisnya.

Rujukan leksikal: [partition](https://www.etymonline.com/word/partition), [oscillate](https://www.merriam-webster.com/dictionary/oscillate), [amplitude](https://www.merriam-webster.com/dictionary/amplitude), [continuity](https://www.merriam-webster.com/dictionary/continuity), [decimal](https://www.merriam-webster.com/dictionary/decimal), [canon](https://www.etymonline.com/word/canon). Riwayat fungsi lantai dan langit-langit: [MacTutor](https://mathshistory.st-andrews.ac.uk/Miller/mathword/c/). Rujukan ini menjelaskan kosakata dan sejarah, bukan bukti matematis.

Perbedaan cara mengetahui hasil:

- Definisi menentukan apakah suatu $x$ mempunyai nilai, dan nilai itu unik.
- Perhitungan dan ketaksamaan membuktikan sifat, misalnya batas bagian pecahan atau jangkauan penyebut.
- Gambar membantu menemukan pola, tetapi tidak memastikan absennya sebuah celah yang kecil atau tak terhingga.
- Konvensi desimal menyelesaikan ambiguitas representasi; definisi fungsi baru harus menyatakan konvensi tersebut.
- Formulasi ketat limit dan kontinuitas, sifat turunan, serta analisis deret tak berhingga adalah pekerjaan lanjutan, bukan hasil yang telah diselesaikan.

## 10. Latihan bertingkat

**Tingkat A — menyusun dan membaca fungsi per bagian (1–12).**

1. Untuk aturan $f(x)=3-x$ jika $x<2$ dan $2x$ jika $x\ge2$, hitung $f(1),f(2),f(3)$.

2. Tentukan apakah aturan $f(x)=x+1$ untuk $x\le0$ dan $f(x)=1-x$ untuk $x\ge0$ menentukan fungsi.

3. Ubah aturan latihan 2 agar menjadi partisi tanpa mengubah grafik.

4. Jika kasus $x<5$ dan $x>5$ menentukan dua garis, apakah domain otomatis seluruh real?

5. Tentukan domain fungsi yang memakai $\sqrt{4-x}$ ketika $x\ge1$, dan $1/(x+2)$ ketika $x<1$.

6. Tuliskan $\max(2-x,0)$ dalam dua kasus.

7. Tuliskan $\min(3,x+1)$ dalam dua kasus.

8. Tentukan nilai $a$ agar aturan $x+5$ untuk $x<3$ bertemu dengan aturan $ax-1$ untuk $x\ge3$.

9. Untuk fungsi $x-4$ pada $x<0$ dan $x^2$ pada $x\ge0$, sebutkan titik terbuka dan tertutup di batas.

10. Cari rumus ruas garis melalui $(1,-2)$ dan $(5,6)$; kemudian nilai pada $x=2$.

11. Temukan garis yang menghubungkan tinggi $-1$ pada $x=1/8$ ke tinggi 1 pada $x=1/4$.

12. Beri satu contoh tumpang tindih yang menyebabkan aturan bukan fungsi.

**Tingkat B — lantai, akar dan pecahan.**

13. Hitung lantai $3.99,-3.99,-3,0.001,-0.001$.

14. Selesaikan $\lfloor 2x\rfloor=-3$.

15. Selesaikan $\lfloor x-0.2\rfloor=4$.

16. Hitung bagian pecahan $-5.25$ dan $7.25$.

17. Selesaikan $\operatorname{frac}(x)=1/4$ untuk semua real.

18. Apakah $\operatorname{frac}(x+y)=\operatorname{frac}(x)+\operatorname{frac}(y)$ selalu benar?

19. Tentukan tiga segmen tangga awal grafik $\lfloor\sqrt{x+2}\rfloor$.

20. Selesaikan $\sqrt{\operatorname{frac}(x)}=1/3$.

21. Hitung $\lfloor x\rfloor+\sqrt{\operatorname{frac}(x)}$ untuk $x=-2.75$.

22. Tentukan domain $1/\lfloor x+2\rfloor$.

23. Selesaikan $\lfloor 3/x\rfloor=4$.

24. Selesaikan $\lfloor 3/x\rfloor=-3$.

25. Selesaikan $\lfloor 3/x\rfloor=0$.

26. Selesaikan $\lfloor x/(x-2)\rfloor=2$.

**Tingkat C — pola jarak dan penalaran grafik.**

27. Hitung $d(-2.8),d(1.5),d(4)$.

28. Selesaikan $d(x)=1/5$ pada $[-1,2]$.

29. Sebutkan titik perubahan arah grafik $d(2x)$ pada $[0,1]$.

30. Untuk $L(x)=d(x)+d(2x)/2$, hitung nilai pada $0,1/4,1/2,3/4,1$.

31. Berikan batas atas $d(x)+d(5x)/5$. Apakah tercapai?

32. Buktikan $d(x+1)=d(x)$ tanpa melihat gambar.

33. Cari titik yang hilang pada grafik $(x^2-16)/(x-4)$.

34. Tentukan nilai tambahan di titik 4 yang mengisi lubang latihan 33.

35. Berikan jarak cukup kecil ke 3 agar $1/(x-3)^2>100$.

36. Berikan masukan positif yang membuat $\sin(2/x)=1$ dan dapat dibuat sekecil mungkin.

37. Berikan masukan positif yang membuat $\sin(2/x)=-1$.

38. Beri batas pada $|x\sin(2/x)|$ dan $|x^2\sin(2/x)|$ jika $0<|x|<1/20$.

39. Bandingkan osilasi $\sin(2/x)$ dengan $x^2\sin(2/x)$ dekat nol.

**Tingkat D — digit, kepadatan dan penyebut.**

40. Dengan ekor 9 kanonik, hitung dua digit awal $0.52$ dan $0.08$.

41. Tentukan interval pada domain $(0,1]$ dengan tiga digit awal 305.

42. Tentukan $C_4,I_4,N_4$ pada $0.\overline{14}$.

43. Tentukan $C_4,I_4,N_4,P_4$ pada $0.7246$.

44. Tentukan $C_4,I_4,N_4,P_4$ pada $0.23$.

45. Beri rasional dan irasional dalam $(2,2.1)$.

46. Hitung Thomae pada $-10/15,4/6,12/3,\sqrt5$.

47. Daftar semua absis pada $(0,1)$ dengan tinggi Thomae setidaknya $1/4$.

48. Buktikan $T(x+2)=T(x)$ bagi fungsi Thomae.

## 11. Pembahasan latihan

1. $f(1)=2$, $f(2)=4$, $f(3)=6$. Angka 2 masuk aturan kedua.

2. Ya. Hanya ada irisan $\{0\}$; kedua aturan memberi 1 di sana. Domainnya seluruh real.

3. Misalnya gunakan $x<0$ pada aturan pertama, dan $x\ge0$ pada aturan kedua. Nilai pada nol tetap 1.

4. Tidak. 5 tidak masuk kasus mana pun; jika kedua garis terdefinisi pada kasusnya, domainnya adalah $\mathbb R\setminus\{5\}$.

5. Bagian akar memerlukan $1\le x\le4$. Bagian pembagian memerlukan $x<1,x\ne-2$. Gabungannya $(-\infty,-2)\cup(-2,4]$.

6. Untuk $x\le2$, hasilnya $2-x$; untuk $x>2$, hasilnya 0. Di batas keduanya nol.

7. Untuk $x\le2$, hasilnya $x+1$; untuk $x>2$, hasilnya 3.

8. Tinggi batas pertama adalah 8. Selesaikan $3a-1=8$, sehingga $a=3$.

9. Lingkaran kosong $(0,-4)$ dan titik penuh $(0,0)$.

10. Kemiringan $(6-(-2))/(5-1)=2$. Rumusnya $L(x)=-2+2(x-1)=2x-4$. Jadi $L(2)=0$.

11. Kemiringan $2/(1/4-1/8)=16$. Rumusnya $-1+16(x-1/8)=16x-3$.

12. Misalnya $f(x)=2x$ untuk $x\le1$ dan $f(x)=3x$ untuk $x\ge1$. Pada 1 ada dua keluaran, 2 dan 3.

13. Berturut-turut $3,-4,-3,0,-1$, mengikuti interval kiri tertutup dan kanan terbuka.

14. Dari $-3\le2x<-2$, diperoleh $-3/2\le x<-1$.

15. Dari $4\le x-0.2<5$, diperoleh $4.2\le x<5.2$.

16. $-5.25-(-6)=0.75$; $7.25-7=0.25$.

17. Ambil $n=\lfloor x\rfloor$. Maka $x=n+1/4$ untuk setiap $n\in\mathbb Z$. Semua solusi tersebut sah.

18. Tidak. Untuk $x=y=0.7$, sisi kiri 0.4, sisi kanan 1.4. Jumlah pecahan dapat melampaui 1.

19. Domain $x\ge-2$. Untuk tingkat 0: $[-2,-1)$, tingkat 1: $[-1,2)$, tingkat 2: $[2,7)$.

20. Kedua sisi nonnegatif. Kuadratkan sehingga $\operatorname{frac}(x)=1/9$. Jadi $x=n+1/9$ untuk $n\in\mathbb Z$.

21. Lantai -3; bagian pecahan $1/4$; total $-3+1/2=-5/2$.

22. Penyebut nol jika $0\le x+2<1$, yaitu $[-2,-1)$. Domainnya komplemen interval ini di $\mathbb R$.

23. Karena tinggi positif, $x>0$. Dari $4\le3/x<5$, diperoleh $3/5<x\le3/4$.

24. Masukan harus negatif. Syarat $-3\le3/x<-2$ menjadi $x\le-1$ dan $x>-3/2$. Solusi $(-3/2,-1]$.

25. Masukan positif dengan $0<3/x<1$, yaitu $x>3$. Nol sendiri tidak termasuk domain.

26. Untuk $x<2$, $x/(x-2)=1+2/(x-2)<1$. Untuk $x>2$, $2\le1+2/(x-2)<3$, sehingga $3<x\le4$.

27. Jaraknya berturut-turut $0.2,0.5,0$. Di tengah 1.5 ada dua bilangan bulat terdekat.

28. Dalam setiap interval $[n,n+1]$, posisi $n+1/5$ atau $n+4/5$. Solusi $-4/5,-1/5,1/5,4/5,6/5,9/5$.

29. Argumen bulat atau setengah bulat. Titik absis $0,1/4,1/2,3/4,1$. Tinggi berturut-turut $0,1/2,0,1/2,0$.

30. Tinggi berturut-turut $0,1/2,1/2,1/2,0$. Pada tiga titik tengah, hitung kedua suku sebelum menjumlahkan.

31. Batas $(1+1/5)/2=3/5$. Pada $x=1/2$, kedua argumen setengah bulat, jadi tercapai.

32. Pergantian $m\mapsto m-1$ memetakan bilangan bulat pada bilangan bulat secara bijektif. Jadi himpunan jarak dari $x+1$ sama dengan himpunan jarak dari $x$.

33. Untuk $x\ne4$, fungsi sama dengan $x+4$. Titik $(4,8)$ hilang.

34. Tetapkan $f(4)=8$. Ini perluasan yang membuat rumus keseluruhan sama dengan $x+4$.

35. Syarat $0<|x-3|<1/10$ cukup karena $(x-3)^2<1/100$.

36. Ambil $x_n=2/(2n\pi+\pi/2)$, $n\ge1$. Sudutnya memberi sinus 1, dan penyebut tumbuh.

37. Ambil $y_n=2/(2n\pi+3\pi/2)$, $n\ge1$.

38. Yang pertama kurang dari $1/20$ dan yang kedua kurang dari $1/400$, sebab nilai mutlak sinus tidak melebihi 1.

39. Keduanya berubah berulang kali. Yang pertama mencapai 1 dan -1 dekat nol; yang kedua terjepit antara $-x^2$ dan $x^2$, sehingga tinggi mengecil.

40. $0.52=0.51999\ldots$ memberi 5,1. $0.08=0.07999\ldots$ memberi 0,7.

41. $0.305<x\le0.306$. Ujung bawah memakai awalan 304, ujung atas 305.

42. Digit 4 tak berhingga kali, sehingga $C_4=0$, $I_4=1$, $N_4=2$.

43. Ekspansi $0.7245999\ldots$: ada satu 4, posisi 3, tidak tak berhingga, potongan $0.724$. Jadi $C_4=1,I_4=0,N_4=3,P_4=0.724$.

44. Ekspansi $0.22999\ldots$ tidak memuat 4: $C_4=I_4=N_4=0$ dan $P_4=0.23$.

45. Rasional $41/20=2.05$. Irasional $2+\sqrt2/100$ berada di interval karena $1<\sqrt2<2$.

46. Sederhanakan dua pecahan pertama menjadi $-2/3,2/3$; tinggi masing-masing $1/3$. Bilangan bulat 4 memiliki tinggi 1; akar lima irasional memiliki tinggi 0.

47. Penyebut $q\le4$. Daftar tanpa duplikasi ialah $1/2,1/3,2/3,1/4,3/4$.

48. Jika $x=p/q$ paling sederhana, $x+2=(p+2q)/q$ juga paling sederhana karena $\gcd(p+2q,q)=\gcd(p,q)=1$. Jika $x$ irasional, tambah 2 tetap irasional. Kedua kasus memberi tinggi yang sama.

## 12. Evaluasi mandiri

Kerjakan tanpa membaca bagian selanjutnya; tunjukkan alasan setiap ketaksamaan dan semua syarat domain.

1. Buat fungsi dengan aturan $x^2$ untuk $x<2$ dan $ax+b$ untuk $x\ge2$, yang memenuhi $f(2)=4$ dan $f(3)=7$. Tentukan $a,b$, serta apakah ada celah di 2.

2. Tentukan domain fungsi yang memakai $1/(x-1)$ untuk $x\le2$ dan $\sqrt{x-4}$ untuk $x>2$.

3. Buktikan $\lfloor x\rfloor+\lfloor -x\rfloor=0$ untuk $x$ bulat, dan -1 untuk bukan bulat.

4. Selesaikan $\lfloor 4/x\rfloor=-4$ dan periksa kedua ujungnya.

5. Selesaikan $\lfloor\sqrt{2x-1}\rfloor=3$.

6. Untuk $L(x)=d(x)+d(3x)/3$, jelaskan mengapa grafiknya linear pada tiap interval terbuka di antara absis $k/6$, $k=0,\ldots,6$, dalam $[0,1]$. Hitung $L(1/6)$ dan $L(1/2)$.

7. Jelaskan lubang pada $x=0$ dalam $f(x)=(x^2+2x)/x$, lompatan pada $\lfloor x\rfloor$, pertumbuhan tak berbatas pada $1/x^2$, dan osilasi $\sin(3/x)$, semuanya dekat nol.

8. Tentukan seberapa kecil $|x|$ agar $|x^2\sin(3/x)|<1/2500$, dengan $x\ne0$.

9. Pada konvensi ekor 9, carilah semua $x\in(0,1]$ dengan dua digit awal 19. Hitung $N_4$ dan $C_4$ pada $0.44$.

10. Daftar seluruh titik dengan tinggi Thomae setidaknya $1/3$ pada $[-1,1]$, dan jelaskan mengapa tidak ada yang terlewat.

## 13. Pembahasan evaluasi dan audit sumber

1. $2a+b=4$ dan $3a+b=7$. Kurangkan, $a=3$, lalu $b=-2$. Aturan pertama mendekati tinggi 4; aturan kedua memiliki tinggi 4 tepat di 2, jadi tidak ada celah tinggi di batas.

2. Bagian pertama $(-\infty,1)\cup(1,2]$, bagian kedua $[4,\infty)$. Gabungannya tiga interval tersebut.

3. Jika $x=n$, kedua lantai $n,-n$. Jika $n<x<n+1$, maka $-n-1<-x<-n$, sehingga lantai $-x=-n-1$; jumlahnya -1.

4. Masukan negatif. Ketaksamaan memberi $-4/3<x\le-1$. Pada $-4/3$, hasil bagi -3 (tidak cocok); pada -1, hasil bagi -4 (cocok).

5. Akar harus nyata. Kuadratkan batas $3\le\sqrt{2x-1}<4$ sehingga $9\le2x-1<16$, yaitu $5\le x<17/2$.

6. Titik perubahan masing-masing suku berada pada $k/2$ atau $k/6$, seluruhnya termuat dalam grid itu. Maka setiap suku dan jumlahnya linear di antara batas. Pada $1/6$: $1/6+(1/2)/3=1/3$. Pada $1/2$: $1/2+(1/2)/3=2/3$.

7. Fungsi pertama sama dengan $x+2$ selain nol, sehingga titik $(0,2)$ hilang. Lantai berada pada tinggi -1 di kiri dekat nol, 0 di kanan. $1/x^2$ dapat melampaui setiap $M>0$ bila $0<|x|<1/\sqrt M$. Untuk sinus, ambil $x=3/(2n\pi+\pi/2)$ dan $3/(2n\pi+3\pi/2)$; tinggi 1 dan -1 terdapat sedekat apa pun ke nol.

8. Karena nilai mutlak sinus paling besar 1, cukup $x^2<1/2500$, yaitu $0<|x|<1/50$. Ini kondisi cukup, bukan klaim kondisi perlu.

9. Interval $(0.19,0.20]$. Pada $0.44=0.43999\ldots$, 4 muncul sekali pada posisi pertama, jadi $N_4=C_4=1$.

10. Penyebut hanya 1,2,3. Untuk 1: $-1,0,1$; untuk 2: $-1/2,1/2$; untuk 3: $-2/3,-1/3,1/3,2/3$. Tinggi sesuai penyebut. Semua pembilang yang termuat dalam interval telah diambil dan yang tidak relatif prima dibuang; penyebut lebih dari 3 memberi tinggi di bawah $1/3$. Irasional memberi nol.

### Audit cakupan dan sumber

- **PC02.08:** Bagian 1–2 mengembangkan penyusunan kasus, irisan domain, perekatan batas, penandaan titik terbuka/tertutup, fungsi tanda, penjepitan, dan konstruksi ruas dengan ujung yang semakin rapat.
- **PC02.09:** Bagian 3–4 mencakup lantai negatif, bagian pecahan, urutan operasi akar/lantai, bentuk berpembagi, jarak ke bilangan bulat, pengulangan, dan lapisan segitiga.
- **PC02.10:** Bagian 5–6 memisahkan lubang, lompatan, perilaku tak berbatas, dan osilasi; contoh sinus resiprokal serta dua selubung dilandasi pertidaksamaan.
- **PC02.11:** Bagian 7–8 mendefinisikan enam keluarga fungsi digit, indikator rasional, kepadatan kedua jenis bilangan, tinggi Thomae dan konstruksi berdasarkan penyebut.
- **Bukti sumber:** R4 hlm. 60–65 dan 71–74 (PDF Library 79–84 dan 90–93) serta R3 hlm. 15–16 (PDF Library 22–23) diperiksa ulang. R7 VI §1 hlm. 273–289 digunakan berdasarkan audit pembacaan penuh oleh tim pada fase pemetaan. Pada R4 hlm. 72, dua ekspresi lantai berpembagi dalam hasil OCR tidak terbaca dengan pasti; naskah tidak mengklaim salinan persis formula tersebut. Keluarga rasional, kebalikan, komposisi lantai dan syarat domain diuraikan dengan contoh orisinal yang eksplisit.
- Bab ini memuat 48 latihan bertingkat dan 10 evaluasi, seluruhnya dengan pembahasan terpisah. Cakupan bukan klaim telah mengajarkan formalitas kalkulus: definisi limit, kontinuitas yang ketat, dan pembuktian teorema yang membutuhkannya tetap berada pada tahap yang ditetapkan.
