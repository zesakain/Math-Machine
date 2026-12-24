# Bab 11.2 — Geometri analitik: garis, parabola, elips dan hiperbola

**Sumber:** R1 Bab 12 §§1–5 hlm.281–310 hingga Part Four. Bab ini mempertemukan teknik koordinat, persamaan kuadrat, transformasi dan trig dengan kurva sederhana. Semua source exercises 31 kelompok garis, 25 parabola/circle, 13 ellipse, 27 hyperbola dan delapan rotation groups dikembangkan menjadi variasi orisinal. Fokus sumber adalah grafik persamaan, bukan teori conic lengkap; kita tambahkan lokus fokus/directrix secara eksplisit untuk mempersiapkan Precalculus.

## 1. Grafik adalah himpunan solusi, bukan goresan

| Istilah | Etimologi | Arti |
|---|---|---|
| Geometri analitik | Yunani *geōmetria* (pengukuran bumi), *analysis* (mengurai). | Mempelajari himpunan titik melalui persamaan dan koordinat. |
| Grafik | Yunani *graphein*, menggambar/menulis. | Himpunan titik yang memenuhi suatu aturan atau persamaan. |
| Lokus | Latin *locus*, tempat. | Himpunan semua titik yang memenuhi kondisi tertentu. |
| Konik (*conic*) | Yunani *kōnos*, kerucut. | Kurva standar yang dapat muncul sebagai irisan bidang dengan kerucut. Di sini mula-mula didefinisikan via persamaan. |
| Parabola | Yunani *parabolē*, perbandingan/aplikasi. | Kurva kuadrat axis-aligned atau rotasinya; juga lokus ekuadistan fokus–directrix. |
| Elips | Yunani *elleipsis*, kekurangan. | Mixed dilation circle, ekuivalen jumlah jarak dua fokus tetap untuk parameter tertentu. |
| Hiperbola | Yunani *hyperbolē*, melampaui. | Kurva dua branch dari xy=c≠0 dalam bentuk rectangular, atau bentuk kanonik selisih kuadrat. |
| Fokus | Latin *focus*, perapian/titik pusat. | Titik khusus dari karakterisasi jarak/optika. |
| Directrix | Latin *dirigere*, mengarahkan. | Garis referensi dalam definisi lokus parabola. |
| Sumbu mayor/minor | Latin *major* (lebih besar), *minor* (lebih kecil). | Dua diameter tegak lurus elips sepanjang axes utama; semi-axis panjang setengah diameternya. |
| Asimtot | Yunani *asymptōtos*, tidak berimpit. | Garis yang selisih jaraknya menuju nol pada bagian ekstrem kurva tertentu. |

Untuk expression F(x,y) dan konstanta c, grafik adalah $\{(x,y):F(x,y)=c\}$ di domain yang sah. Jika F berpenyebut x−2, domain mengeluarkan x=2; mengalikan equation dengan x−2 tidak memberi izin menambahkan titik terlarang. 
Grafik equation bisa bukan grafik fungsi y=f(x): vertical line x=2, circle x²+y²=r², parabola sideways x=y² punya beberapa y bagi x tertentu. Itu bukan kegagalan grafik, hanya berbeda kategori. Untuk memverifikasi bentuk perlu dua arah: semua titik dari parameter memenuhi persamaan, dan setiap solusi dapat direpresentasikan pada bentuk yang diberikan. Plot sampel hanya pemeriksaan/ilustrasi, bukan bukti penuh.

## 2. Garis: sintesis aljabar dan koordinat

y=ax adalah {(x,ax)=x(1,a):x∈R}. Arah (1,a) nonzero, x semua real, maka garis melalui origin. Jika a>0, ketika bergerak ke kanan y bertambah (garis naik); jika a<0, y turun; a=0 horizontal. Untuk y=ax+b, ubah coordinate y'=y−b. Maka y'=ax; dalam coordinate asli image dari garis y=ax oleh T_(0,b), sehingga parallel (coincide jika b=0). Di y=−x, legs proyeksi horizontal/vertical sama panjang |x|, bukan kedua leg signed identik. 

Slope $m=(y_2-y_1)/(x_2-x_1)$ bila x2≠x1. Derivasi dari yi=mxi+b, kurangi. Jika order dibalik numerator dan denominator sama-sama berubah tanda, quotient tetap. Ini signed ratio, bukan sekadar panjang legs. Slope terkait tangent direction atan: vektor arah (1,m), jadi tanθ=m. Bentuk point-slope

```math
y-y_1=m(x-x_1)
```

berlaku untuk semua x, termasuk x=x1. Bentuk quotient $(y-y_1)/(x-x_1)=m$ tidak mencakup anchor x=x1 kecuali dikembalikan ke cross-multiply form; jangan menghapus anchor dari line yang valid. Jika dua distinct points memiliki x sama, line vertical x=x1; slope tidak terdefinisi. Jika keduanya identik, tak cukup data line unik.

Contoh garis melalui (−2,5) dan (4,−1): m=−6/6=−1. Substitusi anchor y−5=−(x+2) ⇒y=−x+3. Uji (4,−1). Jika x=0, intercept y=3; jika y=0, x=3. Untuk line y=mx+b dan m=0, intercept x tidak ada jika b≠0, seluruh line coincide x-axis bila b=0. Axis y always intercept (0,b). Vertical x=c, intercept x=(c,0), y-intercept none if c≠0, seluruh line if c=0.

Irrational coordinates bukan alasan mengubah ke decimal: line melalui (√2,3) dan (π,−1) memiliki m=−4/(π−√2), intercept b=3+4√2/(π−√2). Syarat π−√2 nonzero karena π>3>√2. Bentuk y−3=m(x−√2) just as exact, lebih ringkas. Contoh x1=−√3,x2=√3 dan y1=1,y2=7 ⇒m=6/(2√3)=√3. 
Parametrik P+tD, D=(a,b)≠0 memberi slope b/a jika a≠0, tidak bergantung P. Bila a=0, vertical. Ini koheren dengan Bab 9.2 B normal equation: untuk Ax+By=C dengan B≠0, y=(C−Ax)/B, m=−A/B; B=0,A≠0 vertical x=C/A; A=B=0 menghasilkan seluruh plane atau empty, bukan line. 

Parallel equality m1=m2; jika intercept berbeda, tiada solusi karena mx+b=mx+d memaksa b=d; jika sama, garis coincide. Jika slopes berbeda, persamaan (m1−m2)x=b2−b1 memberi tepat satu x dan y. Untuk general equations matriks dua ruas, gunakan eliminasi/2×2 determinant dari Bab 9.2 B; vertical cases direct substitution. 
Contoh y=3x−2 dan y=−x+6: x=2,y=4. Contoh 2x−3y=1 dan x+y=4: dari x=4−y, 8−2y−3y=1 ⇒y=7/5,x=13/5. Uji kedua original equations. Jika 2x+4y=6 dan x+2y=3, sama line; jika second x+2y=4, parallel berbeda. 
   
Line–circle: untuk circle pusat (h,k),r>0 dan line y=mx+b, substitusi

```math
(x-h)^2+(mx+b-k)^2=r^2.
```

Expanded:

```math
(1+m^2)x^2+[-2h+2m(b-k)]x+h^2+(b-k)^2-r^2=0.
```

Leading coefficient >0. Jika discriminant Δ<0 tidak ada real points; Δ=0 satu (tangen); Δ>0 dua x distinct each yields y. Vertical line x=c substitusi (y−k)²=r²−(c−h)². 
Contoh circle x²+y²=9, y=x+1 ⇒2x²+2x−8=0 ⇒x=(-1±√17)/2,y=(1±√17)/2 dengan tanda terkait. Circle radius2, line y=2 horizontal gives x=0 tangent. Line y=3 gives x²=−5, none. Untuk center (1,−2),r=3 dan line y=−2x+1, set X=x−1, Y=y+2; Y=−2X+1, X²+(−2X+1)²=9 ⇒5X²−4X−8=0, Δ176, X=(2±2√11)/5, x=1+X, y=−2x+1. Ini juga dapat diperoleh dari parametric intersection (9.2 B). 
   
![Slope dan perpotongan circle](assets/analytic-lines-circle.svg)

## 3. Parabola: kuadrat, translasinya dan orientasi

Grafik y=x², x real, y≥0, minimum (0,0), symmetric through y-axis karena (−x)²=x². **Bukan** y>0 untuk semua x; y=0 pada x=0 (R1 p292 perlu dibatasi). Untuk x≥0, square naik; untuk x≤0, turun menuju0 (jika x meningkat dari -4 ke -1, x² turun). Tabel −3,−2,−1,0,1,2,3 memberi 9,4,1,0,1,4,9.
    
Shift origin to (h,k), X=x−h,Y=y−k. Bentuk canonical Y=aX² dengan a≠0 berarti

```math
y=k+a(x-h)^2.
```

Vertex (h,k), axis x=h; a>0 opens upward, range y≥k; a<0 opens downward, range y≤k. Semakin besar |a|, untuk fixed horizontal offset, |y−k| lebih besar (lebih curam/sempit relatif axes). a=0 adalah horizontal line y=k, bukan parabola. Menukar x,y menghasilkan sideways form x=h+a(y−k)², membuka kanan/kiri tergantung a, axis y=k. Tidak selalu fungsi y(x); untuk (x−h)/a≥0 ada ± roots. 
    
Contoh y=−3(x+2)²+5, vertex (−2,5), symmetric vertical axis x=−2, opens down, points x=−3,−1 yield y=2. Input x=−2 minimum? bukan, maximum 5. Contoh x=1+2(y+3)², vertex (1,−3), opens right, axis y=−3, points y=−4/−2 give x=3. 
   
Melengkapi kuadrat: y=Ax²+Bx+C, A≠0. Faktor A:

```math
y=A\left(x+\frac{B}{2A}\right)^2+C-\frac{B^2}{4A}.
```

h=−B/(2A),k=C−B²/(4A). Misal 3y−2x²+8x−5=0 ⇒3y=2(x−2)²−8+5=2(x−2)²−3 ⇒y+1=(2/3)(x−2)². Vertex(2,−1). Untuk x−2y²+6y−4=0 ⇒x=2(y−3/2)²−9/2+4=2(y−3/2)²−1/2, vertex (−1/2,3/2), horizontal. 
   
Circle completing square recap from 6.3: x²+y²+Dx+Ey+F=0 ⇒(x+D/2)²+(y+E/2)²=(D²+E²)/4−F. RHS>0 circle,=0 singleton,<0 empty. Exercises R1 §12.2 mix circle and parabola; identify type via squared terms, not guess from numbers. Example x²+y²+6x−4y−3=0 ⇒(x+3)²+(y−2)²=16; center(−3,2),r4. Example x²+y²−2y+2=0 ⇒x²+(y−1)²=−1: empty.
   
Intersection parabola–line for y=f(x) quadratic and y=mx+b: solve f(x)−mx−b=0, then y. Examples y=(x−1)²+1, y=2x ⇒x²−4x+2=0 →x=2±√2, y=4±2√2. y=x²,y=2x−1 ⇒(x−1)²=0 tangent (1,1); y=x²,y=−1 no real intersection. Horizontal parabola and nonvertical line: substitute y=mx+b into x=h+a(y−k)², results quadratic if m≠0. If m=0, y constant yields one x; vertical line may produce 0,1,2 y roots. 

### Lokus fokus dan directrix (pendalaman)

Untuk $y=k+(x-h)^2/(4p)$, p≠0, focus (h,k+p), directrix y=k−p. Set X=x−h,Y=y−k. Ekuasi jarak squared ke focus dan line:

```math
X^2+(Y-p)^2=(Y+p)^2\iff X^2=4pY.
```

Kedua jarak nonnegative, square equality equivalent asli. Jadi lokus exactly parabola dengan a=1/(4p). Jika p<0, opens down. Sideways X=Y²/(4p) focus(h+p,k),directrix x=h−p. Contoh y=2x²: p=1/8, focus (0,1/8), directrix y=−1/8. Source p296 menyebut optical focus tanpa derivasi; kita tambahkan pembuktian jarak dan model di bawah.

Model pantulan ideal: parabola horizontal Y²=4pX,p>0; parameter point P=(pt²,2pt), focus F=(p,0). Tangent direction D=(t,1) from algebraic tangent line $X=pt^{2}+t(Y-2pt)$ (substitusi yields $(Y-2pt)^2=0$ sebagai intersection tunggal), normal N=(1,−t).

Ray incoming horizontal from positive x toward mirror has direction I=(−1,0). Reflect direction across tangent line $I'=I-2(I\cdot N)/(N\cdot N)N$, giving $I'=((1-t^{2})/(1+t^{2}),-2t/(1+t^{2}))$. F−P=p(1−t²,−2t)=p(1+t²)I', positive scalar.

Maka outgoing ray menuju focus. Ini hukum ideal geometric reflection, tanpa wave/material optics; parabola mirror can focus rays parallel axis, not every incoming horizontal ray regardless direction/side.
   
![Parabola dan lokasi fokus](assets/analytic-parabola.svg)

## 4. Elips: mixed dilation dan persamaan kanonik

Mixed stretch F_ab(x,y)=(ax,by), a,b>0. Unit circle x²+y²=1 gives image (u,v) satisfying

```math
\frac{u^2}{a^2}+\frac{v^2}{b^2}=1.
```

Converse: if (u,v) satisfies, choose x=u/a,y=v/b; then norm1 and F_ab(x,y)=(u,v). **Perbaikan cetak R1 p298:** pembuktian arah balik tercetak y=u/b (diverifikasi visual); benar y=v/b, karena v=by. Jika mengambil u/b, F_ab yields (u,u), salah kecuali u=v.

Dua inklusi menjaga equality kurva. Jika a atau b=0, mixed image menjadi segment/point (bukan ellipse nondegenerate), karena inverse division by zero unavailable. Untuk a,b nonzero bertanda, shape uses absolute values, tetapi R1 memilih positive.
   
Translation center (h,k):

```math
\frac{(x-h)^2}{a^2}+\frac{(y-k)^2}{b^2}=1.
```

Extremities (h±a,k),(h,k±b), karena jika Y=0, X²/a²=1; jika X=0, Y²/b²=1. Dari sum nonnegative, |X|≤a,|Y|≤b; these extrema attained, center h,k is midpoint symmetry not point on boundary (sum0). If a=b circle radius a; if a>b major horizontal, if b>a major vertical. Full axis lengths2a,2b; denominator adalah kuadrat semi-axis, jangan membaca denom25 sebagai length25: a5. Parameter x=h+a cosθ,y=k+b sinθ; conversely normalize unit circle then choose θ, all points included.

Contoh $9(x+2)^2+4(y-1)^2=36$ ⇒$(x+2)^2/4+(y-1)^2/9=1$, center(−2,1), semi axes2,3; major vertical, endpoints (−4,1),(0,1),(−2,−2),(−2,4). Example $16x^{2}+25(y+1)^{2}=1$, a=1/4,b=1/5, center(0,−1); axis lengths1/2,2/5. 
If general $Ax^{2}+By^{2}+Dx+Ey+F=0$ with A,B>0, complete squares separately; normalized RHS K>0 gives denominators K/A,K/B. K=0 singleton, K<0 empty. If A/B opposite signs hyperbola or pair lines; see later. 
   
Line intersection: y=mx+d, set X=x−h, Y=mX+(mh+d−k)=mX+e. Substitute

```math
(1/a^2+m^2/b^2)X^2+(2me/b^2)X+(e^2/b^2-1)=0.
```

Use Δ classify and X→x=h+X,y=mx+d. Vertical line x=c yields 0/1/2 y depending normalized coordinate. Example ellipse x²/9+y²/4=1, line y=x. Then (1/9+1/4)x²=1 ⇒x²=36/13⇒x=y=±6/√13, same sign. Line x=3 yields y=0 tangent; line x=4 gives no solution. 
   
Focus property (extension): if a>b, let c=√(a²−b²) and F±=(±c,0). For P=(a cosθ,b sinθ), 

```math
d(P,F_+)^2=(a\cos\theta-c)^2+b^2\sin^2\theta
=a^2-2ac\cos\theta+c^2\cos^2\theta=(a-c\cos\theta)^2.
```

Because a>c, sqrt= a−c cosθ. Other distance a+c cosθ. Sum=2a. Conversely if d_++d_-=2a, subtract squared distances to find d_-−d_+=2cx/a, hence d_+=a−cx/a, use squared equality d_+²=(a−cx/a)² and d_+²=(x−c)²+y². Equate and cancel −2cx: x²+c²+y²=a²+c²x²/a² ⇒ y²=(a²−c²)(1−x²/a²)=b²(1−x²/a²). Thus x²/a²+y²/b²=1 (for a>b>0; if c=0 circle). No sign ambiguity because distances known nonnegative. Translate/rotate if center/major axis different. 
   
![Elips dari mixed dilation](assets/analytic-ellipse.svg)

## 5. Hiperbola rectangular: reciprocal, domain dan asimtot

Untuk $xy=c$, c≠0, x dan y tidak boleh nol, sehingga ekuivalen y=c/x dengan domain x∈R\{0}. Jika c>0, sign x,y sama ⇒ branches QI,QIII. Jika c<0, signs opposite ⇒ QII,QIV. Fungsi odd: f(−x)=−f(x), symmetry origin.

Karena xy symmetric under swap x,y, graph juga symmetric pada y=x; dengan central reflection, juga y=−x. Jika c=0, equation xy=0 berarti union axes x=0 atau y=0, bukan hyperbola nondegenerate, dan tidak ekuivalen y=0/x tanpa menjaga vertical branch. R1 menyatakan bentuk c number, kita tambahkan syarat yang perlu.

Behavior: c>0, pada x>0, jika x bertambah maka c/x berkurang; pada x<0, untuk x1<x2<0, 1/x1 >1/x2 (misal −4<−2 ⇒−1/4>−1/2), juga strictly decreasing. Pada c<0 kebalikannya increasing setiap branch. Dekat x=0 dari kanan, magnitude c/x arbitrarily large; dari kiri sign opposite. Saat x→±∞, y→0 karena |c|/|x|→0. Jadi asimtot vertical x=0, horizontal y=0. Tidak menyatakan curve menyentuh axis di x infinity yang bukan titik real; kedua axes tidak pernah dicapai untuk c≠0.

Translation center (h,k):

```math
(x-h)(y-k)=c,\quad y=k+\frac{c}{x-h},\quad x\ne h.
```

Asymptotes x=h,y=k. Relative quadrants same sign properties. Center is intersection asymptotes, not on curve. Table example c=−6,h=2,k=−1: offsets X=−3,−2,−1,1,2,3; Y=c/X=2,3,6,−6,−3,−2; add center. Curve branches in relative II,IV. 
General bilinear equation axy+bx+dy+e=0,a≠0:
divide by a; $xy+(b/a)x+(d/a)y=-e/a$.
Complete the rectangular product

```math
(x+d/a)(y+b/a)=bd/a^2-e/a.
```

Thus h=−d/a,k=−b/a,c=bd/a²−e/a. Example $2xy-6x+4y-10=0$: $(x+2)(y-3)=5-6=-1$. Center (−2,3), c negative, asymptotes x=−2,y=3. If c=0, pair lines. 
   
For rational form $y=(ax+b)/(cx+d), c\ne0$, domain cx+d≠0; perform division:

```math
y=\frac a c+\frac{bc-ad}{c^2}\frac1{x+d/c}.
```

Check expansion: a/c + [(bc−ad)/c²]/(x+d/c) = [a(cx+d)+(bc−ad)]/[c(cx+d)] = (ax+b)/(cx+d). Center h=−d/c,k=a/c, product constant C=(bc−ad)/c². If C=0, constant y=k with hole x=h, not entire line, because original rational excludes h. If C≠0, curve rectangular hyperbola.

Example $y=(3x+7)/(x-2)=3+13/(x-2)$; h=2,k=3,C=13. Another $y=(-2x+1)/(x+4)=-2+9/(x+4)$, C=9. If denominator linear coefficient c=0 but d≠0, rational expression reduces line, not hyperbola. If c=d=0 undefined all inputs.
   
Line intersection with y=mx+b:

```math
(x-h)(mx+b-k)=c.
```

Set X=x−h, e=mh+b−k: $mX^{2}+eX-c=0$. If m≠0, quadratic classify Δ=e²+4mc; since c≠0, root X=0 impossible. If m=0, equation eX=c: when e≠0 unique X, when e=0 no solution (horizontal asymptote). Vertical x=r similarly one point if r≠h, none if r=h. Example $(x-1)(y+2)=3,y=x+1$, X=x−1,Y=x+3=X+4; X²+4X−3=0 ⇒X=−2±√7, x=−1±√7, y=±√7, same sign. Example y=1/x with line y=−x gives x²=−1 no real. Line y=−x+2 gives x²−2x+1=0 tangent (1,1). 
   
Physical illustrative inverse relationship in R1 p303: magnitude scales like k/x on positive distance axis. Distance is nonnegative; if referring to both sides of origin x coordinate real but x≠0, distance is |x|, hence magnitude f=k/|x| for k>0, not negative force magnitude on left. A signed component with direction can instead be k/x for repulsive along x-axis (positive for x>0, negative for x<0).

This distinction model quantity versus signed coordinate avoids interpreting a negative number as negative magnitude. No claim this inverse-distance physical law universally holds; source assumes a particular hypothetical model.
   
![Hiperbola reciprocal dan asimtot](assets/analytic-reciprocal.svg)

## 6. Rotasi hiperbola, selisih kuadrat, dan dilatasi

Ambil H={(x,y):xy=c}, c≠0. Rotasi CCW π/4 around origin:

```math
u=(x-y)/\sqrt2,\qquad v=(x+y)/\sqrt2.
```

Then $v^{2}-u^{2}=((x+y)^{2}-(x-y)^{2})/2=2xy=2c$. This gives inclusion image⊆{v²−u²=2c}. Converse: given (u,v) satisfying v²−u²=2c, inverse rotation θ=−π/4 gives $x=(u+v)/\sqrt2,\ y=(v-u)/\sqrt2$; then xy=(v²−u²)/2=c. Substitution into forward matrix returns (u,v) exactly. Hence equality, not just one inclusion. 
   
Clockwise −π/4 gives u=(x+y)/√2,v=(−x+y)/√2, so $u^{2}-v^{2}=2c$. Rotasi 3π/4 gives same orientation sign as −π/4 (anggular separation π gives central reflection, original hyperbola centrally symmetric); equation u²−v²=2c. Rotasi −3π/4 gives same as +π/4: v²−u²=2c. Check via sin/cos signs or central reflection. 
   
If c>0, CCW gives vertical branches v=±√(u²+2c), vertices (0,±√(2c)), no u-axis intersection. If c<0, rewrite u²−v²=−2c>0, horizontal branches u=±√(v²−2c), vertices (±√(-2c),0). Asymptotes after rotation are u=v, u=−v, because x-axis maps to u=v and y-axis maps to u=−v. Can also derive $|\sqrt{u^2+K}-|u||=K/(\sqrt{u^2+K}+|u|)\to0$, proof actual gap. 
   
Example xy=7→v²−u²=14 (CCW), vertical vertices ±√14; xy=−5→v²−u²=−10 ⇔u²−v²=10 horizontal ±√10. Clockwise rotate xy=−5→u²−v²=−10 ⇔v²−u²=10 vertical. This handles all signs. If c=0, rotated pair axes become pair lines u=±v, not hyperbola.

Relation with uniform dilation r>0: if original xy=1, scaling coordinates (r x,r y) gives their product r²; conversely divide by r. Thus xy=c>0 is dilation by √c. For c<0 use xy=−1 then scale √|c|, or reflect one axis first. Rotation commutes with dilation about **same origin**:

```math
R_\theta(rP)=rR_\theta(P),
```

because matrix action linear, factor r each component. Geometrically radius scaled and angle unchanged. If distinct centers, generally not commute. R1 theorem therefore rotating dilation r of xy=1 gives v²−u²=2r². To produce v²−u²=18, original xy=9; r=3. Factor2 is important. 
   
General axis-aligned hyperbola canonical $(u-h)^2/a^2-(v-k)^2/b^2=1$ with a,b>0 horizontal; vertical swap. Mixed dilation of rectangular diagonal difference curve yields different slopes asymptotes $(v-k)=\pm(b/a)(u-h)$. For horizontal branches vertices(h±a,k), no v-axis intersection through center. Focus property (extra): c=√(a²+b²); foci(h±c,k); difference of distances **absolute value**=2a. Show for right branch relative X≥a, $Y^{2}=b^{2}(X^{2}/a^{2}-1)$. Then

```math
d((X,Y),(c,0))^2=(cX/a-a)^2,\quad d((X,Y),(-c,0))^2=(cX/a+a)^2.
```

Since cX/a≥c>a, distances positive expressions, difference2a. Left branch swaps. Conversely, on the branch where d_-−d_+=2a, the difference of squares is 4cX, so (d_-+d_+)·2a=4cX ⇒ sum=2cX/a. Thus d_+=cX/a−a. Squaring and expanding (X−c)²+Y²=(cX/a−a)² cancels −2cX: Y²=(c²/a²−1)X²+a²−c²=b²(X²/a²−1). Therefore X²/a²−Y²/b²=1; since sum is nonnegative, X≥a. Other branch swaps foci/sign X. No confuse c focus distance with reciprocal constant c; denote f when needed. 
   
![Rotated reciprocal hyperbolas](assets/analytic-rotated-hyperbola.svg)
   
## 7. Unified classification and proof strategy

For equations with no xy cross term, after completing squares:
- one variable squared plus one linear other ⇒ parabola if both coefficients nonzero;
- equal same-sign quadratic coefficients after normalization ⇒ circle if RHS positive;
- same sign distinct ⇒ ellipse if RHS positive;
- opposite signs, nonzero constant ⇒ hyperbola (may rotate and scale);
- zero RHS in same-sign ⇒ point (or empty if incompatible), in opposite signs ⇒ two intersecting lines;
- if only linear terms ⇒ line (or whole/empty for all coeff zero).
For pure xy cross term plus linear terms, factor to rectangular hyperbola or pair lines. General mixed xy and x²/y² can require rotational diagonalization (eigenvectors later Linear Algebra); do not claim all can be reduced by merely completing square separately. 
   
For graph tasks, list: (1) domain restrictions; (2) canonical form through equivalent, reversible transformations; (3) center/vertex/asymptotes/extrema depending type; (4) symmetry and shape; (5) sample points; (6) if intersection requested solve algebra and substitute **original** equations, not graph approximation alone; (7) recognize degeneracy and count real solutions. 
   
For all conic applications, our coordinate treatment does not demand understanding all optical details, orbital mechanics, or physics. Source intentionally introduces shapes before calculus. The formal relation to plane sections of cones and full classification of conics remains enrichment; knowledge here is enough to recognize common graph families and prove transforms.
   
## 8. Latihan bertingkat

1. Sketch y=-3x+(-8); slope, intersep.
2. Sketch y=-2x+(-7); slope, intersep.
3. Sketch y=-1x+(-6); slope, intersep.
4. Sketch y=0x+(-5); slope, intersep.
5. Sketch y=1x+(-4); slope, intersep.
6. Sketch y=2x+(-3); slope, intersep.
7. Sketch y=3x+(-2); slope, intersep.
8. Sketch y=-3x+(-1); slope, intersep.
9. Sketch y=-2x+(0); slope, intersep.
10. Sketch y=-1x+(1); slope, intersep.
11. Sketch y=0x+(2); slope, intersep.
12. Sketch y=1x+(3); slope, intersep.
13. Sketch y=2x+(4); slope, intersep.
14. Sketch y=3x+(5); slope, intersep.
15. Sketch y=-3x+(6); slope, intersep.
16. Sketch y=-2x+(7); slope, intersep.
17. Garis through (-8, -3) dan (-10, -2), cari slope dan persamaan.
18. Garis through (-7, -2) dan (-8, 0), cari slope dan persamaan.
19. Garis through (-6, -1) dan (-6, 2), cari slope dan persamaan.
20. Garis through (-5, 0) dan (-4, 1), cari slope dan persamaan.
21. Garis through (-4, 1) dan (-2, 3), cari slope dan persamaan.
22. Garis through (-3, 2) dan (-5, 5), cari slope dan persamaan.
23. Garis through (-2, -3) dan (-3, -2), cari slope dan persamaan.
24. Garis through (-1, -2) dan (-1, 0), cari slope dan persamaan.
25. Garis through (0, -1) dan (1, 2), cari slope dan persamaan.
26. Garis through (1, 0) dan (3, 1), cari slope dan persamaan.
27. Garis through (2, 1) dan (0, 3), cari slope dan persamaan.
28. Garis through (3, 2) dan (2, 5), cari slope dan persamaan.
29. Garis through (4, -3) dan (4, -2), cari slope dan persamaan.
30. Garis through (5, -2) dan (6, 0), cari slope dan persamaan.
31. Garis through (6, -1) dan (8, 2), cari slope dan persamaan.
32. Garis through (7, 0) dan (5, 1), cari slope dan persamaan.
33. Interseksi y=-2x+(-4), y=0x+(3).
34. Interseksi y=-1x+(-3), y=1x+(2).
35. Interseksi y=0x+(-2), y=2x+(1).
36. Interseksi y=1x+(-1), y=3x+(0).
37. Interseksi y=2x+(0), y=-3x+(-1).
38. Interseksi y=-2x+(1), y=-2x+(-2).
39. Interseksi y=-1x+(2), y=-1x+(-3).
40. Interseksi y=0x+(3), y=0x+(3).
41. Interseksi y=1x+(4), y=1x+(2).
42. Interseksi y=2x+(5), y=2x+(1).
43. Interseksi y=-2x+(6), y=3x+(0).
44. Interseksi y=-1x+(7), y=-3x+(-1).
45. Potong 1x+(2)y=-3 dan 3x+(-1)y=4.
46. Potong 2x+(1)y=-2 dan 4x+(0)y=3.
47. Potong 3x+(0)y=-1 dan 1x+(1)y=2.
48. Potong 4x+(-1)y=0 dan 2x+(2)y=1.
49. Potong 1x+(-2)y=1 dan 3x+(-1)y=0.
50. Potong 2x+(2)y=2 dan 4x+(0)y=-1.
51. Potong 3x+(1)y=3 dan 1x+(1)y=-2.
52. Potong 4x+(0)y=-3 dan 2x+(2)y=-3.
53. Potong 1x+(-1)y=-2 dan 3x+(-1)y=4.
54. Potong 2x+(-2)y=-1 dan 4x+(0)y=3.
55. Potong 3x+(2)y=0 dan 1x+(1)y=2.
56. Potong 4x+(1)y=1 dan 2x+(2)y=1.
57. Garis slope -2 through (-3, -2).
58. Garis slope -1 through (-2, -1).
59. Garis slope 0 through (-1, 0).
60. Garis slope 1 through (0, 1).
61. Garis slope 2 through (1, -2).
62. Garis slope -2 through (2, -1).
63. Garis slope -1 through (3, 0).
64. Garis slope 0 through (4, 1).
65. Sketch x=-3 dan y=-3; slope dan intersep.
66. Sketch x=-2 dan y=-2; slope dan intersep.
67. Sketch x=-1 dan y=-1; slope dan intersep.
68. Sketch x=0 dan y=0; slope dan intersep.
69. Sketch x=1 dan y=1; slope dan intersep.
70. Sketch x=2 dan y=2; slope dan intersep.
71. Slope through (√2,1),(√2,−3).
72. Slope through (−√3,−2),(√3,4).
73. Line through (π,3),(√2,−2).
74. Line through (−1,√2),(2,−√2).
75. Slope −1/3 through (√5,−2).
76. Slope through (2,−5),(√7,−5).
77. Sketch family y=(3/2)x+b for b∈{−4,−1,0,2,5}.
78. Slope of (π,−2)+t(√3,1)?
79. Slope of (√2,3)+t(0,−5)?
80. Prove slope does not depend order points.
81. Why point-slope form not quotient at anchor?
82. Line y=-2x+(-3) with circle center (-2, -2),r=1, intersections.
83. Line y=-1x+(-2) with circle center (-1, -1),r=2, intersections.
84. Line y=0x+(-1) with circle center (0, 0),r=3, intersections.
85. Line y=1x+(0) with circle center (1, 1),r=4, intersections.
86. Line y=2x+(1) with circle center (-2, 2),r=1, intersections.
87. Line y=-2x+(2) with circle center (-1, -2),r=2, intersections.
88. Line y=-1x+(3) with circle center (0, -1),r=3, intersections.
89. Line y=0x+(-3) with circle center (1, 0),r=4, intersections.
90. Line y=1x+(-2) with circle center (-2, 1),r=1, intersections.
91. Line y=2x+(-1) with circle center (-1, 2),r=2, intersections.
92. Line y=-2x+(0) with circle center (0, -2),r=3, intersections.
93. Line y=-1x+(1) with circle center (1, -1),r=4, intersections.
94. Vertical x=-4 intersects circle center (-2, -4),r=1.
95. Vertical x=-2 intersects circle center (-1, -3),r=2.
96. Vertical x=0 intersects circle center (0, -2),r=3.
97. Vertical x=2 intersects circle center (1, -1),r=4.
98. Vertical x=4 intersects circle center (2, 0),r=1.
99. Vertical x=-4 intersects circle center (-2, 1),r=2.
100. Vertical x=-2 intersects circle center (-1, 2),r=3.
101. Vertical x=0 intersects circle center (0, 3),r=4.
102. Complete square y=1x²+(12)x+(34).
103. Complete square y=-2x²+(-20)x+(-51).
104. Complete square y=3x²+(24)x+(48).
105. Complete square y=-4x²+(-24)x+(-35).
106. Complete square y=1x²+(4)x+(6).
107. Complete square y=-2x²+(-4)x+(-4).
108. Complete square y=3x²+(0)x+(-1).
109. Complete square y=-4x²+(8)x+(-4).
110. Complete square y=1x²+(-4)x+(5).
111. Complete square y=-2x²+(12)x+(-16).
112. Complete square y=3x²+(-24)x+(46).
113. Complete square y=-4x²+(40)x+(-101).
114. Complete square y=1x²+(-12)x+(36).
115. Complete square y=-2x²+(28)x+(-97).
116. Complete square x=1y²+(4)y+(-1).
117. Complete square x=-2y²+(-4)y+(-6).
118. Complete square x=3y²+(0)y+(-3).
119. Complete square x=-1y²+(2)y+(-3).
120. Complete square x=2y²+(8)y+(7).
121. Complete square x=-3y²+(-6)y+(-3).
122. Complete square x=1y²+(0)y+(1).
123. Complete square x=-2y²+(4)y+(0).
124. Complete square x=3y²+(12)y+(15).
125. Complete square x=-1y²+(-2)y+(3).
126. Complete square x²+y²+(4)x+(8)y+(21)=0; classify.
127. Complete square x²+y²+(2)x+(6)y+(10)=0; classify.
128. Complete square x²+y²+(0)x+(4)y+(3)=0; classify.
129. Complete square x²+y²+(-2)x+(2)y+(0)=0; classify.
130. Complete square x²+y²+(-4)x+(0)y+(1)=0; classify.
131. Complete square x²+y²+(4)x+(-2)y+(1)=0; classify.
132. Complete square x²+y²+(2)x+(-4)y+(6)=0; classify.
133. Complete square x²+y²+(0)x+(-6)y+(9)=0; classify.
134. Complete square x²+y²+(-2)x+(-8)y+(16)=0; classify.
135. Complete square x²+y²+(-4)x+(-10)y+(27)=0; classify.
136. Parabola y=1(x−(-2))²+(-2), line y=-2x+(-5); intersection.
137. Parabola y=-2(x−(-1))²+(-1), line y=-1x+(-4); intersection.
138. Parabola y=3(x−(0))²+(0), line y=0x+(-3); intersection.
139. Parabola y=-4(x−(1))²+(1), line y=1x+(-2); intersection.
140. Parabola y=1(x−(-2))²+(2), line y=2x+(-1); intersection.
141. Parabola y=-2(x−(-1))²+(-2), line y=-2x+(0); intersection.
142. Parabola y=3(x−(0))²+(-1), line y=-1x+(1); intersection.
143. Parabola y=-4(x−(1))²+(0), line y=0x+(2); intersection.
144. Parabola y=1(x−(-2))²+(1), line y=1x+(3); intersection.
145. Parabola y=-2(x−(-1))²+(2), line y=2x+(4); intersection.
146. Parabola y=3(x−(0))²+(-2), line y=-2x+(5); intersection.
147. Parabola y=-4(x−(1))²+(-1), line y=-1x+(6); intersection.
148. Ellipse (x−(-1))²/1+(y−(-2))²/1=1; center, extrema and intersect y=-1x+(-3).
149. Ellipse 4(x−(0))²+4(y−(-1))²=16; center, extrema and intersect y=0x+(-2).
150. Ellipse (x−(1))²/9+(y−(0))²/9=1; center, extrema and intersect y=1x+(-1).
151. Ellipse 16(x−(2))²+16(y−(1))²=256; center, extrema and intersect y=-1x+(0).
152. Ellipse (x−(-1))²/1+(y−(2))²/25=1; center, extrema and intersect y=0x+(1).
153. Ellipse 1(x−(0))²+4(y−(-2))²=4; center, extrema and intersect y=1x+(2).
154. Ellipse (x−(1))²/9+(y−(-1))²/4=1; center, extrema and intersect y=-1x+(3).
155. Ellipse 9(x−(2))²+16(y−(0))²=144; center, extrema and intersect y=0x+(-3).
156. Ellipse (x−(-1))²/1+(y−(1))²/16=1; center, extrema and intersect y=1x+(-2).
157. Ellipse 25(x−(0))²+4(y−(2))²=100; center, extrema and intersect y=-1x+(-1).
158. Ellipse (x−(1))²/9+(y−(-2))²/1=1; center, extrema and intersect y=0x+(0).
159. Ellipse 4(x−(2))²+16(y−(-1))²=64; center, extrema and intersect y=1x+(1).
160. Graph 1x²+4y²=1.
161. Graph 4x²+9y²=1.
162. Graph 9x²+16y²=1.
163. Graph 16x²+4y²=1.
164. Graph 25x²+9y²=1.
165. Graph 36x²+16y²=1.
166. Sketch (x−(-3))(y−(-2))=1; center, asimtot, branches, domain; intersect y=x−3.
167. Sketch y=-1+(-2)/(x−(-2)); center, asimtot, branches, domain; intersect y=x−3.
168. Sketch xy+(0)x+(1)y+(-3)=0; center, asimtot, branches, domain; intersect y=x−3.
169. Sketch y=(1x+(-4))/(x−(0)); center, asimtot, branches, domain; intersect y=x−3.
170. Sketch (x−(1))(y−(2))=5; center, asimtot, branches, domain; intersect y=x−3.
171. Sketch y=-2+(-6)/(x−(2)); center, asimtot, branches, domain; intersect y=x−3.
172. Sketch xy+(1)x+(3)y+(-4)=0; center, asimtot, branches, domain; intersect y=x−3.
173. Sketch y=(0x+(-1))/(x−(-2)); center, asimtot, branches, domain; intersect y=x−3.
174. Sketch (x−(-1))(y−(1))=2; center, asimtot, branches, domain; intersect y=x−3.
175. Sketch y=2+(-3)/(x−(0)); center, asimtot, branches, domain; intersect y=x−3.
176. Sketch xy+(2)x+(-1)y+(-6)=0; center, asimtot, branches, domain; intersect y=x−3.
177. Sketch y=(-1x+(-3))/(x−(2)); center, asimtot, branches, domain; intersect y=x−3.
178. Sketch (x−(-3))(y−(0))=6; center, asimtot, branches, domain; intersect y=x−3.
179. Sketch y=1+(-7)/(x−(-2)); center, asimtot, branches, domain; intersect y=x−3.
180. Sketch xy+(-2)x+(1)y+(-3)=0; center, asimtot, branches, domain; intersect y=x−3.
181. Sketch y=(-2x+(-2))/(x−(0)); center, asimtot, branches, domain; intersect y=x−3.
182. Sketch (x−(1))(y−(-1))=3; center, asimtot, branches, domain; intersect y=x−3.
183. Sketch y=0+(-4)/(x−(2)); center, asimtot, branches, domain; intersect y=x−3.
184. Sketch xy+(-1)x+(3)y+(-8)=0; center, asimtot, branches, domain; intersect y=x−3.
185. Sketch y=(2x+(-2))/(x−(-2)); center, asimtot, branches, domain; intersect y=x−3.
186. Sketch (x−(-1))(y−(-2))=7; center, asimtot, branches, domain; intersect y=x−3.
187. Sketch y=-1+(-1)/(x−(0)); center, asimtot, branches, domain; intersect y=x−3.
188. Sketch xy+(0)x+(-1)y+(-2)=0; center, asimtot, branches, domain; intersect y=x−3.
189. Sketch y=(1x+(-5))/(x−(2)); center, asimtot, branches, domain; intersect y=x−3.
190. Sketch (x−(-3))(y−(2))=4; center, asimtot, branches, domain; intersect y=x−3.
191. Sketch y=-2+(-5)/(x−(-2)); center, asimtot, branches, domain; intersect y=x−3.
192. Ubah y=(-4x+(-2))/(1x+(-2)) ke canonical.
193. Ubah y=(-3x+(-1))/(2x+(-1)) ke canonical.
194. Ubah y=(-2x+(0))/(3x+(0)) ke canonical.
195. Ubah y=(-1x+(1))/(1x+(1)) ke canonical.
196. Ubah y=(0x+(2))/(2x+(-2)) ke canonical.
197. Ubah y=(1x+(-2))/(3x+(-1)) ke canonical.
198. Ubah y=(2x+(-1))/(1x+(0)) ke canonical.
199. Ubah y=(3x+(0))/(2x+(1)) ke canonical.
200. Rotate xy=2 by π/4. Equation and vertices.
201. Rotate xy=-3 by −π/4. Equation and vertices.
202. Rotate xy=4 by 3·π/4. Equation and vertices.
203. Rotate xy=-5 by -3·π/4. Equation and vertices.
204. Rotate xy=6 by π/4. Equation and vertices.
205. Rotate xy=-7 by −π/4. Equation and vertices.
206. Rotate xy=8 by 3·π/4. Equation and vertices.
207. Rotate xy=-9 by -3·π/4. Equation and vertices.
208. Rotate xy=10 by π/4. Equation and vertices.
209. Rotate xy=-11 by −π/4. Equation and vertices.
210. Rotate xy=12 by 3·π/4. Equation and vertices.
211. Rotate xy=-13 by -3·π/4. Equation and vertices.
212. Graph equation F(x,y)=c: bagaimana buktikan two set inclusions?
213. Apakah vertical line grafik fungsi y(x)?
214. x² positive for all x?
215. Parabola a=0 in y=k+a(x−h)²?
216. Definisi focus/directrix equation y=x²/(4p) dari distance?
217. Parabola x=2(y−1)²−3, focus and directrix.
218. Buktikan parabola mirror horizontal mengarah parallel incoming ray menuju focus ideal.
219. Buktikan image mixed stretch circle exactly ellipse.
220. Mengapa y=u/b converse source tidak tepat?
221. Ellipse a=2,b=5; major axis?
222. Jika a=b=4 center(3,1), ellipse type?
223. Jika mixed dilation b=0, apakah ellipse?
224. Focus property horizontal ellipse a=5,b=3.
225. xy=0 graph?
226. Rational (2x−6)/(x−3) graph and hole?
227. Bukti |c/x|→0 as |x|→∞.
228. Physical magnitude reciprocal distance on both sides of origin?
229. Derive rotated hyperbola with inverse proof.
230. Dilation factor to turn xy=1 into xy=12?
231. Do rotation and dilation commute?
232. Horizontal hyperbola x²/4−y²/9=1 vertices and asymptotes.
233. Horizontal hyperbola x²/9−y²/16=1 foci and distance difference.
234. Equation x²−y²=0 means?
235. Equation 2x²+3y²=0 means?
236. Equation x²+y²=−3 graph?
237. Graph of line and circle exact intersection method?

## 9. Pembahasan latihan

1. Slope -3; y-int (0,-8); x-int (-8/3,0).
2. Slope -2; y-int (0,-7); x-int (-7/2,0).
3. Slope -1; y-int (0,-6); x-int (-6,0).
4. Slope 0; y-int (0,-5); x-int tidak ada.
5. Slope 1; y-int (0,-4); x-int (4,0).
6. Slope 2; y-int (0,-3); x-int (3/2,0).
7. Slope 3; y-int (0,-2); x-int (2/3,0).
8. Slope -3; y-int (0,-1); x-int (-1/3,0).
9. Slope -2; y-int (0,0); x-int (0,0).
10. Slope -1; y-int (0,1); x-int (1,0).
11. Slope 0; y-int (0,2); x-int tidak ada.
12. Slope 1; y-int (0,3); x-int (-3,0).
13. Slope 2; y-int (0,4); x-int (-2,0).
14. Slope 3; y-int (0,5); x-int (-5/3,0).
15. Slope -3; y-int (0,6); x-int (2,0).
16. Slope -2; y-int (0,7); x-int (7/2,0).
17. m=-1/2, y−(-3)=(-1/2)(x−(-8))
18. m=-2, y−(-2)=(-2)(x−(-7))
19. x=-6, slope undefined
20. m=1, y−(0)=(1)(x−(-5))
21. m=1, y−(1)=(1)(x−(-4))
22. m=-3/2, y−(2)=(-3/2)(x−(-3))
23. m=-1, y−(-3)=(-1)(x−(-2))
24. x=-1, slope undefined
25. m=3, y−(-1)=(3)(x−(0))
26. m=1/2, y−(0)=(1/2)(x−(1))
27. m=-1, y−(1)=(-1)(x−(2))
28. m=-3, y−(2)=(-3)(x−(3))
29. x=4, slope undefined
30. m=2, y−(-2)=(2)(x−(5))
31. m=3/2, y−(-1)=(3/2)(x−(6))
32. m=-1/2, y−(0)=(-1/2)(x−(7))
33. (-7/2,3)
34. (-5/2,-1/2)
35. (-3/2,-2)
36. (-1/2,-3/2)
37. (-1/5,-2/5)
38. sejajar berbeda, kosong
39. sejajar berbeda, kosong
40. berimpit
41. sejajar berbeda, kosong
42. sejajar berbeda, kosong
43. (6/5,18/5)
44. (-4,11)
45. (5/7,-13/7).
46. (3/4,-7/2).
47. (-1/3,7/3).
48. (1/10,2/5).
49. (-1/5,-3/5).
50. (-1/4,5/4).
51. (5/2,-9/2).
52. (-3/4,-3/4).
53. (3,5).
54. (3/4,5/4).
55. (-4,6).
56. (1/6,1/3).
57. y=-2x+(-8).
58. y=-1x+(-3).
59. y=0x+(0).
60. y=1x+(1).
61. y=2x+(-4).
62. y=-2x+(3).
63. y=-1x+(3).
64. y=0x+(1).
65. Vertical x=-3, slope undefined; horizontal y=-3, slope0. Intersep x pada vertical (-3,0), y pada horizontal (0,-3); jika 0 coincide axes terkait.
66. Vertical x=-2, slope undefined; horizontal y=-2, slope0. Intersep x pada vertical (-2,0), y pada horizontal (0,-2); jika 0 coincide axes terkait.
67. Vertical x=-1, slope undefined; horizontal y=-1, slope0. Intersep x pada vertical (-1,0), y pada horizontal (0,-1); jika 0 coincide axes terkait.
68. Vertical x=0, slope undefined; horizontal y=0, slope0. Intersep x pada vertical (0,0), y pada horizontal (0,0); jika 0 coincide axes terkait.
69. Vertical x=1, slope undefined; horizontal y=1, slope0. Intersep x pada vertical (1,0), y pada horizontal (0,1); jika 0 coincide axes terkait.
70. Vertical x=2, slope undefined; horizontal y=2, slope0. Intersep x pada vertical (2,0), y pada horizontal (0,2); jika 0 coincide axes terkait.
71. Undefined, x=√2.
72. m=√3; y+2=√3(x+√3).
73. m=5/(π−√2), y−3=m(x−π).
74. m=−2√2/3, y−√2=m(x+1).
75. y+2=−(x−√5)/3.
76. 0, y=−5.
77. Same slope, vertical shifts, all distinct parallel.
78. 1/√3, independent of P.
79. Undefined, x=√2.
80. Reverse changes numerator and denominator sign, quotient same.
81. Avoid division zero when x=x1; anchor valid.
82. Quadratic 5x²+(8)x+(4)=0; Δ=-16; tidak ada real; y=-2x+(-3).
83. Quadratic 2x²+(4)x+(-2)=0; Δ=32; x=(-4±√32)/(4); y=-1x+(-2).
84. Quadratic 1x²+(0)x+(-8)=0; Δ=32; x=(0±√32)/(2); y=0x+(-1).
85. Quadratic 2x²+(-4)x+(-14)=0; Δ=128; x=(4±√128)/(4); y=1x+(0).
86. Quadratic 5x²+(0)x+(4)=0; Δ=-80; tidak ada real; y=2x+(1).
87. Quadratic 5x²+(-14)x+(13)=0; Δ=-64; tidak ada real; y=-2x+(2).
88. Quadratic 2x²+(-8)x+(7)=0; Δ=8; x=(8±√8)/(4); y=-1x+(3).
89. Quadratic 1x²+(-2)x+(-6)=0; Δ=28; x=(2±√28)/(2); y=0x+(-3).
90. Quadratic 2x²+(-2)x+(12)=0; Δ=-92; tidak ada real; y=1x+(-2).
91. Quadratic 5x²+(-10)x+(6)=0; Δ=-20; tidak ada real; y=2x+(-1).
92. Quadratic 5x²+(-8)x+(-5)=0; Δ=164; x=(8±√164)/(10); y=-2x+(0).
93. Quadratic 2x²+(-6)x+(-11)=0; Δ=124; x=(6±√124)/(4); y=-1x+(1).
94. none
95. (-2, -3±√3).
96. (0, -2±√9).
97. (2, -1±√15).
98. none
99. (-4, 1)
100. (-2, 2±√8).
101. (0, 3±√16).
102. y=1(x−(-6))²+(-2); vertex(-6, -2), axis x=-6, opens up.
103. y=-2(x−(-5))²+(-1); vertex(-5, -1), axis x=-5, opens down.
104. y=3(x−(-4))²+(0); vertex(-4, 0), axis x=-4, opens up.
105. y=-4(x−(-3))²+(1); vertex(-3, 1), axis x=-3, opens down.
106. y=1(x−(-2))²+(2); vertex(-2, 2), axis x=-2, opens up.
107. y=-2(x−(-1))²+(-2); vertex(-1, -2), axis x=-1, opens down.
108. y=3(x−(0))²+(-1); vertex(0, -1), axis x=0, opens up.
109. y=-4(x−(1))²+(0); vertex(1, 0), axis x=1, opens down.
110. y=1(x−(2))²+(1); vertex(2, 1), axis x=2, opens up.
111. y=-2(x−(3))²+(2); vertex(3, 2), axis x=3, opens down.
112. y=3(x−(4))²+(-2); vertex(4, -2), axis x=4, opens up.
113. y=-4(x−(5))²+(-1); vertex(5, -1), axis x=5, opens down.
114. y=1(x−(6))²+(0); vertex(6, 0), axis x=6, opens up.
115. y=-2(x−(7))²+(1); vertex(7, 1), axis x=7, opens down.
116. x=-5+(1)(y−(-2))²; vertex(-5, -2), axis y=-2, opens right.
117. x=-4+(-2)(y−(-1))²; vertex(-4, -1), axis y=-1, opens left.
118. x=-3+(3)(y−(0))²; vertex(-3, 0), axis y=0, opens right.
119. x=-2+(-1)(y−(1))²; vertex(-2, 1), axis y=1, opens left.
120. x=-1+(2)(y−(-2))²; vertex(-1, -2), axis y=-2, opens right.
121. x=0+(-3)(y−(-1))²; vertex(0, -1), axis y=-1, opens left.
122. x=1+(1)(y−(0))²; vertex(1, 0), axis y=0, opens right.
123. x=2+(-2)(y−(1))²; vertex(2, 1), axis y=1, opens left.
124. x=3+(3)(y−(-2))²; vertex(3, -2), axis y=-2, opens right.
125. x=4+(-1)(y−(-1))²; vertex(4, -1), axis y=-1, opens left.
126. (x−(-2))²+(y−(-4))²=-1; empty.
127. (x−(-1))²+(y−(-3))²=0; point (-1, -3).
128. (x−(0))²+(y−(-2))²=1; circle center (0, -2),r=√1.
129. (x−(1))²+(y−(-1))²=2; circle center (1, -1),r=√2.
130. (x−(2))²+(y−(0))²=3; circle center (2, 0),r=√3.
131. (x−(-2))²+(y−(1))²=4; circle center (-2, 1),r=√4.
132. (x−(-1))²+(y−(2))²=-1; empty.
133. (x−(0))²+(y−(3))²=0; point (0, 3).
134. (x−(1))²+(y−(4))²=1; circle center (1, 4),r=√1.
135. (x−(2))²+(y−(5))²=2; circle center (2, 5),r=√2.
136. 1x²+(6)x+(7)=0; Δ=8; x=(-6±√8)/(2); y=-2x+(-5).
137. -2x²+(-3)x+(1)=0; Δ=17; x=(3±√17)/(-4); y=-1x+(-4).
138. 3x²+(0)x+(3)=0; Δ=-36; tidak ada real; y=0x+(-3).
139. -4x²+(7)x+(-1)=0; Δ=33; x=(-7±√33)/(-8); y=1x+(-2).
140. 1x²+(2)x+(7)=0; Δ=-24; tidak ada real; y=2x+(-1).
141. -2x²+(-2)x+(-4)=0; Δ=-28; tidak ada real; y=-2x+(0).
142. 3x²+(1)x+(-2)=0; Δ=25; x=2/3 atau -1; y=-1x+(1).
143. -4x²+(8)x+(-6)=0; Δ=-32; tidak ada real; y=0x+(2).
144. 1x²+(3)x+(2)=0; Δ=1; x=-1 atau -2; y=1x+(3).
145. -2x²+(-6)x+(-4)=0; Δ=4; x=-2 atau -1; y=2x+(4).
146. 3x²+(2)x+(-7)=0; Δ=88; x=(-2±√88)/(6); y=-2x+(5).
147. -4x²+(9)x+(-11)=0; Δ=-95; tidak ada real; y=-1x+(6).
148. Center (-1, -2), extrema (-2, -2),(0, -2),(-1, -3),(-1, -1); X=x−(-1), 2X²+(0)X+(-1)=0; Δ=8; X=(0±√8)/(4); x=X+(-1), y=-1x+(-3).
149. Center (0, -1), extrema (-2, -1),(2, -1),(0, -3),(0, 1); X=x−(0), 4X²+(0)X+(-12)=0; Δ=192; X=(0±√192)/(8); x=X+(0), y=0x+(-2).
150. Center (1, 0), extrema (-2, 0),(4, 0),(1, -3),(1, 3); X=x−(1), 18X²+(0)X+(-81)=0; Δ=5832; X=(0±√5832)/(36); x=X+(1), y=1x+(-1).
151. Center (2, 1), extrema (-2, 1),(6, 1),(2, -3),(2, 5); X=x−(2), 32X²+(96)X+(-112)=0; Δ=23552; X=(-96±√23552)/(64); x=X+(2), y=-1x+(0).
152. Center (-1, 2), extrema (-2, 2),(0, 2),(-1, -3),(-1, 7); X=x−(-1), 25X²+(0)X+(-24)=0; Δ=2400; X=(0±√2400)/(50); x=X+(-1), y=0x+(1).
153. Center (0, -2), extrema (-2, -2),(2, -2),(0, -3),(0, -1); X=x−(0), 5X²+(32)X+(60)=0; Δ=-176; tidak ada real; x=X+(0), y=1x+(2).
154. Center (1, -1), extrema (-2, -1),(4, -1),(1, -3),(1, 1); X=x−(1), 13X²+(-54)X+(45)=0; Δ=576; X=3 atau 15/13; x=X+(1), y=-1x+(3).
155. Center (2, 0), extrema (-2, 0),(6, 0),(2, -3),(2, 3); X=x−(2), 9X²+(0)X+(0)=0; Δ=0; X=0; x=X+(2), y=0x+(-3).
156. Center (-1, 1), extrema (-2, 1),(0, 1),(-1, -3),(-1, 5); X=x−(-1), 17X²+(-8)X+(0)=0; Δ=64; X=8/17 atau 0; x=X+(-1), y=1x+(-2).
157. Center (0, 2), extrema (-2, 2),(2, 2),(0, -3),(0, 7); X=x−(0), 29X²+(24)X+(-64)=0; Δ=8000; X=(-24±√8000)/(58); x=X+(0), y=-1x+(-1).
158. Center (1, -2), extrema (-2, -2),(4, -2),(1, -3),(1, -1); X=x−(1), 1X²+(0)X+(27)=0; Δ=-108; tidak ada real; x=X+(1), y=0x+(0).
159. Center (2, -1), extrema (-2, -1),(6, -1),(2, -3),(2, 1); X=x−(2), 20X²+(128)X+(192)=0; Δ=1024; X=-12/5 atau -4; x=X+(2), y=1x+(1).
160. Center origin, semi-axis 1/1,1/2, extrema (±1/1,0),(0,±1/2).
161. Center origin, semi-axis 1/2,1/3, extrema (±1/2,0),(0,±1/3).
162. Center origin, semi-axis 1/3,1/4, extrema (±1/3,0),(0,±1/4).
163. Center origin, semi-axis 1/4,1/2, extrema (±1/4,0),(0,±1/2).
164. Center origin, semi-axis 1/5,1/3, extrema (±1/5,0),(0,±1/3).
165. Center origin, semi-axis 1/6,1/4, extrema (±1/6,0),(0,±1/4).
166. Center (-3, -2), x=-3,y=-2, branches relative I/III, x≠-3. X=x−(-3), X²+(-4)X−(1)=0; Δ=20; X=(4±√20)/(2); x=X+(-3), y=x−3.
167. Center (-2, -1), x=-2,y=-1, branches relative II/IV, x≠-2. X=x−(-2), X²+(-4)X−(-2)=0; Δ=8; X=(4±√8)/(2); x=X+(-2), y=x−3.
168. Center (-1, 0), x=-1,y=0, branches relative I/III, x≠-1. X=x−(-1), X²+(-4)X−(3)=0; Δ=28; X=(4±√28)/(2); x=X+(-1), y=x−3.
169. Center (0, 1), x=0,y=1, branches relative II/IV, x≠0. X=x−(0), X²+(-4)X−(-4)=0; Δ=0; X=2; x=X+(0), y=x−3.
170. Center (1, 2), x=1,y=2, branches relative I/III, x≠1. X=x−(1), X²+(-4)X−(5)=0; Δ=36; X=5 atau -1; x=X+(1), y=x−3.
171. Center (2, -2), x=2,y=-2, branches relative II/IV, x≠2. X=x−(2), X²+(1)X−(-6)=0; Δ=-23; tidak ada real; x=X+(2), y=x−3.
172. Center (-3, -1), x=-3,y=-1, branches relative I/III, x≠-3. X=x−(-3), X²+(-5)X−(7)=0; Δ=53; X=(5±√53)/(2); x=X+(-3), y=x−3.
173. Center (-2, 0), x=-2,y=0, branches relative II/IV, x≠-2. X=x−(-2), X²+(-5)X−(-1)=0; Δ=21; X=(5±√21)/(2); x=X+(-2), y=x−3.
174. Center (-1, 1), x=-1,y=1, branches relative I/III, x≠-1. X=x−(-1), X²+(-5)X−(2)=0; Δ=33; X=(5±√33)/(2); x=X+(-1), y=x−3.
175. Center (0, 2), x=0,y=2, branches relative II/IV, x≠0. X=x−(0), X²+(-5)X−(-3)=0; Δ=13; X=(5±√13)/(2); x=X+(0), y=x−3.
176. Center (1, -2), x=1,y=-2, branches relative I/III, x≠1. X=x−(1), X²+(0)X−(4)=0; Δ=16; X=2 atau -2; x=X+(1), y=x−3.
177. Center (2, -1), x=2,y=-1, branches relative II/IV, x≠2. X=x−(2), X²+(0)X−(-5)=0; Δ=-20; tidak ada real; x=X+(2), y=x−3.
178. Center (-3, 0), x=-3,y=0, branches relative I/III, x≠-3. X=x−(-3), X²+(-6)X−(6)=0; Δ=60; X=(6±√60)/(2); x=X+(-3), y=x−3.
179. Center (-2, 1), x=-2,y=1, branches relative II/IV, x≠-2. X=x−(-2), X²+(-6)X−(-7)=0; Δ=8; X=(6±√8)/(2); x=X+(-2), y=x−3.
180. Center (-1, 2), x=-1,y=2, branches relative I/III, x≠-1. X=x−(-1), X²+(-6)X−(1)=0; Δ=40; X=(6±√40)/(2); x=X+(-1), y=x−3.
181. Center (0, -2), x=0,y=-2, branches relative II/IV, x≠0. X=x−(0), X²+(-1)X−(-2)=0; Δ=-7; tidak ada real; x=X+(0), y=x−3.
182. Center (1, -1), x=1,y=-1, branches relative I/III, x≠1. X=x−(1), X²+(-1)X−(3)=0; Δ=13; X=(1±√13)/(2); x=X+(1), y=x−3.
183. Center (2, 0), x=2,y=0, branches relative II/IV, x≠2. X=x−(2), X²+(-1)X−(-4)=0; Δ=-15; tidak ada real; x=X+(2), y=x−3.
184. Center (-3, 1), x=-3,y=1, branches relative I/III, x≠-3. X=x−(-3), X²+(-7)X−(5)=0; Δ=69; X=(7±√69)/(2); x=X+(-3), y=x−3.
185. Center (-2, 2), x=-2,y=2, branches relative II/IV, x≠-2. X=x−(-2), X²+(-7)X−(-6)=0; Δ=25; X=6 atau 1; x=X+(-2), y=x−3.
186. Center (-1, -2), x=-1,y=-2, branches relative I/III, x≠-1. X=x−(-1), X²+(-2)X−(7)=0; Δ=32; X=(2±√32)/(2); x=X+(-1), y=x−3.
187. Center (0, -1), x=0,y=-1, branches relative II/IV, x≠0. X=x−(0), X²+(-2)X−(-1)=0; Δ=0; X=1; x=X+(0), y=x−3.
188. Center (1, 0), x=1,y=0, branches relative I/III, x≠1. X=x−(1), X²+(-2)X−(2)=0; Δ=12; X=(2±√12)/(2); x=X+(1), y=x−3.
189. Center (2, 1), x=2,y=1, branches relative II/IV, x≠2. X=x−(2), X²+(-2)X−(-3)=0; Δ=-8; tidak ada real; x=X+(2), y=x−3.
190. Center (-3, 2), x=-3,y=2, branches relative I/III, x≠-3. X=x−(-3), X²+(-8)X−(4)=0; Δ=80; X=(8±√80)/(2); x=X+(-3), y=x−3.
191. Center (-2, -2), x=-2,y=-2, branches relative II/IV, x≠-2. X=x−(-2), X²+(-3)X−(-5)=0; Δ=-11; tidak ada real; x=X+(-2), y=x−3.
192. y=-4+(-10)/(x−(2)), x≠2; hyperbola.
193. y=-3/2+(-5/4)/(x−(1/2)), x≠1/2; hyperbola.
194. y=-2/3+(0)/(x−(0)), x≠0; constant line with hole.
195. y=-1+(2)/(x−(-1)), x≠-1; hyperbola.
196. y=0+(1)/(x−(1)), x≠1; hyperbola.
197. y=1/3+(-5/9)/(x−(1/3)), x≠1/3; hyperbola.
198. y=2+(-1)/(x−(0)), x≠0; hyperbola.
199. y=3/2+(-3/4)/(x−(-1/2)), x≠-1/2; hyperbola.
200. v²−u²=4; vertical, (0,±√4); asymptotes v=±u.
201. v²−u²=6; vertical, (0,±√6); asymptotes v=±u.
202. v²−u²=-8; horizontal, (±√8,0); asymptotes v=±u.
203. v²−u²=-10; horizontal, (±√10,0); asymptotes v=±u.
204. v²−u²=12; vertical, (0,±√12); asymptotes v=±u.
205. v²−u²=14; vertical, (0,±√14); asymptotes v=±u.
206. v²−u²=-16; horizontal, (±√16,0); asymptotes v=±u.
207. v²−u²=-18; horizontal, (±√18,0); asymptotes v=±u.
208. v²−u²=20; vertical, (0,±√20); asymptotes v=±u.
209. v²−u²=22; vertical, (0,±√22); asymptotes v=±u.
210. v²−u²=-24; horizontal, (±√24,0); asymptotes v=±u.
211. v²−u²=-26; horizontal, (±√26,0); asymptotes v=±u.
212. Parameter points all satisfy, every solution expressible by parameter with domain; two directions.
213. Tidak, one x multiple y, tetapi valid graph equation.
214. Nonnegative; x=0 gives0.
215. Horizontal line, not nondegenerate parabola.
216. Square d(P,F)=d(P,line): x²+(y−p)²=(y+p)², iff x²=4py.
217. p=1/8, vertex(−3,1), focus(−23/8,1), line x=−25/8.
218. Parameter P=(pt²,2pt), tangent (t,1), normal(1,−t); reflection of (−1,0) proportional to F−P with positive scalar p(1+t²).
219. u=ax,v=by ⇒u²/a²+v²/b²=1; inverse x=u/a,y=v/b returns unit circle.
220. v=by, inverse wajib y=v/b; y=u/b gives output (u,u).
221. Vertical, length10, minor4.
222. Circle radius4.
223. Unit circle maps to segment [−|a|,|a|] at y=0; no inverse.
224. c=4; foci(±4,0), sum distances10.
225. Union axes, not nondegenerate hyperbola.
226. y=2 for x≠3; point (3,2) omitted.
227. For ε>0 choose |x|>|c|/ε.
228. k/|x|, x≠0; signed radial outward component k/x possible.
229. u=(x−y)/√2,v=(x+y)/√2 ⇒v²−u²=2xy; inverse x=(u+v)/√2,y=(v−u)/√2 gives xy=c.
230. √12=2√3, product scales r².
231. Same origin yes R(rP)=rR(P); different centers not necessarily.
232. (±2,0), y=±(3/2)x.
233. c=5, foci(±5,0), abs difference6.
234. Pair lines y=±x.
235. Origin singleton.
236. Empty real.
237. Substitute line, solve quadratic, check all real roots in original.

## 10. Evaluasi mandiri

Target 20/25. Tuliskan bentuk canonical, domain, center/vertex, axes/asymptotes, exact intersection, serta sketsa. Untuk bukti gunakan dua inklusi.

1. Garis through (−1,5),(2,−1).
2. Garis through (√2,1),(√2,4).
3. Line y=2x+1 and y=−x+7, intersection?
4. Line x−2y=3 and 2x−4y=6, intersection?
5. Intersection y=x and x²+y²=8.
6. Intersection y=3 and x²+y²=4.
7. Vertex y=3x²−12x+7.
8. Vertex x=−2y²−8y+3.
9. Circle x²+y²+4x−6y−3=0.
10. Parabola y=x² and line y=4x−4.
11. Parabola y=x²/8, focus/directrix.
12. Ellipse (x+1)²/16+(y−2)²/9=1, center/extrema.
13. Ellipse 9x²+16y²=1, semi-axis.
14. Ellipse x²/16+y²/9=1 intersects y=0?
15. Prove ellipse mixed stretch inverse.
16. Ellipse a=13,b=5 horizontal, foci sum distances?
17. Hyperbola xy=−4, signs and asymptotes?
18. y=(2x+5)/(x−1) canonical?
19. y=(3x+6)/(x+2) graph?
20. Hyperbola (x−1)(y+2)=2 and y=x−2 intersection.
21. Rotate xy=6 CCW45°.
22. Rotate xy=−3 clockwise45°.
23. For x²/25−y²/9=1, asymptotes and vertices?
24. x²−4y²=0, graph?
25. Why y=1/x at x=0 undefined rather than infinity?

## 11. Pembahasan evaluasi dan audit

1. m=−2, y=−2x+3.
2. x=√2; slope undefined.
3. (2,5).
4. Berimpit, seluruh line.
5. (2,2),(−2,−2).
6. None.
7. y=3(x−2)²−5, vertex(2,−5), opens up.
8. x=−2(y+2)²+11, vertex(11,−2), opens left.
9. Center(−2,3), radius4.
10. (x−2)²=0, tangent(2,4).
11. p=2, focus(0,2), directrix y=−2.
12. Center(−1,2), extrema(−5,2),(3,2),(−1,−1),(−1,5).
13. a=1/3,b=1/4.
14. (±4,0).
15. Choose x=u/a,y=v/b; normalized sum1 ensures initial circle.
16. c=12, foci(±12,0), sum26.
17. Branches QII,QIV, axes.
18. y=2+7/(x−1), center(1,2), x≠1.
19. y=3, hole at x=−2.
20. X=x−1; Y=y+2=x=X+1; X²+X−2=0⇒X=1 or −2; points(2,0),(−1,−3).
21. v²−u²=12, vertices(0,±√12).
22. u²−v²=−6⇒v²−u²=6, vertical.
23. y=±3x/5, vertices(±5,0).
24. pair lines x=±2y.
25. Division by zero not defined; one-sided limits diverge, no graph point at x=0.

**Audit:** R1 Bab 12 §§1–5 hlm.281–310 dibaca utuh hingga Part Four. R1 p298 inverse ellipse y=u/b diperiksa visual dan diperbaiki v/b, p292 positive squared value dibatasi x≠0, c=0 reciprocal degenerates, p303 signed magnitude dibedakan domain.

Semua keluarga line including irrational/fractions/slope/parametric/parallel/intersections, parabola circle square completion (both directions/signs/vertical), ellipse normalization and line intersection, 26 families hyperbola rational/shift/factor plus line intersections, all rotation signs, proof forward/inverse and positive dilation commute.

Lokus fokus/directrix, optical ideal, general conic degeneracy and focal properties are original depth extensions. All exercises original. R1 Bab12 selesai.
