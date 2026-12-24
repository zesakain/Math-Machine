# Bab 8.3 A — Dilatasi, luas, panjang, dan skala campuran

**Sumber:** R8 Bab 8 §§1–3 hlm. 210–235 sampai heading §4; R1 Bab 7 §1 hlm. 173–180, Bab 9 §1 hlm. 213–218. Grid dan pengukuran dipisahkan dari teorema limit. Bagian terakhir menutup latihan tambahan R1 §8.4 hlm.211 yang terlewat saat audit awal Bab 6.3; kemajuan locator tidak dihitung ganda.

## 1. Skala sebagai pemetaan

Gambarlah titik O, titik P selain O. Letakkan P' pada sinar OP dua kali sejauh P dari O. Ini dilatasi dengan pusat O dan faktor 2. Pada satu kertas, perbesar titik-titik titik sudut sebuah segitiga, sambungkan hasilnya. Perhatikan bahwa pusat tetap dan garis sinar dari pusat melalui setiap titik tidak berubah arah. Untuk r=1/3, titik bergerak lebih dekat ke pusat, bukan otomatis ke titik asal koordinat yang lain. 

| Istilah | Asal | Definisi/status |
|---|---|---|
| Dilatasi | Latin *dilatare*, meluaskan. | Pemetaan pusat O dan faktor r>0, P' pada sinar OP dengan OP'=r OP; O tetap. |
| Pusat | Latin *centrum* untuk istilah pusat. | Titik tetap yang dipakai sebagai referensi skala. |
| Homoteti | Yunani *homos* (sama), *tithenai* (meletakkan). | Nama lain pemetaan skala seragam dari pusat. |
| Anisotropik | Yunani *anisos*, tidak sama dan *tropos*, arah. | Skala berlainan per arah, tidak selalu mempertahankan bentuk dan sudut. |
| Pendekatan | Latin *approximare*, mendekati. | Menggunakan hasil yang dapat dihitung untuk membatasi/menaksir besaran; bukan equality eksak. |
| Limit | Latin *limes*, batas. | Nilai yang didekati oleh proses yang diperinci; definisi rigor ada di kalkulus. |
| Rektifiabel (*rectifiable*) | Latin *rectus*, lurus dan *facere*, membuat. | Kurva yang panjangnya dapat didefinisikan dan berhingga melalui pendekatan garis-garis poligonal. |
| Ellipse | Yunani *elleipsis*, kekurangan. | Pada bab ini citra lingkaran satuan oleh skala berbeda per sumbu. |
| Ellipsoid | Ellipse + Yunani *eidos*, bentuk. | Citra bola oleh skala positif berbeda di tiga sumbu. |

Pemetaan berarti setiap titik domain diberi tepat satu citra. Notasi $D_{r,O}:P\mapsto P'$. Bila pusat titik asal dalam koordinat $(0,0)$, $P'=rP=(rx,ry)$. Karena r>0, P' pada sinar OP dan rumus jarak memberi

```math
d(O,rP)=\sqrt{r^2x^2+r^2y^2}=r\,d(O,P).
```

Untuk pusat umum $O=(h,k)$, dari perpindahan P−O, 

```math
D_{r,O}(P)=O+r(P-O)=(h+r(x-h), k+r(y-k)).
```

**Contoh.** Pusat $O=(2,1)$, titik $P=(5,3)$, dan faktor $r=2$. Maka

```math
P'=O+2(P-O)=(2,1)+2(3,2)=(8,5).
```

Bukan $(10,6)$, karena kita harus mengalikan perpindahan relatif terhadap pusat, bukan koordinat asli.

Jika $r=1$, semua titik tetap. Jika $r\ne1$, hanya pusat tetap. Bila pusat berada di luar bangun, hasil dilatasi dapat bergeser sekaligus membesar. Dua dilatasi dengan faktor sama dan pusat berbeda menghasilkan bangun kongruen karena

```math
D_{r,O_2}(P)-D_{r,O_1}(P)=(1-r)(O_2-O_1),
```

yang merupakan perpindahan tetap. Jika $P=O$, definisikan citranya langsung sebagai $O$ karena sinar $OP$ tidak terdefinisi.

![Dilatasi pada pusat berbeda, dan skala bertanda](assets/dilation-centers.svg)

R1 Bab 9 §1 memperluas perkalian koordinat untuk semua c real. Untuk c=0, semua titik menjadi titik asal (atau pusat O bila rumus pusat umum); bangun kolaps dan bukan dilatasi positif/invertibel. Jika c<0, tulis c=−r dengan r>0; $cP=-(rP)$ adalah dilatasi r kemudian refleksi titik melalui titik asal, yaitu $P\mapsto-P$.

Refleksi ini rotasi 180° pada bidang, bukan refleksi terhadap sumbu x. Jika P=(−2,5), c=−3, citra (6,−15), berada pada sinar lawan dan jarak titik asal tiga kali. Dalam ruang 3D, $-P=(-x,-y,-z)$ adalah simetri pusat, bukan rotasi bidang tertentu.

Penting: jika $bP=cP$ dan $P\ne O$, salah satu komponen P bukan nol; dari $bp_i=cp_i$ bagi pada komponen itu mendapatkan b=c. Bila P=O semua hasil 0, tidak bisa menyimpulkan b=c. Ini versi pembatalan skalar pada titik. Dalam 3D, aturan perkalian tiap komponen sama; untuk $(2,-3,4)$, faktor −1/2 menghasilkan $(-1,3/2,-2)$.

## 2. Jarak, garis, sudut, luas

Dari P,Q dengan pusat sembarang, selisih citra

```math
D_{c,O}(Q)-D_{c,O}(P)=c(Q-P).
```

Kuadrat jarak $c^2[(q_x-p_x)^2+(q_y-p_y)^2]$; akar utama memberi $d(P',Q')=|c|\,d(P,Q)$. Untuk c>0 hilangkan nilai mutlak; c<0 faktor tetap positif; c=0 semua jarak nol. Lakukan di 3D, tambahkan komponen ketiga, hasil identik; untuk nD jumlah kuadrat semua n komponen. Refleksi pusat c=−1 mempertahankan jarak. 
     
Dilatasi memetakan ruas ke ruas. Untuk titik $P+t(Q-P)$ pada garis antara $P$ dan $Q$, rumus menunjukkan

```math
D_{r,O}(P+t(Q-P))=D_{r,O}(P)+tr(Q-P).
```

Jika $r\ne0$, rentang parameter menentukan tipe bangun: interval $0\le t\le1$ menentukan ruas, $t\ge0$ menentukan sinar, dan semua real menentukan garis.

Garis yang melalui pusat berimpit dengan citranya. Garis yang tidak melalui pusat sejajar dengan citranya. Jika $r>0$, arah kedua sinar sudut tidak berubah. Jika $r<0$, kedua arah dibalik bersamaan, sehingga ukuran sudut biasa tetap. Sudut lurus dan sudut refleks juga dipertahankan sesuai arah sektornya.

Untuk sudut tidak degenerat, kita dapat memeriksa hasil dengan mengambil dua titik pada sinar dan membentuk segitiga. Ketiga panjang sisi dikalikan faktor yang sama. Normalisasikan skala terlebih dahulu sebelum memakai SSS.

Jika persegi panjang bersisi $a,b$ didilatasi dengan faktor positif $r$, sisi-sisi citra tetap tegak lurus dan panjangnya menjadi $ra,rb$. Akibatnya

```math
A'=r^2ab.
```

Pada segitiga, alas $b$ dan tinggi $h$ menjadi $rb$ dan $rh$, sehingga luas menjadi $r^2bh/2$. Poligon sederhana dapat diuraikan menjadi sejumlah berhingga segitiga dengan interior tidak tumpang tindih. Dengan menjumlahkan luasnya, faktor yang sama berlaku pada poligon tersebut.

Jika faktor $c<0$, luas dikalikan $c^2=|c|^2$. Jika $c=0$, bangun menyusut menjadi satu titik dengan luas nol. Karena keliling poligon adalah jumlah panjang sisi, $P'=|c|P$.

Untuk kurva rektifiabel, panjang didefinisikan sebagai supremum (batas atas terkecil) jumlah jarak antara titik-titik berurutan pada kurva sepanjang partisi parameter. Dilatasi mengalikan setiap jumlah jarak dengan $|c|$. Untuk $|c|>0$, supremum juga dikalikan faktor itu. Ini dasar analitik pendekatan ruas dari R8 §8.3. Kita tidak menganggap semua kurva memiliki panjang berhingga. Kurva yang menjadi konstan saat $c=0$ memiliki panjang nol.

**Contoh 1.** Persegi panjang $4\times7$ diperbesar dengan faktor 2,5. Sisi barunya $10$ dan $17,5$, luas $175$, dan keliling $55$. Perhatikan luas dikali $2,5^2=6,25$, tetapi keliling dikali 2,5 saja.

**Contoh 2.** Segitiga siku-siku berkaki 6 dan 8 mempunyai hipotenusa 10 dan luas 24. Jika faktor dilatasi $3/2$, kaki-kakinya menjadi 9 dan 12, hipotenusa 15, dan luas $24(3/2)^2=54$. Sudut-sudutnya tetap.

**Contoh 3.** Dua persegi dengan keliling $p,q$ mempunyai sisi $p/4,q/4$. Rasio luasnya $p^2:q^2$. Jika sebuah persegi berluas 49 didilatasi dengan faktor 3, sisi menjadi 21, luas 441, dan keliling 84.

Ulangi eksperimen pada pusat di luar bangun. Galat pengukuran gambar tidak mengganti pembuktian aljabar di atas.

## 3. Luas daerah umum dengan grid

![Penaksiran daerah cakram dengan kotak interior dan batas](assets/area-grid.svg)

Tidak semua himpunan terbatas otomatis mempunyai luas yang dapat dihitung dengan prosedur kotak-kotak.

Untuk daerah yang **terukur Jordan**, pilih kisi persegi yang semakin halus. Misalkan $I$ adalah gabungan semua persegi yang sepenuhnya berada di dalam daerah, dan $U$ gabungan semua persegi yang menyentuh daerah. Maka

```math
\operatorname{area}(I)\le A\le\operatorname{area}(U).
```

Pada daerah terukur Jordan, selisih kedua batas dapat dibuat sekecil apa pun. Di bawah dilatasi $r>0$, setiap persegi berubah luas dengan faktor $r^2$. Kedua batas dan selisihnya berubah dengan faktor tersebut, sehingga luas citra adalah $r^2A$.

Pendekatan ini dapat digunakan pada cakram, poligon sederhana, dan daerah halus yang biasa kita temui. Daerah dengan batas yang tidak teratur mungkin memerlukan teori ukuran lebih lanjut. Jangan menyimpulkan bahwa semua himpunan terbatas dapat diukur Jordan.

Cakram unit D₁ punya luas sebut π; dengan r>0, D_r=rD₁, jadi $A(D_r)=\pi r^2$. Definisi ini memberi hubungan skala tanpa mengasumsikan dulu bahwa π adalah rasio keliling/diameter; kesetaraannya dibuktikan dengan poligon pada §8.3 B. Nilai π≈3.14159, 22/7 pendekatan bukan eksak. 
     
Untuk grid sisi c, diagonal sel δ=c√2. Jika sel menyentuh batas lingkaran radius r, setiap titik di sel berjarak paling banyak δ dari suatu titik batas, sehingga jaraknya ke pusat berada dalam $[\max(0,r-\delta),r+\delta]$ oleh ketaksamaan segitiga.

Jadi sel-sel batas termuat dalam annulus. Bila δ<r, luas band $=\pi[(r+\delta)^2-(r-\delta)^2]=4\pi r\delta$. Dari rumus luas skala cakram, batas galat grid ≤4πrδ, menuju nol bila c→0. Ini menunjukkan estimasi “sekitar 2δ kali keliling” tanpa mengasumsikan dahulu identitas keliling=2πr.

Untuk c≥r/√2, gunakan max(0,r−δ). Dalam contoh r=1,c=0.05, δ=√2/20, batas galat 4πδ≈0.889 (konservatif). Grid lebih halus memberi batas lebih kecil.
     
Eksperimen estimasi π: gambar lingkar radius 10 sel grid, hitung seluruh sel yang sepenuhnya di cakram, lalu hitung yang menyentuh/interior untuk batas atas. Jika bawah count L, atas U, maka $L/100\le\pi\le U/100$.

Tak perlu mengklaim setiap kotak dengan pusat di dalam sepenuhnya berada di dalam. Untuk peta danau skala 1 cm = 3 km, jika daerah pada kertas 5.2 cm² dari penghitungan grid, luas nyata model 46.8 km² (faktor luas 3²).

Jika sisi kertas mewakili 3 km, jangan mengalikan 3 saja. Ketidakpastian approximasi juga dikali9.
     
Penawaran tanah hipotetis: bidang 40×80 m harga 20 juta; versi disebut “setengah ukuran” 20×40 m harga 9 juta. Luas kecil seperempat (800 vs3200 m²), bukan separuh. Harga per meter persegi 11.250 vs6250 rupiah; klaim “kurang dari separuh harga” tidak cukup untuk menyimpulkan murah per unit luas. Ini soal aljabar model, bukan nasihat investasi.

## 4. Aplikasi cakram dan sektor

- Annulus pusat sama radius R>r≥0: luas $\pi(R^2-r^2)$. Washer diameter luar 18 dan dalam 10 cm memberi r luar9, dalam5, area56π cm². Diameter bukan radius.
- Lingkaran inscribed persegi luas64: sisi8, radius4, cakram area16π. Persegi inscribed lingkaran radius6: diagonal12, sisi6√2, area72.
- Sektor radius r, sudut 0≤θ≤360, luas $\frac{\theta}{360}\pi r^2$. Karena measure sudut dari rasio luas sektor terhadap cakram, rumus ini kompatibel, bukan mengasumsikan panjang arc dulu. Jika sektor luas S dan cakram A>0, $\theta=360 S/A$; jika S>0 dan θ>0 diberikan, $r=\sqrt{360S/(\pi\theta)}$. S=0, θ=0 tidak menentukan radius. S>A tidak konsisten untuk satu sektor penuh atau sebagian. 
- Sudut antara dua arah θ₁,θ₂ dengan orientasi ditentukan, θ=θ₂−θ₁ dalam [0,360] setelah normalisasi. Jika melintasi 0°, misal dari 340 ke40 CCW, gunakan θ=60, bukan |40−340|=300. Annular sector luas $\theta\pi(R^{2}-r^{2})/360$. 
- Segmen lingkaran di dalam sektor siku radius6 di luar segitiga dua radius: luas $90/360\cdot36\pi-36/2=9\pi-18$; untuk sudut 60, segitiga sama sisi luas $r^{2}\sqrt3/4$; untuk 120, tinggi r/2 dan tali busur r√3 memberi luas $r^{2}\sqrt3/4$. Sektor minus segitiga berlaku untuk sektor minor dan posisi segitiga dalam; untuk mayor luas = seluruh cakram minus segmen minor.
- Dua lingkaran sama radius r dengan tali busur perpotongan mencegat sudut pusat 90° pada kedua pusat. Lens overlap terdiri dari dua segmen masing-masing $\pi r^{2}/4-r^{2}/2$. Total $\pi r^{2}/2-r^{2}$. Untuk r=8, area32π−64. Jarak pusat $\sqrt2 r$ karena dua segitiga right ke titik ujung tali busur. Jangan menjumlah dua sektor utuh karena segitiga yang bukan overlap harus dikurangi.
- Susunan semicircle: dalam persegi panjang 12×8, satu semicircle radius4 di salah satu sisi 8 dan satu semicircle radius2 pada sisi lain yang tidak overlap; jika cutout keduanya berada di dalam persegi panjang, luas tersisa $96-\frac12\pi(16+4)=96-10\pi$. Jika cutout berpotongan, gunakan inklusi–exclusion dan luas overlap, tidak mengurangi ganda.
- Segi delapan beraturan inscribed radius r: delapan central segitiga angle45. Tinggi dari satu titik ujung ke sinar radius lainnya adalah r/√2; gunakan satu sinar sebagai alas panjang r dan tinggi r/√2, luas tiap segitiga $r^{2}/(2\sqrt2)$; total $2\sqrt2 r^{2}$. Ini bukan quarter cakram ×8.
     
Sudut measure tetap di bawah skala karena sektor dan cakram di pusat sudut sama-sama dikali r² (r>0), rasio tak berubah. Ini bukti R8 8-2; untuk r=0 rasio menjadi 0/0 dan sudut citra tidak terdefinisi.

## 5. Mixed scaling dan volume (pelengkap R1 §7.1)

Dilatasi seragam memakai faktor yang sama pada semua sumbu. Berbeda dengan itu, penskalaan anisotropik (faktor berbeda menurut arah) dapat ditulis

```math
F_{a,b}(x,y)=(ax,by),\qquad a,b>0.
```

Persegi panjang sejajar sumbu dengan lebar $w$ dan tinggi $h$ berubah menjadi persegi panjang selebar $aw$ dan setinggi $bh$. Luasnya menjadi $abwh$.

Sudut pada umumnya tidak dipertahankan. Contoh: arah $(1,1)$ dan $(-1,1)$ saling tegak lurus. Jika $a=2,b=1$, citranya $(2,1)$ dan $(-2,1)$. Kuadrat jarak kedua ujungnya adalah 16, sedangkan jumlah kuadrat normanya 10. Dengan kebalikan Pythagoras, kedua arah citra tidak tegak lurus.

Untuk daerah yang dapat didekati oleh persegi panjang sejajar sumbu, pendekatan kisi yang sama memberi faktor luas $ab$. Citra persegi panjang miring tidak harus menjadi persegi panjang, tetapi faktor luasnya tetap $ab$ jika daerah terukur Jordan.

R1 hlm. 178 menyebut *volume* untuk daerah bidang; istilah tepat di sini adalah luas dua dimensi.
     
Lingkaran satuan $(x,y)$ dengan $x^{2}+y^{2}=1$ dipetakan ke $(u,v)=(ax,by)$; secara dua arah

```math
(u/a)^2+(v/b)^2=1.
```

Bila syarat a,b>0, invers $(x,y)=(u/a,v/b)$ ada dan pernyataan jika dan hanya jika. Kurva ini ellipse dengan titik potong $(\pm a,0),(0,\pm b)$; luas interior $ab\pi$. Contoh $u^{2}/9+v^{2}/4=1$ memberi a=3,b=2, area6π. Jika persamaan $Au^{2}+Bv^{2}=1$, A,B>0, a=1/√A,b=1/√B, luas $\pi/\sqrt{AB}$. Jika $u^{2}/p+v^{2}/q=1$, p,q>0, a=√p,b=√q, luas $\pi\sqrt{pq}$. Jangan menganggap p,q langsung semi-axis.
     
Dalam ruang tiga dimensi, dilatasi dengan faktor $r>0$ mengalikan ketiga koordinat. Kubus bersisi $s$ mempunyai volume $s^3$, dan citranya bervolume $r^3s^3$. Balok bersisi $w,h,l$ berubah menjadi balok bersisi $rw,rh,rl$, sehingga volumenya $r^3whl$.

Untuk benda yang dapat didekati oleh kotak-kotak kecil, prinsip apit yang sama memberikan faktor volume $r^3$. Definisi volume dan sifat penjumlahan diperlukan dalam argumen ini. Pembuktian rumus volume bola dan kerucut akan selesai pada R8 Bab 9.

Jika volume bola satuan **diasumsikan** $4\pi/3$ sebagaimana latihan R1, bola berjari-jari $r$ mempunyai volume $4\pi r^3/3$. Permukaan bola sendiri memenuhi persamaan $x^2+y^2+z^2=r^2$, sedangkan bola padat terdiri atas semua titik yang memenuhi $x^2+y^2+z^2\le r^2$.
     
Mixed 3D $G_{a,b,c}(x,y,z)=(ax,by,cz)$, a,b,c>0. Kubus satuan citra persegi panjang box sisi a,b,c; box w,h,l citra aw,bh,cl, volume faktor abc; untuk volume $V$ yang dapat diaproksimasi oleh boxes, $V'=abcV$. Interior ellipsoid

```math
(x/a)^2+(y/b)^2+(z/c)^2\le1
```

Ini adalah citra bola satuan. Dengan volume bola satuan yang diasumsikan sebelumnya, volume elipsoid adalah

```math
V=\frac43\pi abc.
```

Contoh $x^2/4+y^2/9+z^2/16\le1$ mempunyai semisumbu 2, 3, dan 4, sehingga volume $32\pi$. Jika $5x^2+3y^2+2z^2\le1$, semisumbunya adalah $1/\sqrt5$, $1/\sqrt3$, dan $1/\sqrt2$, sehingga volume $4\pi/(3\sqrt{30})$.

Dalam $\mathbb R^n$, pendekatan melalui balok berdimensi $n$ memberikan faktor ukuran $r^n$ untuk dilatasi seragam, dan $\prod_i a_i$ untuk penskalaan campuran. Kita belum perlu menebak rumus volume bola satuan dimensi $n$. Jika volume satuan itu diketahui, jari-jari $r$ menghasilkan volume $r^n$ kali volume satuan.

Contoh di dimensi 4: penskalaan masing-masing sumbu dengan faktor 2, 3, $1/2$, dan 4 mengubah ukuran balok satuan menjadi 12. Dilatasi seragam faktor 2 mengalikannya dengan 16.

## 6. Koreksi audit R1 §8.4: latihan penutup hlm.211

Pada pembacaan terdahulu fokus eksposisi dan latihan parameter di Bab 6.3, tetapi daftar latihan sumber sebenarnya berada di halaman 211 sebelum halaman kosong 212 (PDF 227–228). Sekarang halaman 211 dibaca visual dan teks; berikut tiga keluarga yang memperinci hasil sebelumnya. 
     
Untuk $f(t)=\frac{1-t^{2}}{1+t^{2}}$, jika $0\le s<t$, $s^{2}<t^{2}$ dan

```math
f(s)-f(t)=\frac{(1-s^{2})(1+t^{2})-(1-t^{2})(1+s^{2})}{(1+s^{2})(1+t^{2})}=\frac{2(t^{2}-s^{2})}{(1+s^{2})(1+t^{2})}>0.
```

Jadi x menurun ketat saat t naik nonnegatif; pada t negatif berlaku $f(-t)=f(t)$, sehingga injektivitas parameter **pasangan (x,y)**, bukan masing-masing koordinat pada seluruh real. $g(t)=2t/(1+t^{2})$ memiliki tanda t; jika t=0, g=0. Untuk |t| besar,

```math
f(t)=-1+\frac{2}{1+t^{2}}\to -1,\quad g(t)=\frac{2/t}{1+1/t^{2}}\to0.
```

Jika t→+∞, g mendekati nol dari positif; jika t→−∞, dari negatif. T memakai angka hipotetis ±1000, x=−999999/1000001 pada keduanya, y=±2000/1000001. Titik tidak pernah persis (−1,0) untuk t berhingga; ini pengecualian dari parametrisasi, bukan kekurangan teorema.

Keluarga latihan p211 juga meminta lima triple baru yang bukan kelipatan contoh sebelumnya, dan empat evaluasi parameter rasional. Latihan di bawah memberikan beberapa triple dengan gcd kaki, hipotenusa=1 (primitif) yang berbeda dari contoh terdahulu: (9,40,41), (11,60,61), (13,84,85), (16,63,65), (33,56,65). Bukti verifikasi, FPB1, dan contoh parameter diberikan.

## 7. Latihan

Nyatakan syarat faktor, satuan, dan status hasil (eksak/approx/model).
1. Plot A=(3,-2), c=4. Cari cA dan jarak relatif titik asal.

2. Plot A=(-4,7), c=3. Cari cA dan jarak relatif titik asal.

3. Plot A=(-5,-8), c=2. Cari cA dan jarak relatif titik asal.

4. Plot A=(2,9), $c=\frac{1}{2}$. Cari cA dan jarak relatif titik asal.

5. Plot A=(4,6), $c=\frac{3}{2}$. Cari cA dan jarak relatif titik asal.

6. Plot A=(5,-3), $c=\frac{2}{3}$. Cari cA dan jarak relatif titik asal.

7. Plot A=(1,7), c=-4. Cari cA dan jarak relatif titik asal.

8. Plot A=(-3,4), c=-2. Cari cA dan jarak relatif titik asal.

9. Plot A=(-3,-5), c=-1. Cari cA dan jarak relatif titik asal.

10. Plot A=(4,-2), $c=\frac{-1}{2}$. Cari cA dan jarak relatif titik asal.

11. Plot A=(3,7), $c=\frac{-5}{3}$. Cari cA dan jarak relatif titik asal.

12. Plot A=(0,4), c=0. Cari cA dan jarak relatif titik asal.

13. Skala pusat O=(1,3), P=(4,-2), c=2. Cari P'.

14. Skala pusat O=(-2,3), P=(4,7), c=3. Cari P'.

15. Skala pusat O=(3,4), P=(-2,8), c=0. Cari P'.

16. Skala pusat O=(1,2), P=(5,7), c=-2. Cari P'.

17. Skala pusat O=(0,1), P=(0,8), c=1. Cari P'.

18. Persegi panjang 4×7 dilatasi 3. Sisi baru, luas, keliling?

19. Persegi panjang 2×5 dilatasi 2. Sisi baru, luas, keliling?

20. Persegi panjang 3×4 dilatasi $\frac{1}{2}$. Sisi baru, luas, keliling?

21. Persegi panjang 4×8 dilatasi $\frac{1}{5}$. Sisi baru, luas, keliling?

22. Persegi panjang 6×9 dilatasi $\frac{3}{2}$. Sisi baru, luas, keliling?

23. Persegi panjang 1.5×4 dilatasi 2. Sisi baru, luas, keliling?

24. Persegi panjang 5×12 dilatasi $\frac{5}{2}$. Sisi baru, luas, keliling?

25. Persegi luas 25, dilatasi r=3. Luas dan keliling baru?

26. Persegi luas 49, dilatasi r=2. Luas dan keliling baru?

27. Persegi luas 36, dilatasi r=4. Luas dan keliling baru?

28. Persegi luas 81, dilatasi r=0.5. Luas dan keliling baru?

29. Persegi luas 144, dilatasi r=1.5. Luas dan keliling baru?

30. Persegi luas 100, dilatasi r=0.2. Luas dan keliling baru?

31. Dua persegi keliling 10 dan 12. Rasio luas?

32. Dua persegi keliling 6 dan 15. Rasio luas?

33. Dua persegi keliling 12 dan 18. Rasio luas?

34. Dua persegi keliling 5 dan 20. Rasio luas?

35. Dua persegi keliling 7 dan 11. Rasio luas?

36. Segitiga siku-siku kaki 6,8, faktor 2. Kaki baru, hipotenusa, luas?

37. Segitiga siku-siku kaki 3,4, faktor 0.5. Kaki baru, hipotenusa, luas?

38. Segitiga siku-siku kaki 5,12, faktor 3. Kaki baru, hipotenusa, luas?

39. Segitiga siku-siku kaki 8,15, faktor 1.5. Kaki baru, hipotenusa, luas?

40. Segitiga siku-siku kaki 7,24, faktor 2. Kaki baru, hipotenusa, luas?

41. Annulus radius luar 8, dalam 3. Luas?

42. Annulus radius luar 10, dalam 4. Luas?

43. Annulus radius luar 12, dalam 6. Luas?

44. Annulus radius luar 7, dalam 5. Luas?

45. Annulus radius luar 15, dalam 2. Luas?

46. Annulus radius luar 6, dalam 0. Luas?

47. Sektor radius 4, sudut 45°. Luas?

48. Sektor radius 6, sudut 60°. Luas?

49. Sektor radius 3, sudut 90°. Luas?

50. Sektor radius 5, sudut 120°. Luas?

51. Sektor radius 8, sudut 150°. Luas?

52. Sektor radius 7, sudut 210°. Luas?

53. Sektor radius 9, sudut 330°. Luas?

54. Sektor radius 1, sudut 0°. Luas?

55. Sektor radius 1, sudut 360°. Luas?

56. Sektor radius 2, sudut 31°. Luas?

57. Segmen lingkaran radius 4, central sudut minor 90°. Luas sektor dikurangi segitiga?

58. Segmen lingkaran radius 5, central sudut minor 60°. Luas sektor dikurangi segitiga?

59. Segmen lingkaran radius 6, central sudut minor 120°. Luas sektor dikurangi segitiga?

60. Segmen lingkaran radius 8, central sudut minor 90°. Luas sektor dikurangi segitiga?

61. Annular sector radius 8,3, sudut 60°. Luas?

62. Annular sector radius 10,2, sudut 75°. Luas?

63. Annular sector radius 12,4, sudut 90°. Luas?

64. Annular sector radius 5,3, sudut 120°. Luas?

65. Annular sector radius 7,1, sudut 180°. Luas?

66. Cakram radius 3. Sektor luas $\frac{9}{4}\pi$. Tentukan sudut.

67. Cakram radius 4. Sektor luas $2\pi$. Tentukan sudut.

68. Cakram radius 5. Sektor luas $\frac{25}{6}\pi$. Tentukan sudut.

69. Cakram radius 2. Sektor luas $\frac{4}{3}\pi$. Tentukan sudut.

70. Ellipse semi-axis 3,2. Persamaan dan luas?

71. Ellipse semi-axis 4,5. Persamaan dan luas?

72. Ellipse semi-axis 1,7. Persamaan dan luas?

73. Ellipse semi-axis 2,3. Persamaan dan luas?

74. Ellipse semi-axis 6,5. Persamaan dan luas?

75. Ellipse persamaan $x^{2}/4+y^{2}/9=1$. Cari luas.

76. Ellipse persamaan $x^{2}/3+y^{2}/7=1$. Cari luas.

77. Ellipse persamaan $x^{2}/2+y^{2}/5=1$. Cari luas.

78. Ellipse persamaan $x^{2}/1+y^{2}/16=1$. Cari luas.

79. Ellipse persamaan $x^{2}/6+y^{2}/11=1$. Cari luas.

80. Ellipse persamaan $3x^{2}+4y^{2}=1$. Luas?

81. Ellipse persamaan $2x^{2}+5y^{2}=1$. Luas?

82. Ellipse persamaan $6x^{2}+9y^{2}=1$. Luas?

83. Ellipse persamaan $4x^{2}+25y^{2}=1$. Luas?

84. Filled ellipsoid $(x/2)^{2}+(y/3)^{2}+(z/4)^{2}\le1$. Volume dengan asumsi bola satuan?

85. Filled ellipsoid $(x/1)^{2}+(y/5)^{2}+(z/6)^{2}\le1$. Volume dengan asumsi bola satuan?

86. Filled ellipsoid $(x/3)^{2}+(y/3)^{2}+(z/2)^{2}\le1$. Volume dengan asumsi bola satuan?

87. Filled ellipsoid $(x/2)^{2}+(y/4)^{2}+(z/5)^{2}\le1$. Volume dengan asumsi bola satuan?

88. Filled ellipsoid $x^{2}/4+y^{2}/9+z^{2}/25\le1$. Volume?

89. Filled ellipsoid $x^{2}/5+y^{2}/7+z^{2}/11\le1$. Volume?

90. Filled ellipsoid $x^{2}/3+y^{2}/4+z^{2}/12\le1$. Volume?

91. Solid $2x^{2}+3y^{2}+5z^{2}\le1$. Volume?

92. Solid $5x^{2}+2y^{2}+7z^{2}\le1$. Volume?

93. Solid $1x^{2}+4y^{2}+9z^{2}\le1$. Volume?

94. Box 2×3×4 dilate 2. Volume?

95. Box 6×8×10 dilate 0.5. Volume?

96. Box 4×5×10 dilate 3. Volume?

97. Mixed skala 3D faktor (2,3,4), volume asal 5. Volume baru?

98. Mixed skala 3D faktor (1,2,5), volume asal 8. Volume baru?

99. Mixed skala 3D faktor (3,4,0.5), volume asal 12. Volume baru?

100. Verifikasi (9,40,41) adalah triple primitif baru. Cari t yang memberi titik lingkaran satuan (a/c,b/c).

101. Verifikasi (11,60,61) adalah triple primitif baru. Cari t yang memberi titik lingkaran satuan (a/c,b/c).

102. Verifikasi (13,84,85) adalah triple primitif baru. Cari t yang memberi titik lingkaran satuan (a/c,b/c).

103. Verifikasi (16,63,65) adalah triple primitif baru. Cari t yang memberi titik lingkaran satuan (a/c,b/c).

104. Verifikasi (33,56,65) adalah triple primitif baru. Cari t yang memberi titik lingkaran satuan (a/c,b/c).

105. Untuk $t=\frac{1}{4}$, cari x,y rational lingkaran.

106. Untuk $t=\frac{-2}{5}$, cari x,y rational lingkaran.

107. Untuk $t=\frac{3}{8}$, cari x,y rational lingkaran.

108. Untuk $t=\frac{-4}{7}$, cari x,y rational lingkaran.

109. Pusat O sembarang, kapan dilatasi positif memetakan setiap titik ke dirinya sendiri?

110. Dilatasi segitiga yang sama oleh faktor 3 dengan pusat di dalam dan di luar. Apakah hasil kongruen?

111. Buktikan cA=bA untuk A≠O memberi c=b.

112. Buktikan d(cA,cB)=|c|d(A,B) di 2D dan3D.

113. Buktikan refleksi titik asal preserve jarak.

114. Buktikan panjang poligon r kali dan luas segitiga r².

115. Buktikan skala panjang sembarang yang dapat diukur panjang atau luasnya curve.

116. Buktikan luas Terukur Jordan r² tanpa mengasumsikan luas sembarang.

117. Sebuah table persegi luas awal 2.25 m². Sisi baru agar luas dua kali?

118. Harga lot 60×100 vs 30×50, harga 20 ribu vs 8 ribu. Luas rasio, harga rasio?

119. Jelaskan cara memperoleh batas π dengan grid radius20 sel.

120. Grid sisi c menyentuh lingkaran r. Buktikan semua titik-titik pada sel ada dalam annulus δ=c√2.

121. Cakram r=1, grid c=0.1. Berikan batas galat luas.

122. Peta lake luas kertas 7.5 cm², skala1cm=2km. Luas model nyata?

123. Cakram inscribed persegi area100. Cakram luas?

124. Washer diameter luar14 dalam6. Luas?

125. Sektor radius4, luas 6π. Sudut?

126. Dua radius arah350 dan50 berlawanan jam, radius3. Luas sector kecil?

127. Lens dua lingkaran radius6 dengan central angle90 masing-masing. Luas overlap?

128. Persegi panjang 10×8 diisi cutout dua semicircle radius3 dan2 tanpa overlap, luas tersisa?

129. Segi delapan beraturan radius5. Luas via delapan segitiga?

130. Buktikan sudut tidak berubah dari rasio luas sektor.

131. F(a,b)(x,y)=(ax,by), apa invers? Mengapa luas ab kali?

132. Beri contoh anisotropic skala yang mengubah sudut.

133. Buktikan ellipse citra lingkaran 1 under F.

134. Jika bola satuan volume4π/3, berapa volume radius7?

135. Dalam R4, mixed factors 2,3,4,1/2 mengubah volume kubus satuan berapa?

136. Buktikan monotonic x(t) pada t≥0.

137. Apakah f(t) injektif pada semua real?

138. t→+∞ dan −∞: apa yang terjadi pada f,g?

139. Sektor area20, cakram area10, adakah sudut dalam satu full sudut?

140. Apakah volume bidang daerah tepat istilah untuk F_a,b?

## 8. Evaluasi mandiri

1. A=(2,3), c=-2: cA?

2. A=(-4,5), c=3: cA?

3. A=(1,2), c=0: cA?

4. Persegi panjang 4×6, faktor2. Luas and keliling?

5. Persegi panjang 8×10, faktor0.5. Luas and keliling?

6. Persegi panjang 6×10, faktor1.5. Luas and keliling?

7. Annulus radii 9,4. Luas?

8. Annulus radii 6,3. Luas?

9. Sector radius 5, angle60°. Luas?

10. Sector radius 4, angle120°. Luas?

11. Sector radius 3, angle40°. Luas?

12. Ellipse semi-axis 3,5. Luas?

13. Ellipse semi-axis 4,6. Luas?

14. Buktikan penskalaan jarak dari c real, termasuk c<0.

15. Buktikan luas skala for Terukur Jordan daerah.

16. Volume unit box skala uniformly r. Faktor dalam R³ dan R^n?

17. Gambar dua dilatasi positive dari centers berbeda. Apa relasi jika dan hanya jika sama faktor?

18. Beri alasan π belum didefinisikan sebagai circumf/diameter pada bab ini.

19. Peta 1 cm=4km, estimated luas 2.5cm². Real?

20. Mixed-skala ellipse $4x^{2}+9y^{2}=1$. Luas?

21. Ellipsoid $(x/2)^2+(y/3)^2+(z/5)^2\le1$. Volume bola satuan assumed?

22. Buktikan f(s)>f(t) untuk 0≤s<t.

23. Jika t→−∞, titik rational parametric menuju apa dan dari mana?

24. Buktikan faktor keliling linear dan luas persegi; mengapa radius ×2 bukan luas ×2?

25. Apa syarat yang dapat diukur panjang atau luasnya curve yang bukan semua kurva?

## 9. Pembahasan latihan

1. $(12,-8)$; faktor panjang $4$. Sinar yang sama.

2. $(-12,21)$; faktor panjang $3$. Sinar yang sama.

3. $(-10,-16)$; faktor panjang $2$. Sinar yang sama.

4. $(1,\frac{9}{2})$; faktor panjang $\frac{1}{2}$. Sinar yang sama.

5. $(6,9)$; faktor panjang $\frac{3}{2}$. Sinar yang sama.

6. $(\frac{10}{3},-2)$; faktor panjang $\frac{2}{3}$. Sinar yang sama.

7. $(-4,-28)$; faktor panjang $4$. Sinar lawan.

8. $(6,-8)$; faktor panjang $2$. Sinar lawan.

9. $(3,5)$; faktor panjang $1$. Sinar lawan.

10. $(-2,1)$; faktor panjang $\frac{1}{2}$. Sinar lawan.

11. $(-5,\frac{-35}{3})$; faktor panjang $\frac{5}{3}$. Sinar lawan.

12. $(0,0)$; faktor panjang $0$. Kolaps titik asal.

13. $(7,-7)$.

14. $(16,15)$.

15. $(3,4)$.

16. $(-7,-8)$.

17. $(0,8)$.

18. Sisi 12,21; luas 252, keliling 66.

19. Sisi 4,10; luas 40, keliling 28.

20. Sisi 1.5,2; luas 3, keliling 7.

21. Sisi 0.8,1.6; luas 1.2800000000000002, keliling 4.800000000000001.

22. Sisi 9,13.5; luas 121.5, keliling 45.

23. Sisi 3,8; luas 24, keliling 22.

24. Sisi 12.5,30; luas 375, keliling 85.

25. Luas $25(3)^2=225$; sisi 15, keliling 60.

26. Luas $49(2)^2=196$; sisi 14, keliling 56.

27. Luas $36(4)^2=576$; sisi 24, keliling 96.

28. Luas $81(0.5)^2=20.25$; sisi 4.5, keliling 18.

29. Luas $144(1.5)^2=324$; sisi 18, keliling 72.

30. Luas $100(0.2)^2=4$; sisi 2, keliling 8.

31. $\frac{25}{36}$ atau 100:144.

32. $\frac{4}{25}$ atau 36:225.

33. $\frac{4}{9}$ atau 144:324.

34. $\frac{1}{16}$ atau 25:400.

35. $\frac{49}{121}$ atau 49:121.

36. Kaki 12,16, hipotenusa 20; luas 96.

37. Kaki 1.5,2, hipotenusa 2.5; luas 1.5.

38. Kaki 15,36, hipotenusa 39; luas 270.

39. Kaki 12,22.5, hipotenusa 25.5; luas 135.

40. Kaki 14,48, hipotenusa 50; luas 336.

41. $(8^2-3^2)\pi=55\pi$.

42. $(10^2-4^2)\pi=84\pi$.

43. $(12^2-6^2)\pi=108\pi$.

44. $(7^2-5^2)\pi=24\pi$.

45. $(15^2-2^2)\pi=221\pi$.

46. $(6^2-0^2)\pi=36\pi$.

47. $\frac{45}{360}(4^2)\pi=2\pi$.

48. $\frac{60}{360}(6^2)\pi=6\pi$.

49. $\frac{90}{360}(3^2)\pi=\frac{9}{4}\pi$.

50. $\frac{120}{360}(5^2)\pi=\frac{25}{3}\pi$.

51. $\frac{150}{360}(8^2)\pi=\frac{80}{3}\pi$.

52. $\frac{210}{360}(7^2)\pi=\frac{343}{12}\pi$.

53. $\frac{330}{360}(9^2)\pi=\frac{297}{4}\pi$.

54. $\frac{0}{360}(1^2)\pi=0\pi$.

55. $\frac{360}{360}(1^2)\pi=1\pi$.

56. $\frac{31}{360}(2^2)\pi=\frac{31}{90}\pi$.

57. $4\pi-8$.

58. $\frac{25}{6}\pi-\frac{25}{4}\sqrt3$.

59. $12\pi-9\sqrt3$.

60. $16\pi-32$.

61. $\frac{55}{6}\pi$.

62. $20\pi$.

63. $32\pi$.

64. $\frac{16}{3}\pi$.

65. $24\pi$.

66. $360S/(\pi r^{2})=90^\circ$.

67. $360S/(\pi r^{2})=45^\circ$.

68. $360S/(\pi r^{2})=60^\circ$.

69. $360S/(\pi r^{2})=120^\circ$.

70. $x^{2}/9+y^{2}/4=1$, $A=6\pi$.

71. $x^{2}/16+y^{2}/25=1$, $A=20\pi$.

72. $x^{2}/1+y^{2}/49=1$, $A=7\pi$.

73. $x^{2}/4+y^{2}/9=1$, $A=6\pi$.

74. $x^{2}/36+y^{2}/25=1$, $A=30\pi$.

75. $\pi\sqrt{36}$.

76. $\pi\sqrt{21}$.

77. $\pi\sqrt{10}$.

78. $\pi\sqrt{16}$.

79. $\pi\sqrt{66}$.

80. $\pi/\sqrt{12}$.

81. $\pi/\sqrt{10}$.

82. $\pi/\sqrt{54}$.

83. $\pi/\sqrt{100}$.

84. $V=\frac43\pi(24)=32\pi$.

85. $V=\frac43\pi(30)=40\pi$.

86. $V=\frac43\pi(18)=24\pi$.

87. $V=\frac43\pi(40)=\frac{160}{3}\pi$.

88. $V=\frac43\pi\sqrt{900}$.

89. $V=\frac43\pi\sqrt{385}$.

90. $V=\frac43\pi\sqrt{144}$.

91. $\frac{4\pi}{3\sqrt{30}}$.

92. $\frac{4\pi}{3\sqrt{70}}$.

93. $\frac{4\pi}{3\sqrt{36}}$.

94. $24(2)^3=192$.

95. $480(0.5)^3=60$.

96. $200(3)^3=5400$.

97. $abcV=120$.

98. $abcV=80$.

99. $abcV=72$.

100. $81+1600=1681$; FPB=1, t=$\frac{4}{5}$.

101. $121+3600=3721$; FPB=1, t=$\frac{5}{6}$.

102. $169+7056=7225$; FPB=1, t=$\frac{6}{7}$.

103. $256+3969=4225$; FPB=1, t=$\frac{7}{9}$.

104. $1089+3136=4225$; FPB=1, t=$\frac{4}{7}$.

105. $x=\frac{15}{17},y=\frac{8}{17}$; jumlah kuadrat1.

106. $x=\frac{21}{29},y=\frac{-20}{29}$; jumlah kuadrat1.

107. $x=\frac{55}{73},y=\frac{48}{73}$; jumlah kuadrat1.

108. $x=\frac{33}{65},y=\frac{-56}{65}$; jumlah kuadrat1.

109. r=1; untuk r≠1, titik selain O berubah jaraknya ke O.

110. Ya, posisi berbeda karena selisih citra (1−3)(O₂−O₁) konstan.

111. Salah satu koordinat A tak nol, sederhanakan dari kesamaan komponen.

112. Keluarkan c² dari jumlah kuadrat selisih koordinat. Akar utama √c²=|c|; 3D tambah satu komponen.

113. c=−1, |c|=1.

114. Jarak semua sisi r kali; jumlah keliling ikut r. Alas/tinggi sama-sama r kali.

115. Setiap polygonal jumlah dikalikan r; supremum terhadap partisi sama dikalikan r.

116. Dalam/luar gabungan of boxes memberi batas yang masing-masing dikali r², selisih dapat sewenang-wenang kecil.

117. Sisi awal1.5, faktor√2, sisi1.5√2 m.

118. Luas 1500/6000=1/4; harga 8/20=2/5. Harga per luas naik relatif.

119. Hitung dalam L dan luar U; L/400≤π≤U/400. Jangan campur sel yang hanya berpotongan batas.

120. Jarak antar dua titik sel≤diagonal δ, segitiga inequality dengan titik batas memberi jarak radial r±δ.

121. δ=√2/10, luas band4πδ=2π√2/5; ini batas konservatif.

122. 30 km².

123. Sisi10, radius5, area25π.

124. π(7²−3²)=40π.

125. 360*6/16=135°.

126. Arc60, area9π/6=3π/2.

127. (π/2−1)36=18π−36.

128. 80−π(9+4)/2=80−13π/2.

129. 2√2r²=50√2.

130. Cakram dan sektor masing-masing luas dikali r², sehingga rasio sama jika r>0.

131. (u/a,v/b), a,b>0. Axis-terselaraskan persegi panjang faktor ab; dalam/luar pendekatan membawa hasil sama.

132. Tegak lurus u=(1,1),v=(−1,1); skala x2 memberi (2,1),(−2,1), bukan tegak lurus karena own kuadrat norms5+5≠jarak squared16.

133. u=ax,v=by invertible; x²+y²=1 jika dan hanya jika u²/a²+v²/b²=1.

134. 4π·343/3; teorema bola satuan diasumsikan di sini.

135. 12, hasil produk faktor. Seragam faktor3 memberi 3⁴=81.

136. f(s)−f(t)=2(t²−s²)/[(1+s²)(1+t²)] positif bila 0≤s<t.

137. Tidak, f(−t)=f(t), tetapi pasangan (f,g) injektif melalui t=y/(x+1).

138. f→−1, selalu >−1. g→0 dari tanda t; gunakan f=−1+2/(1+t²), g=(2/t)/(1+1/t²).

139. Tidak. Rasio luas S/A=2 melebihi1.

140. Tidak untuk konteks ini; luas 2D. Volume3D menuntut koordinat ketiga.

## 10. Pembahasan evaluasi

1. (-4,-6).

2. (-12,15).

3. (0,0).

4. $96$, 40.

5. $20$, 18.

6. $135$, 48.

7. $65\pi$.

8. $27\pi$.

9. $\frac{25}{6}\pi$.

10. $\frac{16}{3}\pi$.

11. $1\pi$.

12. $15\pi$.

13. $24\pi$.

14. Setiap selisih dikali c, jumlah squares dikali c², root |c|.

15. Bawah/atas boxes faktor r², selisih shrinks proportionally and can be arbitrarily small.

16. r³ dan r^n.

17. Citra berbeda translasi konstan (1−r)(O2−O1), kongruen.

18. Mulai dari luas cakram satuan, equality with circumf rasio akan dibuktikan melalui limit poligon.

19. 40 km².

20. π/6, semi-axis1/2,1/3.

21. 40π.

22. Selisih f=2(t²−s²)/[(1+s²)(1+t²)]>0.

23. (−1,0); x>−1, y<0. Tidak pernah mencapai pada t berhingga.

24. Jumlah lengths factor2, luas alas/tinggi both factor2 so 4.

25. Panjang polygonal supremum berhingga, sehingga perubahan panjang oleh skala berlaku pada panjang berhingga.

## 11. Gerbang penguasaan

Sasaran 20/25 evaluasi dan semua faktor dimensional, tanda r, serta parameter limit benar. R8 §§8.1–8.3 dan R1 §§7.1,9.1 seluruh halaman termasuk latihan terakhir dibaca; volume bola dipakai sebagai hipotesis soal dan nanti diturunkan. R1 §8.4 halaman211 selesai melalui §6 dan latihan ini; ledger mengoreksi checkpoint tanpa tambahan hitungan locator. Selanjutnya keliling lingkaran dan kesebangunan.
