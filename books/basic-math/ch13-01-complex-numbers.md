# Bab 13.1 — Bilangan kompleks, konjugat, modulus dan akar polar

**Sumber:** Serge Lang, *Basic Mathematics* (R1), Bab 15 §§1–2, hlm. 375–382. Semua kelompok latihan akhir telah diperiksa. Penjelasan dan soal disusun secara mandiri.

**Tujuan:** memahami mengapa perluasan bilangan real diperlukan, membuktikan aturan hitungnya, menghubungkan bilangan kompleks dengan gambar rotasi, dan menghitung semua akar suatu bilangan kompleks. Kita belum membuktikan teorema fundamental aljabar.

## 1. Mengapa memperluas bilangan real?

Untuk setiap bilangan real x, kuadratnya tidak negatif. Oleh karena itu persamaan

```math
x^2=-1
```

tidak memiliki solusi real. Namun kita dapat membangun sistem bilangan yang lebih luas dengan aturan hitung yang tetap konsisten.

**Istilah kompleks** berasal dari Latin *complexus*, yang berarti terjalin. Kita akan menyusun bilangan dari dua komponen real. **Imajiner** berasal dari Latin *imaginari*, membayangkan. Nama historis tersebut tidak berarti bilangan ini tanpa makna matematis.

### 1.1 Membangun bilangan kompleks dari pasangan real

Ambil dua bilangan real x dan y. Nyatakan pasangan terurutnya sebagai $(x,y)$. Himpunan semua pasangan real kita sebut $\mathbb C$. Untuk menjadikannya sistem bilangan, kita harus mendefinisikan operasinya terlebih dahulu.

Definisikan penjumlahan:

```math
(x,y)+(u,v)=(x+u,y+v).
```

Definisikan perkalian:

```math
(x,y)(u,v)=(xu-yv,xv+yu).
```

Perhatikan bahwa kedua hasil tersebut masih merupakan pasangan real. Artinya, kedua operasi tertutup pada himpunan yang sedang kita bangun.

Bilangan real a ditanamkan sebagai pasangan $(a,0)$. Secara khusus, $0=(0,0)$ dan $1=(1,0)$.

Definisikan satuan imajiner $i=(0,1)$. Dengan aturan perkalian di atas:

```math
i^2=(0,1)(0,1)=(-1,0)=-1.
```

Jadi kita memperoleh sifat yang diinginkan dari **definisi**, bukan mengasumsikannya sebagai aturan misterius.

Setiap pasangan $(x,y)$ dapat ditulis:

```math
(x,y)=(x,0)+(y,0)(0,1)=x+iy.
```

Penulisan ini unik karena dua pasangan sama tepat ketika komponen bersesuaian sama. Jika $x+iy=u+iv$, maka $x=u$ dan $y=v$.

x disebut bagian real, sedangkan y adalah koefisien imajiner. Suku $iy$ disebut bagian imajiner murni bila x=0. Koefisien y sendiri tetap bilangan real.

### 1.2 Apakah aturan hitung biasa masih berlaku?

Penjumlahan dua pasangan mewarisi sifat komutatif dan asosiatif dari penjumlahan real. Unsur nol adalah $(0,0)$, dan lawan pasangan $(x,y)$ adalah $(-x,-y)$.

Untuk perkalian, kita periksa lebih teliti. Tukarkan urutan dua pasangan:

```math
(u,v)(x,y)=(ux-vy,uy+vx).
```

Karena perkalian real komutatif, komponen ini sama dengan $(xu-yv,xv+yu)$. Jadi perkalian kompleks komutatif.

Unsur identitas perkalian adalah $(1,0)$, sebab

```math
(1,0)(x,y)=(x,y).
```

Perkalian dengan $(0,0)$ selalu menghasilkan $(0,0)$. Jika kedua komponen imajiner nol, perkalian kita bertepatan dengan perkalian real biasa.

Untuk sifat distributif, misalkan kita mengalikan satu pasangan dengan jumlah dua pasangan. Komponennya adalah:

```math
(x,y)((u,v)+(a,b))
=(x(u+a)-y(v+b),x(v+b)+y(u+a)).
```

Buka kurung menggunakan distributivitas real. Komponen pertama menjadi $xu-yv+xa-yb$, dan komponen kedua $xv+yu+xb+ya$. Itu persis jumlah $(x,y)(u,v)+(x,y)(a,b)$.

Sifat asosiatif memerlukan pengecekan tiga faktor. Ambil $z=(x,y), w=(u,v), h=(a,b)$. Untuk $(zw)h$ diperoleh:

```math
((xu-yv)a-(xv+yu)b,\ (xu-yv)b+(xv+yu)a).
```

Untuk $z(wh)$ diperoleh:

```math
(x(ua-vb)-y(ub+va),\ x(ub+va)+y(ua-vb)).
```

Buka kurung di kedua bentuk. Komponen real masing-masing adalah $xua-yva-xvb-yub$, dan komponen imajiner masing-masing $xub-yvb+xva+yua$. Keduanya sama setelah mengurutkan kembali hasil kali real.

Dengan demikian asosiativitas benar. Kita tidak menggunakan asosiativitas kompleks untuk membuktikan dirinya sendiri.

### 1.3 Menghitung dengan bentuk x+iy

Setelah aturan di atas terbukti, kita boleh menghitung seperti aljabar biasa dengan mengganti $i^2=-1$.

```math
(x+iy)(u+iv)=(xu-yv)+i(xv+yu).
```

**Contoh:** hitung $(3-2i)(-1+4i)$.

```math
\begin{aligned}
(3-2i)(-1+4i)&=-3+12i+2i-8i^2\\
&=-3+14i+8\\
&=5+14i.
\end{aligned}
```

Pangkat i berulang setiap empat langkah:

```math
i^0=1,\quad i^1=i,\quad i^2=-1,\quad i^3=-i,\quad i^4=1.
```

Karena $i(-i)=1$, invers i adalah $-i$. Pangkat negatifnya juga dapat dikurangi modulo 4. Contoh $i^{-7}=i$ sebab $-7=4(-2)+1$.

Untuk memecahkan $z^2=-1$, tulis $z=x+iy$ lalu samakan bagian real dan imajiner:

```math
x^2-y^2=-1,\qquad 2xy=0.
```

Persamaan kedua memaksa x=0 atau y=0. Jika y=0, persamaan pertama menuntut $x^2=-1$, mustahil untuk x real. Jadi x=0 dan $y^2=1$.

Ada tepat dua solusi, $i$ dan $-i$. Kita mendefinisikan i secara eksplisit sebagai $(0,1)$; penulisan akar kompleks tanpa konvensi cabang dapat ambigu.

![Bidang kompleks dan konjugasi](assets/complex-plane.svg)

## 2. Konjugat, bagian real/imajiner, modulus dan invers

### 2.1 Konjugat dan bagian bilangan

Kata **konjugat** berasal dari Latin *conjugare*, memasangkan. Konjugat bilangan kompleks mengganti tanda koefisien imajiner:

```math
z=x+iy,\qquad \bar z=x-iy.
```

Dalam gambar, tindakan ini mencerminkan titik terhadap sumbu real. Konjugasi dua kali mengembalikan z.

Jumlah z dan konjugatnya adalah $2x$, sedangkan selisihnya adalah $2iy$. Maka:

```math
\operatorname{Re}z=\frac{z+\bar z}{2},\qquad
\operatorname{Im}z=\frac{z-\bar z}{2i}.
```

Misalnya $z=3+4i$. Konjugatnya $3-4i$. Selisih kedua bilangan adalah $8i$, sehingga bagian imajinernya $8i/(2i)=4$.

Catatan sumber: pada R1 hlm. 378, cetakan yang menyatakan selisih z dan konjugatnya tanpa faktor i perlu dikoreksi. Faktor i tidak dapat dihilangkan.

Konjugat menjaga penjumlahan dan perkalian:

```math
\overline{z+w}=\bar z+\bar w,\qquad
\overline{zw}=\bar z\bar w.
```

Untuk jumlah, cukup perhatikan tanda jumlah koefisien imajiner. Untuk perkalian, tulis $z=x+iy,w=u+iv$. Konjugat hasil kali ialah $(xu-yv)-i(xv+yu)$. Mengalikan $(x-iy)(u-iv)$ memberi hasil sama.

### 2.2 Modulus dan invers

**Modulus**, dari Latin *modulus*, ukuran kecil, adalah jarak titik ke titik asal pada bidang kompleks. Menurut teorema Pythagoras:

```math
|z|=\sqrt{x^2+y^2}.
```

Karena

```math
z\bar z=(x+iy)(x-iy)=x^2+y^2=|z|^2,
```

hasil kali tersebut merupakan bilangan real nonnegatif, dan nol hanya jika z=0.

**Invers** (Latin *invertere*, membalik) perkalian adalah bilangan yang jika dikalikan dengan z memberi 1. Untuk $z\ne0$, kita dapat membagi dengan $|z|^2$:

```math
z^{-1}=\frac{\bar z}{|z|^2}.
```

Periksa $zz^{-1}=z\bar z/|z|^2=1$. Jika w dan v sama-sama invers, $w=w(zv)=(wz)v=v$. Jadi invers unik.

Tidak ada invers perkalian untuk nol, sebab hasil kali dengan nol selalu nol.

**Contoh:** hitung $1/(2-3i)$.

```math
\frac1{2-3i}=\frac{2+3i}{2^2+3^2}=\frac{2+3i}{13}.
```

Untuk membagi bilangan kompleks z dengan w nonnol, kalikan pembilang dan penyebut dengan konjugat w:

```math
\frac zw=\frac{z\bar w}{|w|^2}.
```

Contoh:

```math
\begin{aligned}
\frac{3+2i}{1-4i}
&=\frac{(3+2i)(1+4i)}{1^2+4^2}\\
&=\frac{-5+14i}{17}\\
&=-\frac5{17}+\frac{14}{17}i.
\end{aligned}
```

Cara lain, pembagian oleh i dapat langsung dikalikan dengan $i^{-1}=-i$. Misalnya $(2-i)/i=-1-2i$.

Jika $zw=0$ dan $z\ne0$, kalikan kedua ruas dengan $z^{-1}$ untuk memperoleh w=0. Maka sistem kompleks tidak memiliki pembagi nol nonnol.

Hal ini penting untuk polinomial: bukti teorema faktor dan batas jumlah akar berbeda yang telah dipelajari tidak memerlukan urutan pada real. Bukti itu juga berlaku bagi koefisien kompleks. Contoh $z^2-2z+5=(z-1)^2+4=0$ mempunyai solusi $1\pm2i$.

### 2.3 Sifat modulus dan ketaksamaan

Jarak dua titik kompleks z dan w adalah $|z-w|$. Konjugasi dan penggantian tanda mempertahankan modulus: $|\bar z|=|-z|=|z|$.

Modulus hasil kali sama dengan hasil kali modulus. Buktinya:

```math
|zw|^2=zw\overline{zw}=zw\bar z\bar w
=(z\bar z)(w\bar w)=|z|^2|w|^2.
```

Kedua ruas berasal dari kuadrat bilangan nonnegatif. Ambil akar utama:

```math
|zw|=|z||w|.
```

Untuk $w\ne0$, sifat ini memberi $|1/w|=1/|w|$, sehingga $|z/w|=|z|/|w|$. Khususnya, $|z/\bar z|=1$ jika $z\ne0$.

Ketaksamaan segitiga:

```math
|z+w|\le |z|+|w|.
```

Secara geometri, jumlah vektor membentuk lintasan dua segmen. Jarak langsung tidak lebih besar dari panjang lintasan tersebut.

Secara aljabar, tulis z dan w sebagai pasangan komponen. Buka kuadrat modulus:

```math
|z+w|^2=|z|^2+|w|^2+2(xu+yv).
```

Dari batas hasil kali titik yang sudah dibuktikan di Bab 9.2 A, $xu+yv\le|z||w|$. Karena itu $|z+w|^2\le(|z|+|w|)^2$. Kedua sisi nonnegatif; mengambil akar memberi hasil yang diinginkan.

Ketaksamaan segitiga terbalik diperoleh dengan menulis $z=(z-w)+w$, kemudian menukar peran z dan w:

```math
\bigl||z|-|w|\bigr|\le|z-w|.
```

Komponen imajiner memenuhi

```math
\operatorname{Im}z\le|\operatorname{Im}z|\le|z|.
```

Sebab $\operatorname{Im}z=y$, dan $y^2\le x^2+y^2$. Argumen sama berlaku bagi bagian real.

Jangan menggunakan tanda lebih besar atau lebih kecil untuk membandingkan dua bilangan kompleks seolah-olah keduanya terletak pada satu garis real. Urutan yang kompatibel dengan perkalian real akan membuat kuadrat unsur nonnol positif, tetapi $i^2=-1$. Yang dapat dibandingkan dengan urutan real adalah modulus dan masing-masing komponen real.

## 3. Bentuk polar dan notasi Euler sebagai definisi

### 3.1 Radius dan sudut

**Polar** berasal dari kata *polus*, poros. Bentuk polar menyatakan titik menggunakan jarak ke asal dan sudut arah. **Argumen**, dari Latin *argumentum*, adalah nama sudut tersebut.

Untuk $z=x+iy\ne0$, tetapkan $r=|z|>0$. Pasangan $(x/r,y/r)$ terletak pada lingkaran satuan. Maka ada sudut θ yang memenuhi:

```math
\cos\theta=\frac xr,\qquad \sin\theta=\frac yr.
```

Dengan demikian:

```math
z=r(\cos\theta+i\sin\theta).
```

Sudut tidak unik sebagai bilangan real: menambahkan kelipatan $2\pi$ tidak mengubah titik. Dalam bab ini kita dapat memilih argumen utama pada interval $[0,2\pi)$.

Untuk z=0, radius nol, dan semua sudut akan memberi titik yang sama. Argumen nol tidak terdefinisi secara unik. Pembagian dengan r pada derivasi juga tidak sah untuk r=0.

**Contoh:** $z=-2+2\sqrt3i$. Hitung radius:

```math
r=\sqrt{(-2)^2+(2\sqrt3)^2}=4.
```

Maka $\cos\theta=-1/2$ dan $\sin\theta=\sqrt3/2$. Titik berada di kuadran II, sehingga $\theta=2\pi/3$.

Untuk $z=-3-3i$, radius $3\sqrt2$ dan sudut $5\pi/4$. Untuk $z=-5$, radius 5 dan sudut $\pi$. Untuk $z=-2i$, radius 2 dan sudut $3\pi/2$.

Konjugasi mengganti θ dengan −θ tanpa mengubah r. Mengganti tanda z menambahkan π pada sudut. Perubahan ukuran mendatar dan tegak yang berbeda tidak sama dengan perkalian kompleks oleh satu skalar polar.

### 3.2 Notasi eksponensial

R1 memperkenalkan simbol berikut sebagai definisi dalam konteks ini:

```math
e^{i\theta}:=\cos\theta+i\sin\theta.
```

Ini belum merupakan pembuktian rumus eksponensial kompleks analitik melalui deret Taylor. Kita menggunakan definisi trigonometri yang konsisten dengan sifat perkalian.

Dengan rumus penjumlahan sudut Bab 11.1 B:

```math
\begin{aligned}
e^{i\theta}e^{i\phi}
&=(\cos\theta+i\sin\theta)(\cos\phi+i\sin\phi)\\
&=\cos(\theta+\phi)+i\sin(\theta+\phi)\\
&=e^{i(\theta+\phi)}.
\end{aligned}
```

Inilah alasan notasi pangkat nyaman digunakan. Secara khusus $e^{i0}=1$, $e^{i\pi}=-1$, dan $e^{2\pi i}=1$. Identitas Euler $e^{i\pi}+1=0$ mengikuti langsung.

Konjugat bilangan pada lingkaran satuan adalah inversnya:

```math
\overline{e^{i\theta}}=e^{-i\theta}=(e^{i\theta})^{-1}.
```

Dengan z dan w dalam bentuk polar, perkalian mengalikan radius dan menjumlahkan sudut:

```math
(re^{i\theta})(se^{i\phi})=rs e^{i(\theta+\phi)}.
```

Jika $s>0$, pembagian membagi radius dan mengurangkan sudut:

```math
\frac{re^{i\theta}}{se^{i\phi}}=\frac rs e^{i(\theta-\phi)}.
```

Contoh $(2e^{i\pi/3})(3e^{i\pi/6})=6e^{i\pi/2}=6i$.

Secara geometri, mengalikan dengan bilangan tetap $se^{i\phi}$ (s positif) memperbesar atau memperkecil jarak dari asal dengan faktor s, lalu merotasi titik sebesar φ. Jika bilangan tetap nol, semua titik runtuh ke asal.

Khususnya, mengalikan dengan i mengubah $(x,y)$ menjadi $(-y,x)$, yaitu rotasi 90° berlawanan arah jarum jam.

Untuk pangkat bulat positif n, perkalian berulang memberi rumus De Moivre:

```math
(re^{i\theta})^n=r^n e^{in\theta}.
```

Bila z nonnol, rumus juga berlaku untuk n=0 dan pangkat bulat negatif melalui invers. Jangan memakai pangkat nol atau invers nol tanpa menyatakan konvensi/domainnya.

Dari definisi eksponensial dan konjugatnya, jumlah dan selisih menghasilkan:

```math
\cos\theta=\frac{e^{i\theta}+e^{-i\theta}}2,\qquad
\sin\theta=\frac{e^{i\theta}-e^{-i\theta}}{2i}.
```

Perhatikan lagi faktor i pada penyebut sinus.

![Perkalian polar sebagai rotasi dan perubahan ukuran](assets/complex-polar-product.svg)

## 4. Tepat n akar pangkat n yang berbeda

Kita akan membuktikan pernyataan tersebut untuk bilangan kompleks nonnol, dengan n bilangan bulat positif.

Tulis $z=re^{i\theta}$, $r>0$. Carilah $w=\rho e^{i\phi}$ sehingga $w^n=z$.

Dari rumus De Moivre, ada dua kondisi:

1. Modulus harus sama, sehingga $\rho^n=r$.
2. Titik pada lingkaran satuan harus sama, sehingga $n\phi=\theta+2k\pi$, dengan k bilangan bulat.

Kondisi pertama memberi satu radius positif, $\rho=r^{1/n}$. Kondisi kedua memberi semua sudut yang mungkin. Maka

```math
\boxed{w_k=r^{1/n}e^{i(\theta+2k\pi)/n}},\qquad k=0,1,\ldots,n-1.
```

**Keberadaan:** substitusi setiap $w_k$ memberi $w_k^n=re^{i\theta}e^{2k\pi i}=z$.

**Perbedaan:** jika $k\ne l$ berada pada rentang 0 sampai n−1, beda sudutnya $2\pi(k-l)/n$ bukan kelipatan $2\pi$. Jadi kedua titik berbeda.

**Kelengkapan:** setiap bilangan bulat k memiliki sisa unik pada pembagian oleh n. Menambah k dengan kelipatan n hanya menambahkan putaran penuh pada sudut w, sehingga tidak memperoleh akar baru.

Jika z=0, kondisi $w^n=0$ memaksa $|w|^n=0$, jadi w=0. Nol hanya mempunyai satu akar yang berbeda, walaupun memiliki multiplisitas n sebagai akar polinomial $w^n$.

### 4.1 Contoh akar kuadrat dan akar berorde lebih tinggi

Carilah akar kuadrat $z=-12+16i$. Modulus z adalah 20. Sudutnya berada di kuadran II dengan $\cos\theta=-3/5$ dan $\sin\theta=4/5$.

Radius akar adalah $\sqrt{20}$. Sudut akar pertama θ/2 berada di kuadran I. Gunakan identitas setengah sudut:

```math
\cos\frac\theta2=\frac1{\sqrt5},\qquad
\sin\frac\theta2=\frac2{\sqrt5}.
```

Maka akar pertama $2+4i$, akar kedua lawannya $-2-4i$. Periksa $(2+4i)^2=-12+16i$.

Untuk $z=4e^{i\pi/2}$, radius kedua akar adalah 2. Sudutnya $\pi/4$ dan $5\pi/4$, sehingga bentuk kartesiusnya $\sqrt2+\sqrt2i$ dan lawannya.

Akar pangkat tiga dari $8e^{i\pi/3}$ memiliki radius 2 dan sudut $\pi/9,7\pi/9,13\pi/9$. Akar pangkat empat dari −16 memiliki radius 2 dan sudut $\pi/4,3\pi/4,5\pi/4,7\pi/4$.

### 4.2 Akar kesatuan

Akar kesatuan (*root of unity*) adalah solusi $w^n=1$. Dengan r=1 dan θ=0, rumus umum menjadi:

```math
w_k=e^{2\pi ik/n},\qquad k=0,1,\ldots,n-1.
```

Semua terletak pada lingkaran satuan, dengan selisih sudut berurutan $2\pi/n$. Jika $n\ge3$, titik-titiknya membentuk poligon beraturan.

Untuk n=1 hanya 1. Untuk n=2 akar-akar adalah 1 dan −1. Untuk n=3:

```math
1,\quad -\frac12+\frac{\sqrt3}{2}i,\quad -\frac12-\frac{\sqrt3}{2}i.
```

Untuk n=4: $1,i,-1,-i$. Untuk n=5: sudut 0, $2\pi/5,4\pi/5,6\pi/5,8\pi/5$.

Perkalian dua akar kesatuan menggabungkan indeks sudut modulo n, sehingga hasilnya tetap akar kesatuan. Invers suatu akar kesatuan juga sama dengan konjugatnya.

![Akar kesatuan untuk n=2,3,4,5](assets/roots-unity.svg)

## 5. Latihan bertingkat

Mulai dengan operasi dasar (1–62), lanjutkan ke bentuk polar dan akar (63–114), lalu latihan pembuktian (115–141). Tuliskan langkah hitung sebelum melihat pembahasan.

1. Diketahui $z=-7-2i$ dan $w=-3+3i$. Hitung $z+w$, $z-w$ dan $zw$.

2. Diketahui $z=-6-i$ dan $w=-2+2i$. Hitung $z+w$, $z-w$ dan $zw$.

3. Diketahui $z=-5$ dan $w=-1+i$. Hitung $z+w$, $z-w$ dan $zw$.

4. Diketahui $z=-4+i$ dan $w=0$. Hitung $z+w$, $z-w$ dan $zw$.

5. Diketahui $z=-3+2i$ dan $w=1-i$. Hitung $z+w$, $z-w$ dan $zw$.

6. Diketahui $z=-2-2i$ dan $w=2-2i$. Hitung $z+w$, $z-w$ dan $zw$.

7. Diketahui $z=-1-i$ dan $w=3+3i$. Hitung $z+w$, $z-w$ dan $zw$.

8. Diketahui $z=0$ dan $w=-3+2i$. Hitung $z+w$, $z-w$ dan $zw$.

9. Diketahui $z=1+i$ dan $w=-2+i$. Hitung $z+w$, $z-w$ dan $zw$.

10. Diketahui $z=2+2i$ dan $w=-1$. Hitung $z+w$, $z-w$ dan $zw$.

11. Diketahui $z=3-2i$ dan $w=-i$. Hitung $z+w$, $z-w$ dan $zw$.

12. Diketahui $z=4-i$ dan $w=1-2i$. Hitung $z+w$, $z-w$ dan $zw$.

13. Diketahui $z=5$ dan $w=2+3i$. Hitung $z+w$, $z-w$ dan $zw$.

14. Diketahui $z=6+i$ dan $w=3+2i$. Hitung $z+w$, $z-w$ dan $zw$.

15. Diketahui $z=7+2i$ dan $w=-3+i$. Hitung $z+w$, $z-w$ dan $zw$.

16. Diketahui $z=8-2i$ dan $w=-2$. Hitung $z+w$, $z-w$ dan $zw$.

17. Diketahui $z=-6-2i$ dan $w=1-3i$. Hitung $z/w$ dan invers w.

18. Diketahui $z=-5-i$ dan $w=2-2i$. Hitung $z/w$ dan invers w.

19. Diketahui $z=-4$ dan $w=3-i$. Hitung $z/w$ dan invers w.

20. Diketahui $z=-3+i$ dan $w=4$. Hitung $z/w$ dan invers w.

21. Diketahui $z=-2+2i$ dan $w=1+i$. Hitung $z/w$ dan invers w.

22. Diketahui $z=-1-2i$ dan $w=2+2i$. Hitung $z/w$ dan invers w.

23. Diketahui $z=-i$ dan $w=3+3i$. Hitung $z/w$ dan invers w.

24. Diketahui $z=1$ dan $w=4-3i$. Hitung $z/w$ dan invers w.

25. Diketahui $z=2+i$ dan $w=1-2i$. Hitung $z/w$ dan invers w.

26. Diketahui $z=3+2i$ dan $w=2-i$. Hitung $z/w$ dan invers w.

27. Diketahui $z=4-2i$ dan $w=3$. Hitung $z/w$ dan invers w.

28. Diketahui $z=5-i$ dan $w=4+i$. Hitung $z/w$ dan invers w.

29. Diketahui $z=6$ dan $w=1+2i$. Hitung $z/w$ dan invers w.

30. Diketahui $z=7+i$ dan $w=2+3i$. Hitung $z/w$ dan invers w.

31. Diketahui $z=8+2i$ dan $w=3-3i$. Hitung $z/w$ dan invers w.

32. Diketahui $z=9-2i$ dan $w=4-2i$. Hitung $z/w$ dan invers w.

33. Diketahui $z=10-i$ dan $w=1-i$. Hitung $z/w$ dan invers w.

34. Diketahui $z=11$ dan $w=2$. Hitung $z/w$ dan invers w.

35. Diketahui $z=-6-3i$. Cari konjugat, bagian real, bagian imajiner, modulus, dan $z\bar z$.

36. Diketahui $z=-5-2i$. Cari konjugat, bagian real, bagian imajiner, modulus, dan $z\bar z$.

37. Diketahui $z=-4-i$. Cari konjugat, bagian real, bagian imajiner, modulus, dan $z\bar z$.

38. Diketahui $z=-3$. Cari konjugat, bagian real, bagian imajiner, modulus, dan $z\bar z$.

39. Diketahui $z=-2+i$. Cari konjugat, bagian real, bagian imajiner, modulus, dan $z\bar z$.

40. Diketahui $z=-1+2i$. Cari konjugat, bagian real, bagian imajiner, modulus, dan $z\bar z$.

41. Diketahui $z=3i$. Cari konjugat, bagian real, bagian imajiner, modulus, dan $z\bar z$.

42. Diketahui $z=1-3i$. Cari konjugat, bagian real, bagian imajiner, modulus, dan $z\bar z$.

43. Diketahui $z=2-2i$. Cari konjugat, bagian real, bagian imajiner, modulus, dan $z\bar z$.

44. Diketahui $z=3-i$. Cari konjugat, bagian real, bagian imajiner, modulus, dan $z\bar z$.

45. Diketahui $z=4$. Cari konjugat, bagian real, bagian imajiner, modulus, dan $z\bar z$.

46. Diketahui $z=5+i$. Cari konjugat, bagian real, bagian imajiner, modulus, dan $z\bar z$.

47. Sederhanakan $i^{-101}$.

48. Sederhanakan $i^{-12}$.

49. Sederhanakan $i^{-7}$.

50. Sederhanakan $i^{-4}$.

51. Sederhanakan $i^{-1}$.

52. Sederhanakan $i^{0}$.

53. Sederhanakan $i^{1}$.

54. Sederhanakan $i^{2}$.

55. Sederhanakan $i^{3}$.

56. Sederhanakan $i^{4}$.

57. Sederhanakan $i^{5}$.

58. Sederhanakan $i^{17}$.

59. Sederhanakan $i^{28}$.

60. Sederhanakan $i^{63}$.

61. Sederhanakan $i^{80}$.

62. Sederhanakan $i^{103}$.

63. Temukan kedua akar kuadrat dari $7+24i$.

64. Temukan kedua akar kuadrat dari $5+12i$.

65. Temukan kedua akar kuadrat dari $3+4i$.

66. Temukan kedua akar kuadrat dari $1$.

67. Temukan kedua akar kuadrat dari $-1$.

68. Temukan kedua akar kuadrat dari $-3+4i$.

69. Temukan kedua akar kuadrat dari $-5-12i$.

70. Temukan kedua akar kuadrat dari $5-12i$.

71. Temukan kedua akar kuadrat dari $15-8i$.

72. Temukan kedua akar kuadrat dari $25$.

73. Ubah $2+2i$ ke bentuk polar.

74. Ubah $-3+3i$ ke bentuk polar.

75. Ubah $-4-4i$ ke bentuk polar.

76. Ubah $5-5i$ ke bentuk polar.

77. Ubah $3+3\sqrt3i$ ke bentuk polar.

78. Ubah $-2+2\sqrt3i$ ke bentuk polar.

79. Ubah $-1-\sqrt3i$ ke bentuk polar.

80. Ubah $4-4\sqrt3i$ ke bentuk polar.

81. Ubah $7$ ke bentuk polar.

82. Ubah $-8$ ke bentuk polar.

83. Ubah $6i$ ke bentuk polar.

84. Ubah $-9i$ ke bentuk polar.

85. Ubah $2e^{i\pi/6}$ ke bentuk kartesius dan gambarkan posisinya.

86. Ubah $4e^{i\pi/3}$ ke bentuk kartesius dan gambarkan posisinya.

87. Ubah $3e^{i\pi/4}$ ke bentuk kartesius dan gambarkan posisinya.

88. Ubah $e^{3\pi i}$ ke bentuk kartesius dan gambarkan posisinya.

89. Ubah $5e^{-i\pi/2}$ ke bentuk kartesius dan gambarkan posisinya.

90. Ubah $2e^{-i\pi/3}$ ke bentuk kartesius dan gambarkan posisinya.

91. Ubah $e^{-5\pi i/4}$ ke bentuk kartesius dan gambarkan posisinya.

92. Ubah $3e^{2\pi i/3}$ ke bentuk kartesius dan gambarkan posisinya.

93. Ubah $e^{-i\pi}$ ke bentuk kartesius dan gambarkan posisinya.

94. Ubah $2e^{-i\pi/6}$ ke bentuk kartesius dan gambarkan posisinya.

95. Cari semua akar pangkat 2 dari $4e^{i(-3\pi/6)}$.

96. Cari semua akar pangkat 3 dari $27e^{i(-2\pi/6)}$.

97. Cari semua akar pangkat 4 dari $256e^{i(-1\pi/6)}$.

98. Cari semua akar pangkat 5 dari $32e^{i(0\pi/6)}$.

99. Cari semua akar pangkat 2 dari $9e^{i(1\pi/6)}$.

100. Cari semua akar pangkat 3 dari $64e^{i(2\pi/6)}$.

101. Cari semua akar pangkat 4 dari $16e^{i(3\pi/6)}$.

102. Cari semua akar pangkat 5 dari $243e^{i(-3\pi/6)}$.

103. Cari semua akar pangkat 2 dari $16e^{i(-2\pi/6)}$.

104. Cari semua akar pangkat 3 dari $8e^{i(-1\pi/6)}$.

105. Cari semua akar pangkat 4 dari $81e^{i(0\pi/6)}$.

106. Cari semua akar pangkat 5 dari $1024e^{i(1\pi/6)}$.

107. Gambarkan semua akar kesatuan berorde 2, lalu tulis bentuk polarnya.

108. Gambarkan semua akar kesatuan berorde 3, lalu tulis bentuk polarnya.

109. Gambarkan semua akar kesatuan berorde 4, lalu tulis bentuk polarnya.

110. Gambarkan semua akar kesatuan berorde 5, lalu tulis bentuk polarnya.

111. Gambarkan semua akar kesatuan berorde 6, lalu tulis bentuk polarnya.

112. Gambarkan semua akar kesatuan berorde 7, lalu tulis bentuk polarnya.

113. Gambarkan semua akar kesatuan berorde 8, lalu tulis bentuk polarnya.

114. Gambarkan semua akar kesatuan berorde 9, lalu tulis bentuk polarnya.

115. Uraikan $(2+\pi i)(\pi-3i)$.

116. Uraikan $(2\sqrt2i)(\pi-4i)$.

117. Uraikan $(i+2)(i-3)(i+4)$.

118. Hitung $(1-2i)\pi i$.

119. Hitung $(2+i)/i$.

120. Buktikan komutativitas penjumlahan dan perkalian dalam model pasangan.

121. Buktikan asosiativitas perkalian.

122. Buktikan hanya $i$ dan $-i$ yang kuadratnya −1.

123. Buktikan identitas konjugat jumlah, hasil kali dan konjugasi ganda.

124. Apakah $z-\bar z=2\operatorname{Im}z$ benar?

125. Buktikan invers z nonnol ada dan unik.

126. Buktikan tidak ada pembagi nol nonnol.

127. Buktikan $|zw|=|z||w|$.

128. Buktikan ketaksamaan segitiga.

129. Buktikan $\operatorname{Im}z\le|\operatorname{Im}z|\le|z|$.

130. Hitung $|z/\bar z|$ untuk z nonnol.

131. Mengapa argumen nol tidak unik?

132. Buktikan sudut hasil kali polar dijumlahkan.

133. Turunkan rumus kosinus dan sinus dari $e^{i\theta}$ dan $e^{-i\theta}$.

134. Buktikan tepat n akar berbeda dari z nonnol.

135. Ada berapa akar berbeda dari $w^n=0$ untuk n positif?

136. Mengapa batas jumlah akar polinomial berbeda berlaku juga di kompleks?

137. Selesaikan $z^2-6z+13=0$.

138. Diketahui $z=2e^{i\pi/4},w=3e^{i\pi/6}$. Hitung hasil kali dan hasil bagi.

139. Apa makna geometri perkalian dengan i?

140. Mengapa definisi $e^{i\theta}$ di sini belum membuktikan deret eksponensial?

141. Bagaimana akar kesatuan berperilaku terhadap perkalian dan invers?

## 6. Pembahasan latihan

1. Jumlah $-10+i$; selisih $-4-5i$; hasil kali $27-15i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

2. Jumlah $-8+i$; selisih $-4-3i$; hasil kali $14-10i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

3. Jumlah $-6+i$; selisih $-4-i$; hasil kali $5-5i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

4. Jumlah $-4+i$; selisih $-4+i$; hasil kali $0$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

5. Jumlah $-2+i$; selisih $-4+3i$; hasil kali $-1+5i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

6. Jumlah $-4i$; selisih $-4$; hasil kali $-8$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

7. Jumlah $2+2i$; selisih $-4-4i$; hasil kali $-6i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

8. Jumlah $-3+2i$; selisih $3-2i$; hasil kali $0$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

9. Jumlah $-1+2i$; selisih $3$; hasil kali $-3-i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

10. Jumlah $1+2i$; selisih $3+2i$; hasil kali $-2-2i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

11. Jumlah $3-3i$; selisih $3-i$; hasil kali $-2-3i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

12. Jumlah $5-3i$; selisih $3+i$; hasil kali $2-9i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

13. Jumlah $7+3i$; selisih $3-3i$; hasil kali $10+15i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

14. Jumlah $9+3i$; selisih $3-i$; hasil kali $16+15i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

15. Jumlah $4+3i$; selisih $10+i$; hasil kali $-23+i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

16. Jumlah $6-2i$; selisih $10-2i$; hasil kali $-16+4i$. Jumlahkan komponen, lalu gunakan aturan perkalian dengan $i^2=-1$.

17. Penyebut modulus kuadrat adalah $|w|^2=10$. Kalikan dengan konjugat w: $z/w=-2i$; $w^{-1}=\frac{1}{10}+\frac{3}{10}i$.

18. Penyebut modulus kuadrat adalah $|w|^2=8$. Kalikan dengan konjugat w: $z/w=-1-\frac{3}{2}i$; $w^{-1}=\frac{1}{4}+\frac{1}{4}i$.

19. Penyebut modulus kuadrat adalah $|w|^2=10$. Kalikan dengan konjugat w: $z/w=-\frac{6}{5}-\frac{2}{5}i$; $w^{-1}=\frac{3}{10}+\frac{1}{10}i$.

20. Penyebut modulus kuadrat adalah $|w|^2=16$. Kalikan dengan konjugat w: $z/w=-\frac{3}{4}+\frac{1}{4}i$; $w^{-1}=\frac{1}{4}$.

21. Penyebut modulus kuadrat adalah $|w|^2=2$. Kalikan dengan konjugat w: $z/w=2i$; $w^{-1}=\frac{1}{2}-\frac{1}{2}i$.

22. Penyebut modulus kuadrat adalah $|w|^2=8$. Kalikan dengan konjugat w: $z/w=-\frac{3}{4}-\frac{1}{4}i$; $w^{-1}=\frac{1}{4}-\frac{1}{4}i$.

23. Penyebut modulus kuadrat adalah $|w|^2=18$. Kalikan dengan konjugat w: $z/w=-\frac{1}{6}-\frac{1}{6}i$; $w^{-1}=\frac{1}{6}-\frac{1}{6}i$.

24. Penyebut modulus kuadrat adalah $|w|^2=25$. Kalikan dengan konjugat w: $z/w=\frac{4}{25}+\frac{3}{25}i$; $w^{-1}=\frac{4}{25}+\frac{3}{25}i$.

25. Penyebut modulus kuadrat adalah $|w|^2=5$. Kalikan dengan konjugat w: $z/w=i$; $w^{-1}=\frac{1}{5}+\frac{2}{5}i$.

26. Penyebut modulus kuadrat adalah $|w|^2=5$. Kalikan dengan konjugat w: $z/w=\frac{4}{5}+\frac{7}{5}i$; $w^{-1}=\frac{2}{5}+\frac{1}{5}i$.

27. Penyebut modulus kuadrat adalah $|w|^2=9$. Kalikan dengan konjugat w: $z/w=\frac{4}{3}-\frac{2}{3}i$; $w^{-1}=\frac{1}{3}$.

28. Penyebut modulus kuadrat adalah $|w|^2=17$. Kalikan dengan konjugat w: $z/w=\frac{19}{17}-\frac{9}{17}i$; $w^{-1}=\frac{4}{17}-\frac{1}{17}i$.

29. Penyebut modulus kuadrat adalah $|w|^2=5$. Kalikan dengan konjugat w: $z/w=\frac{6}{5}-\frac{12}{5}i$; $w^{-1}=\frac{1}{5}-\frac{2}{5}i$.

30. Penyebut modulus kuadrat adalah $|w|^2=13$. Kalikan dengan konjugat w: $z/w=\frac{17}{13}-\frac{19}{13}i$; $w^{-1}=\frac{2}{13}-\frac{3}{13}i$.

31. Penyebut modulus kuadrat adalah $|w|^2=18$. Kalikan dengan konjugat w: $z/w=1+\frac{5}{3}i$; $w^{-1}=\frac{1}{6}+\frac{1}{6}i$.

32. Penyebut modulus kuadrat adalah $|w|^2=20$. Kalikan dengan konjugat w: $z/w=2+\frac{1}{2}i$; $w^{-1}=\frac{1}{5}+\frac{1}{10}i$.

33. Penyebut modulus kuadrat adalah $|w|^2=2$. Kalikan dengan konjugat w: $z/w=\frac{11}{2}+\frac{9}{2}i$; $w^{-1}=\frac{1}{2}+\frac{1}{2}i$.

34. Penyebut modulus kuadrat adalah $|w|^2=4$. Kalikan dengan konjugat w: $z/w=\frac{11}{2}$; $w^{-1}=\frac{1}{2}$.

35. Konjugat $-6+3i$; bagian real -6, bagian imajiner -3; modulus $\sqrt{45}$; $z\bar z=45$.

36. Konjugat $-5+2i$; bagian real -5, bagian imajiner -2; modulus $\sqrt{29}$; $z\bar z=29$.

37. Konjugat $-4+i$; bagian real -4, bagian imajiner -1; modulus $\sqrt{17}$; $z\bar z=17$.

38. Konjugat $-3$; bagian real -3, bagian imajiner 0; modulus $\sqrt{9}$; $z\bar z=9$.

39. Konjugat $-2-i$; bagian real -2, bagian imajiner 1; modulus $\sqrt{5}$; $z\bar z=5$.

40. Konjugat $-1-2i$; bagian real -1, bagian imajiner 2; modulus $\sqrt{5}$; $z\bar z=5$.

41. Konjugat $-3i$; bagian real 0, bagian imajiner 3; modulus $\sqrt{9}$; $z\bar z=9$.

42. Konjugat $1+3i$; bagian real 1, bagian imajiner -3; modulus $\sqrt{10}$; $z\bar z=10$.

43. Konjugat $2+2i$; bagian real 2, bagian imajiner -2; modulus $\sqrt{8}$; $z\bar z=8$.

44. Konjugat $3+i$; bagian real 3, bagian imajiner -1; modulus $\sqrt{10}$; $z\bar z=10$.

45. Konjugat $4$; bagian real 4, bagian imajiner 0; modulus $\sqrt{16}$; $z\bar z=16$.

46. Konjugat $5-i$; bagian real 5, bagian imajiner 1; modulus $\sqrt{26}$; $z\bar z=26$.

47. Sisa -101 modulo 4 adalah 3; jadi $-i$.

48. Sisa -12 modulo 4 adalah 0; jadi $1$.

49. Sisa -7 modulo 4 adalah 1; jadi $i$.

50. Sisa -4 modulo 4 adalah 0; jadi $1$.

51. Sisa -1 modulo 4 adalah 3; jadi $-i$.

52. Sisa 0 modulo 4 adalah 0; jadi $1$.

53. Sisa 1 modulo 4 adalah 1; jadi $i$.

54. Sisa 2 modulo 4 adalah 2; jadi $-1$.

55. Sisa 3 modulo 4 adalah 3; jadi $-i$.

56. Sisa 4 modulo 4 adalah 0; jadi $1$.

57. Sisa 5 modulo 4 adalah 1; jadi $i$.

58. Sisa 17 modulo 4 adalah 1; jadi $i$.

59. Sisa 28 modulo 4 adalah 0; jadi $1$.

60. Sisa 63 modulo 4 adalah 3; jadi $-i$.

61. Sisa 80 modulo 4 adalah 0; jadi $1$.

62. Sisa 103 modulo 4 adalah 3; jadi $-i$.

63. Modulus 25. Akar $\pm(4+3i)$; kuadrat salah satu akar kembali menjadi $7+24i$.

64. Modulus 13. Akar $\pm(3+2i)$; kuadrat salah satu akar kembali menjadi $5+12i$.

65. Modulus 5. Akar $\pm(2+i)$; kuadrat salah satu akar kembali menjadi $3+4i$.

66. Modulus 1. Akar $\pm(1)$; kuadrat salah satu akar kembali menjadi $1$.

67. Modulus 1. Akar $\pm(i)$; kuadrat salah satu akar kembali menjadi $-1$.

68. Modulus 5. Akar $\pm(1+2i)$; kuadrat salah satu akar kembali menjadi $-3+4i$.

69. Modulus 13. Akar $\pm(2-3i)$; kuadrat salah satu akar kembali menjadi $-5-12i$.

70. Modulus 13. Akar $\pm(3-2i)$; kuadrat salah satu akar kembali menjadi $5-12i$.

71. Modulus 17. Akar $\pm(4-i)$; kuadrat salah satu akar kembali menjadi $15-8i$.

72. Modulus 25. Akar $\pm(5)$; kuadrat salah satu akar kembali menjadi $25$.

73. Modulus $2\sqrt2$ dan sudut utama $\pi/4$. Jadi $z=2\sqrt2e^{i(\pi/4)}$.

74. Modulus $3\sqrt2$ dan sudut utama $3\pi/4$. Jadi $z=3\sqrt2e^{i(3\pi/4)}$.

75. Modulus $4\sqrt2$ dan sudut utama $5\pi/4$. Jadi $z=4\sqrt2e^{i(5\pi/4)}$.

76. Modulus $5\sqrt2$ dan sudut utama $7\pi/4$. Jadi $z=5\sqrt2e^{i(7\pi/4)}$.

77. Modulus $6$ dan sudut utama $\pi/3$. Jadi $z=6e^{i(\pi/3)}$.

78. Modulus $4$ dan sudut utama $2\pi/3$. Jadi $z=4e^{i(2\pi/3)}$.

79. Modulus $2$ dan sudut utama $4\pi/3$. Jadi $z=2e^{i(4\pi/3)}$.

80. Modulus $8$ dan sudut utama $5\pi/3$. Jadi $z=8e^{i(5\pi/3)}$.

81. Modulus $7$ dan sudut utama $0$. Jadi $z=7e^{i(0)}$.

82. Modulus $8$ dan sudut utama $\pi$. Jadi $z=8e^{i(\pi)}$.

83. Modulus $6$ dan sudut utama $\pi/2$. Jadi $z=6e^{i(\pi/2)}$.

84. Modulus $9$ dan sudut utama $3\pi/2$. Jadi $z=9e^{i(3\pi/2)}$.

85. Gunakan kosinus dan sinus sudut: $\sqrt3+i$. Bagian real adalah koordinat mendatar, koefisien imajiner koordinat tegak.

86. Gunakan kosinus dan sinus sudut: $2+2\sqrt3i$. Bagian real adalah koordinat mendatar, koefisien imajiner koordinat tegak.

87. Gunakan kosinus dan sinus sudut: $\frac{3\sqrt2}2+\frac{3\sqrt2}2i$. Bagian real adalah koordinat mendatar, koefisien imajiner koordinat tegak.

88. Gunakan kosinus dan sinus sudut: $-1$. Bagian real adalah koordinat mendatar, koefisien imajiner koordinat tegak.

89. Gunakan kosinus dan sinus sudut: $-5i$. Bagian real adalah koordinat mendatar, koefisien imajiner koordinat tegak.

90. Gunakan kosinus dan sinus sudut: $1-\sqrt3i$. Bagian real adalah koordinat mendatar, koefisien imajiner koordinat tegak.

91. Gunakan kosinus dan sinus sudut: $-\frac{\sqrt2}2+\frac{\sqrt2}2i$. Bagian real adalah koordinat mendatar, koefisien imajiner koordinat tegak.

92. Gunakan kosinus dan sinus sudut: $-\frac32+\frac{3\sqrt3}2i$. Bagian real adalah koordinat mendatar, koefisien imajiner koordinat tegak.

93. Gunakan kosinus dan sinus sudut: $-1$. Bagian real adalah koordinat mendatar, koefisien imajiner koordinat tegak.

94. Gunakan kosinus dan sinus sudut: $\sqrt3-i$. Bagian real adalah koordinat mendatar, koefisien imajiner koordinat tegak.

95. Radius 2; seluruh akar $w_k=2e^{i((-3\pi/6+2k\pi)/2)}$, dengan $k=0,\ldots,1$. Sudut-sudutnya berbeda modulo $2\pi$.

96. Radius 3; seluruh akar $w_k=3e^{i((-2\pi/6+2k\pi)/3)}$, dengan $k=0,\ldots,2$. Sudut-sudutnya berbeda modulo $2\pi$.

97. Radius 4; seluruh akar $w_k=4e^{i((-1\pi/6+2k\pi)/4)}$, dengan $k=0,\ldots,3$. Sudut-sudutnya berbeda modulo $2\pi$.

98. Radius 2; seluruh akar $w_k=2e^{i((0\pi/6+2k\pi)/5)}$, dengan $k=0,\ldots,4$. Sudut-sudutnya berbeda modulo $2\pi$.

99. Radius 3; seluruh akar $w_k=3e^{i((1\pi/6+2k\pi)/2)}$, dengan $k=0,\ldots,1$. Sudut-sudutnya berbeda modulo $2\pi$.

100. Radius 4; seluruh akar $w_k=4e^{i((2\pi/6+2k\pi)/3)}$, dengan $k=0,\ldots,2$. Sudut-sudutnya berbeda modulo $2\pi$.

101. Radius 2; seluruh akar $w_k=2e^{i((3\pi/6+2k\pi)/4)}$, dengan $k=0,\ldots,3$. Sudut-sudutnya berbeda modulo $2\pi$.

102. Radius 3; seluruh akar $w_k=3e^{i((-3\pi/6+2k\pi)/5)}$, dengan $k=0,\ldots,4$. Sudut-sudutnya berbeda modulo $2\pi$.

103. Radius 4; seluruh akar $w_k=4e^{i((-2\pi/6+2k\pi)/2)}$, dengan $k=0,\ldots,1$. Sudut-sudutnya berbeda modulo $2\pi$.

104. Radius 2; seluruh akar $w_k=2e^{i((-1\pi/6+2k\pi)/3)}$, dengan $k=0,\ldots,2$. Sudut-sudutnya berbeda modulo $2\pi$.

105. Radius 3; seluruh akar $w_k=3e^{i((0\pi/6+2k\pi)/4)}$, dengan $k=0,\ldots,3$. Sudut-sudutnya berbeda modulo $2\pi$.

106. Radius 4; seluruh akar $w_k=4e^{i((1\pi/6+2k\pi)/5)}$, dengan $k=0,\ldots,4$. Sudut-sudutnya berbeda modulo $2\pi$.

107. Akar $e^{2\pi ik/2}$ untuk $k=0,\ldots,1$; jarak sudut berurutan $2\pi/2$ dan modulus masing-masing 1.

108. Akar $e^{2\pi ik/3}$ untuk $k=0,\ldots,2$; jarak sudut berurutan $2\pi/3$ dan modulus masing-masing 1.

109. Akar $e^{2\pi ik/4}$ untuk $k=0,\ldots,3$; jarak sudut berurutan $2\pi/4$ dan modulus masing-masing 1.

110. Akar $e^{2\pi ik/5}$ untuk $k=0,\ldots,4$; jarak sudut berurutan $2\pi/5$ dan modulus masing-masing 1.

111. Akar $e^{2\pi ik/6}$ untuk $k=0,\ldots,5$; jarak sudut berurutan $2\pi/6$ dan modulus masing-masing 1.

112. Akar $e^{2\pi ik/7}$ untuk $k=0,\ldots,6$; jarak sudut berurutan $2\pi/7$ dan modulus masing-masing 1.

113. Akar $e^{2\pi ik/8}$ untuk $k=0,\ldots,7$; jarak sudut berurutan $2\pi/8$ dan modulus masing-masing 1.

114. Akar $e^{2\pi ik/9}$ untuk $k=0,\ldots,8$; jarak sudut berurutan $2\pi/9$ dan modulus masing-masing 1.

115. Bagian real $2\pi+3\pi=5\pi$; bagian imajiner $\pi^2-6$. Hasil $5\pi+(\pi^2-6)i$.

116. Gunakan $i^2=-1$: hasil $8\sqrt2+2\pi\sqrt2i$.

117. Dua faktor pertama memberi $-7-i$. Kalikan dengan $4+i$ untuk mendapat $-27-11i$.

118. Hasil $2\pi+\pi i$ setelah mengganti $i^2=-1$.

119. Kalikan dengan $i^{-1}=-i$, hasil $1-2i$.

120. Tukar dua pasangan dalam kedua definisi; komponen hasil sama oleh komutativitas operasi real.

121. Tuliskan $(zw)h$ dan $z(wh)$ dengan model pasangan; buka kurung seperti pada §1.2 dan cocokkan komponen.

122. Dari $x^2-y^2=-1$ dan $2xy=0$, y=0 mustahil, jadi x=0 dan $y=\pm1$.

123. Gunakan komponen real dan imajiner. Konjugasi membalik tanda koefisien imajiner; ekspansi hasil kali memberi identitas.

124. Tidak. Rumus benar $z-\bar z=2i\operatorname{Im}z$.

125. Bentuk $\bar z/|z|^2$ menghasilkan 1 bila dikali z. Jika $wz=vz=1$, maka $w=w(zv)=v$.

126. Jika $zw=0$ dan $z\ne0$, kalikan dengan invers z untuk menghasilkan w=0.

127. Kuadratkan kedua sisi, gunakan $z\bar z=|z|^2$ dan konjugat hasil kali, lalu ambil akar nonnegatif.

128. Buka kuadrat $|z+w|^2$, gunakan batas hasil kali titik, lalu ambil akar.

129. Koefisien y real memenuhi $y\le|y|$ dan $y^2\le x^2+y^2$.

130. 1, sebab z dan konjugatnya memiliki modulus sama.

131. Radius nol membuat setiap sudut menghasilkan titik asal; pembagian dengan radius tidak sah.

132. Buka hasil kali faktor lingkaran satuan dengan rumus sinus dan kosinus penjumlahan sudut.

133. Jumlah kedua definisi dibagi 2 memberi kosinus; selisih dibagi 2i memberi sinus.

134. Radius unik $r^{1/n}$; sudut $\phi=(\theta+2k\pi)/n$. Sisa k modulo n menghasilkan n titik berbeda dan mencakup semuanya.

135. Satu, w=0, sebab $|w|^n=0$.

136. Bukti teorema faktor hanya memakai aturan aljabar dan ketiadaan pembagi nol, keduanya berlaku.

137. Lengkapi kuadrat $(z-3)^2=-4$, jadi $z=3\pm2i$.

138. Kalikan/bagi radius dan jumlahkan/kurangkan sudut: $6e^{5\pi i/12}$ dan $(2/3)e^{i\pi/12}$.

139. Rotasi +90° terhadap asal, dengan jarak tetap.

140. Kita mendefinisikannya melalui trigonometri; hubungan terhadap deret Taylor adalah teorema kalkulus lanjut.

141. Tambah indeks sudut modulo n untuk hasil kali; ganti k menjadi −k untuk invers. Keduanya tetap akar kesatuan.

## 7. Evaluasi mandiri

Kerjakan tanpa melihat solusi. Target 20 dari 25; jika keliru pada domain, invers nol, atau jumlah akar, ulangi bagian konsep terkait meskipun nilai total sudah tinggi.

1. Hitung $(3+2i)+(-5+4i)$ dan hasil kali kedua bilangan.

2. Hitung $(2-i)(2+i)$.

3. Cari invers $3+4i$.

4. Hitung $(3+i)/(2-i)$.

5. Hitung $i^{37}$ dan $i^{-9}$.

6. Untuk $z=-4+7i$, tentukan bagian real, imajiner, konjugat dan modulus.

7. Tuliskan rumus yang benar bagi $z-\bar z$.

8. Buktikan $z\bar z=|z|^2$.

9. Buktikan sifat perkalian modulus.

10. Hitung $|z/\bar z|$ jika z nonnol.

11. Nyatakan ketaksamaan segitiga kompleks.

12. Selesaikan $z^2=-1$.

13. Ubah $-3-3i$ ke polar.

14. Ubah $-2\sqrt3+2i$ ke polar.

15. Ubah $4e^{-i\pi/3}$ ke bentuk kartesius.

16. Ubah $e^{i\pi}$ ke bentuk kartesius.

17. Hitung $3e^{i\pi/6}\cdot2e^{i\pi/3}$.

18. Bagi $8e^{i\pi/2}$ dengan $2e^{i\pi/4}$.

19. Buktikan $e^{i\theta}e^{i\phi}=e^{i(\theta+\phi)}$.

20. Carilah akar kuadrat 8i.

21. Carilah akar pangkat tiga −8.

22. Carilah semua akar kesatuan pangkat empat.

23. Mengapa n akar dari z nonnol berbeda?

24. Ada berapa akar berbeda dari $z^5=0$?

25. Nyatakan sinus θ menggunakan $e^{i\theta}$ dan $e^{-i\theta}$.

## 8. Pembahasan evaluasi dan audit

1. Jumlah $-2+6i$; hasil kali $-23+2i$.

2. Konjugat: $4+1=5$.

3. Konjugat dibagi kuadrat modulus: $(3-4i)/25$.

4. Kalikan pembilang dan penyebut dengan $2+i$; hasil $(5+5i)/5=1+i$.

5. Masing-masing i dan −i; sisa modulo 4 ialah 1 dan 3.

6. −4, 7, $-4-7i$, $\sqrt{65}$.

7. $2i\operatorname{Im}z$.

8. Buka perkalian $(x+iy)(x-iy)=x^2+y^2$.

9. Gunakan kuadrat modulus dan konjugasi hasil kali, kemudian ambil akar nonnegatif.

10. 1, modulus z dan konjugat sama.

11. $|z+w|\le|z|+|w|$, dari batas hasil kali titik atau ketaksamaan segitiga geometri.

12. $\pm i$.

13. $3\sqrt2e^{5\pi i/4}$.

14. $4e^{5\pi i/6}$.

15. $2-2\sqrt3i$.

16. −1, dari kosinus dan sinus π.

17. $6e^{i\pi/2}=6i$.

18. $4e^{i\pi/4}$.

19. Gunakan definisi trigonometri dan rumus penjumlahan sudut.

20. Radius $2\sqrt2$; sudut $\pi/4$ dan $5\pi/4$. Hasil $\pm(2+2i)$.

21. $2e^{i(\pi+2k\pi)/3}$ untuk k=0,1,2.

22. $1,i,-1,-i$.

23. Beda sudut untuk indeks berbeda dalam rentang 0 sampai n−1 bukan kelipatan $2\pi$.

24. Satu, z=0.

25. $(e^{i\theta}-e^{-i\theta})/(2i)$.

**Audit:** R1 Bab 15 §§1–2 hlm. 375–382 telah dibaca seluruhnya, termasuk kelompok latihan. Materi mencakup model pasangan, aturan operasi, konjugat, koreksi faktor i, invers dan pembagi nol, modulus serta ketaksamaan, bentuk kartesius dan polar, definisi Euler dan rumus sudut, akar kuadrat dan akar pangkat n, akar kesatuan, serta bentuk eksponensial kosinus/sinus. Semua soal dan pembahasan disusun orisinal.
