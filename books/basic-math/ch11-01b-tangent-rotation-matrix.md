# Bab 11.1 B — Tangen, identitas penjumlahan dan matriks rotasi

**Sumber:** R1 Bab 11 §§4–6 hlm. 266–280 (hingga Bab 12). Tangen, cot/sec/csc, aplikasi pengukuran dan pantulan biliar, identitas sum/difference, double/half/multiple-angle, product-to-sum, model optimisasi dan seluruh matriks rotasi/mixed dilation.

## 1. Tangen dan fungsi reciprocal: definisi dengan domain

| Istilah | Etimologi | Arti |
|---|---|---|
| Tangen | Latin *tangere*, menyentuh. | Secara trigonometri sin x/cos x, berkaitan slope garis yang memotong unit tangent line. |
| Kotangen | *Complementary tangent*, tangen komplemen. | cos x/sin x; reciprocal tan ketika tan terdefinisi dan nonzero. |
| Sekan | Latin *secare*, memotong. | 1/cos x, hanya ketika cos x≠0. |
| Kosekan | *Complementary secant*. | 1/sin x, hanya ketika sin x≠0. |
| Asimtot | Yunani *asymptōtos*, tidak berimpit. | Garis yang didekati grafik dalam suatu limit; asimtot vertikal terjadi saat nilai fungsi tidak terbatas dekat absis tertentu. |
| Identitas | Latin *identitas*, kesamaan. | Persamaan yang benar untuk setiap input pada domain bersama. |
| Matriks | Latin *matrix*, induk/wadah. | Susunan bilangan menurut baris dan kolom; tindakan pada vektor kolom melalui dot product baris. |

Dari unit circle, bila cos x≠0,

```math
\tan x=\frac{\sin x}{\cos x}.
```

Bila ray melalui (a,b)≠O, sin=b/r dan cos=a/r, sehingga tan=b/a jika a≠0. Dalam triangle kanan acute, tan=opposite/adjacent: rasio dua kaki, bukan hypotenuse. Contoh ray (−3,4), tan=−4/3, meskipun radius5; ray parallel (6,−8) memberi sama karena ray opposite memiliki slope sama. Jika a=0, arah vertikal, tan tidak terdefinisi (b≠0). Null vector bukan ray. 

Domain tan: R kecuali x=π/2+kπ, k∈Z. Karena cos nol persis titik tersebut dan sin ±1, tidak ada pembatalan. Tanda QI+, QII−, QIII+, QIV−; pada horizontal rays tan0=tanπ=0. Tan negative angle odd: tan(−x)=−tan x. Dari sin(x+π)=−sin x dan cos(x+π)=−cos x, quotient tetap, jadi period π. Ini period terkecil positive: tan T=tan0=0 memaksa T∈πZ. 
Tangen slope dari garis melalui origin y=mx ialah m=b/a. Untuk garis umum y=mx+c, pilih vektor arah (1,m) atau (−1,−m); kedua tan sama. Tidak memakai origin coordinate dari titik pada garis umum secara langsung.

Sebagai contoh garis y=−2x+5 mempunyai slope−2 dari difference dua titik, sedangkan P=(1,3) pada garis memberi y/x=3 yang bukan slope. Vertical line tidak mempunyai slope finite. Jika dua garis nonvertical perpendicular, slopes m₁m₂=−1 (dot product (1,m1)·(1,m2)=0), atau horizontal dan vertikal sebagai kasus terpisah.

Nilai tan special:
- θ=π/6 →(1/2)/(√3/2)=1/√3=√3/3.
- θ=π/4 →1.
- θ=π/3 →√3.
- θ=0 →0; θ=π/2 tak terdefinisi, bukan angka infinity yang bisa dipakai membagi.
 
Jika tan=t real, sin=t cos, maka identitas sin²+cos²=1 ⇒(1+t²)cos²=1. Jadi **semua pasangan** $(\cos,\sin)=(\varepsilon/\sqrt{1+t^2},\varepsilon t/\sqrt{1+t^2})$, ε=±1 (kedua terkait tanda). Misalnya t=−3/2, cos=±2/√13, sin=∓3/√13.

Tanda bukan dua pilihan independen. t=0, sin0, cos±1 (arah 0 atau π). Jika interval acute, cos positive. Bila hanya ingin θ∈(−π/2,π/2), tan memiliki satu solusi tiap t karena monotonic dan unbounded, inverse tan diperkenalkan secara konseptual, fungsi inverse terperinci di bab fungsi.

Fungsi reciprocal:

```math
\cot x=\frac{\cos x}{\sin x}\quad(\sin x\ne0),\qquad \sec x=\frac1{\cos x},\quad \csc x=\frac1{\sin x}.
```

R1 hlm.270 mendefinisikan cot x=1/tan x. Definisi literal ini hanya berlaku ketika tan ada dan bukan nol, yakni sin≠0 **dan** cos≠0; formula cos/sin memperluas domain pada cos=0 (cot=0), definisi standar kotangen. Kita bedakan keduanya dengan jelas, bukan menyamakan pembagian oleh fungsi tak terdefinisi. 
Domain kotangen/cosecant: x≠kπ. Domain secant: x≠π/2+kπ. Tan dan cot periodπ (cot(−x)=−cot x); sec dan csc period2π, sec even, csc odd. Csc tidak pernah 0, sec juga tidak. Range cot/tan seluruh real; sec/csc $(-\infty,-1]\cup[1,\infty)$, karena |sin|,|cos|≤1. Identitas:

```math
1+\tan^2x=\sec^2x
```

dari bagi sin²+cos²=1 dengan cos² (cos≠0);

```math
1+\cot^2x=\csc^2x
```

dari bagi dengan sin² (sin≠0). Tidak memperluas identitas algebra ke titik yang salah satu fungsi tidak terdefinisi; domain bersama penting.


### Tabel reciprocal multiples π/6, signed

| n | sudut rad | degree signed | tan | cot standar | sec | csc |
|---:|---|---:|---|---|---|---|
| -12 | -2·π | -360° | 0 | — | 1 | — |
| -11 | -11·π/6 | -330° | √3/3 | √3 | 2√3/3 | 2 |
| -10 | -5·π/3 | -300° | √3 | √3/3 | 2 | 2√3/3 |
| -9 | -3·π/2 | -270° | — | 0 | — | 1 |
| -8 | -4·π/3 | -240° | −√3 | −√3/3 | −2 | 2√3/3 |
| -7 | -7·π/6 | -210° | −√3/3 | −√3 | −2√3/3 | 2 |
| -6 | −π | -180° | 0 | — | −1 | — |
| -5 | -5·π/6 | -150° | √3/3 | √3 | −2√3/3 | −2 |
| -4 | -2·π/3 | -120° | √3 | √3/3 | −2 | −2√3/3 |
| -3 | −π/2 | -90° | — | 0 | — | −1 |
| -2 | −π/3 | -60° | −√3 | −√3/3 | 2 | −2√3/3 |
| -1 | −π/6 | -30° | −√3/3 | −√3 | 2√3/3 | −2 |
| 0 | 0 | 0° | 0 | — | 1 | — |
| 1 | π/6 | 30° | √3/3 | √3 | 2√3/3 | 2 |
| 2 | π/3 | 60° | √3 | √3/3 | 2 | 2√3/3 |
| 3 | π/2 | 90° | — | 0 | — | 1 |
| 4 | 2·π/3 | 120° | −√3 | −√3/3 | −2 | 2√3/3 |
| 5 | 5·π/6 | 150° | −√3/3 | −√3 | −2√3/3 | 2 |
| 6 | π | 180° | 0 | — | −1 | — |
| 7 | 7·π/6 | 210° | √3/3 | √3 | −2√3/3 | −2 |
| 8 | 4·π/3 | 240° | √3 | √3/3 | −2 | −2√3/3 |
| 9 | 3·π/2 | 270° | — | 0 | — | −1 |
| 10 | 5·π/3 | 300° | −√3 | −√3/3 | 2 | −2√3/3 |
| 11 | 11·π/6 | 330° | −√3/3 | −√3 | 2√3/3 | −2 |
| 12 | 2·π | 360° | 0 | — | 1 | — |

### Tabel reciprocal multiples π/4, signed

| n | sudut rad | degree signed | tan | cot standar | sec | csc |
|---:|---|---:|---|---|---|---|
| -8 | -2·π | -360° | 0 | — | 1 | — |
| -7 | -7·π/4 | -315° | 1 | 1 | √2 | √2 |
| -6 | -3·π/2 | -270° | — | 0 | — | 1 |
| -5 | -5·π/4 | -225° | −1 | −1 | −√2 | √2 |
| -4 | −π | -180° | 0 | — | −1 | — |
| -3 | -3·π/4 | -135° | 1 | 1 | −√2 | −√2 |
| -2 | −π/2 | -90° | — | 0 | — | −1 |
| -1 | −π/4 | -45° | −1 | −1 | √2 | −√2 |
| 0 | 0 | 0° | 0 | — | 1 | — |
| 1 | π/4 | 45° | 1 | 1 | √2 | √2 |
| 2 | π/2 | 90° | — | 0 | — | 1 |
| 3 | 3·π/4 | 135° | −1 | −1 | −√2 | √2 |
| 4 | π | 180° | 0 | — | −1 | — |
| 5 | 5·π/4 | 225° | 1 | 1 | −√2 | −√2 |
| 6 | 3·π/2 | 270° | — | 0 | — | −1 |
| 7 | 7·π/4 | 315° | −1 | −1 | √2 | −√2 |
| 8 | 2·π | 360° | 0 | — | 1 | — |


## 2. Grafik dan limit intuitif

Di 0≤x<π/2, sin naik 0→1, cos turun 1→0, maka reciprocal 1/cos positif naik, produk sin·1/cos naik. Dekat π/2 dari kiri, sin→1 dan cos→0⁺ sehingga tan→+∞. Pada −π/2<x≤0, tan odd memberi monotonic naik dari −∞ ke0; seluruh interval (−π/2,π/2) naik.

Untuk interval (π/2,3π/2) dan (−3π/2,−π/2), gunakan period π. Di antara setiap dua asimtot vertikal x=π/2+kπ, tan continuous dan strictly increasing; di asimtot tidak ada titik grafik. Nilai dari kanan π/2 menuju −∞, bukan "melompat" dari finite ke finite.

Bukti monotonic untuk seluruh branch dapat juga dari slope oriented direction, dan dengan rumus penjumlahan berikut sin difference/two positive cos in interval. Continuity unit circle digunakan secara geometris; formal limit akan dikembangkan dalam Calculus.

Kotangen standard =tan(π/2−x), karena complementary identities; setiap branch (kπ,(k+1)π) turun dari +∞ ke−∞, nol di π/2+kπ, vertical asymptotes kπ. Bila memakai reciprocal literal 1/tan, muncul lubang tambahan pada zeros cot yang merupakan x dengan tan undefined; standard melengkapi dengan nilai0 yang limitnya 0. 
Secant/cosecant: reciprocal cos/sin, masing-masing tak terdefinisi pada zero denominator. Pada bagian dengan cos positive, sec≥1 dengan minimum1 pada x=2kπ; dengan cos negative, sec≤−1 dengan maximum−1 pada π+2kπ. Csc analog shift quarter turn. Grafik memiliki cabang dari −∞ hingga−1 atau1 hingga+∞, bukan sin/cos yang dibalik secara vertical saja. 
Buat sampel nilai θ=0,π/6,π/4,π/3,π/2,π,3π/2 dan lanjutkan modulo; titik tidak terdefinisi harus diberi tanda "—" dan asimtot putus-putus. Jangan menghubungkan polylines melewati asimtot. 

![Tangen dan kotangen](assets/tan-cot-graphs.svg)
![Sekan dan kosekan](assets/sec-csc-graphs.svg)

## 3. Pengukuran, geometri lintasan dan pantulan ideal

Model tinggi: jarak horizontal d ke basis menara, ray pengamatan ke puncak membentuk elevation θ terhadap **horizontal** setinggi mata. Jika mata berada h0 di atas basis, tinggi total h=h0+d tanθ. Jika observer ground-level dengan h0=0, h=d tanθ.

Contoh d=70 m, h0=1.6 m, θ=π/4, h=71.6 m. Untuk puncak dengan sudut terhadap ray yang menunjuk ke **basis langsung**, bukan horizontal, angle yang terukur ialah jumlah sudut elevation dan depression; perlu h0 atau ukuran arah horizontal, tidak cukup langsung h=d tanθ tanpa asumsi. R1 exercise9 menyederhanakan dengan mata pada ground-level; kita nyatakan asumsi.
Model balloon: d=240 m, tanθ=√3 pada θ=π/3, tinggi=240√3 m. Triangle dengan observer di garis perpendicular terhadap lintasan dan travelled distance s: hypotenuse c=√(d²+s²), sin=s/c, cos=d/c, tan=s/d. Contoh d=3 km,s=4 km memberi sin4/5,cos3/5,tan4/3. Tidak memerlukan pengukuran langsung objek. Ini model hipotetis, bukan panduan pelacakan.

**Pantulan biliar (model ideal R1 p271).** Kita bentuk rectangle width W=8, height H=12 (berbeda dari source 7×10), origin O=(0,0), B=(W,0), C=(W,H), P=(0,p) dengan p=7. Benda kecil bergerak dari P menuju kanan-bawah membuat sudut acute θ terhadap **vertikal ke bawah**, bukan horizontal. t=tanθ>0.

Law of reflection: komponen normal terhadap dinding berubah tanda, tangential tetap (model tanpa spin, friction, radius). Tujuan menghitung jarak untuk urutan hit bottom Q→right M→top N.
Perpindahan awal mesti Δy=−p, Δx=p t. Maka Q=(p t,0). Syarat 0<pt<W agar Q berada dalam sisi bawah (bukan corner). d(O,Q)=pt; d(P,Q)=p√(1+t²); d(Q,B)=W−pt. Setelah pantul bottom, Δy positif dan ratio Δx/Δy=t. Sampai vertical wall x=W:

```math
M=(W,m),\quad m=\frac{W-pt}{t}=\frac Wt-p.
```

Syarat 0<m<H. d(B,M)=m; d(Q,M)=m√(1+t²)=(W−pt)√(1+t^{-2}); d(M,C)=H−m. Setelah pantul vertical wall, Δx negatif, Δy positif, mencapai top:

```math
N=(W-t(H-m), H)=(2W-t(H+p), H).
```

d(M,N)=(H−m)√(1+t²). Syarat 0<x_N<W dan urutan sebelumnya ⇒

```math
\frac{W}{H+p}<t<\min(W/p,\;2W/(H+p)).
```

Karena m>0 memberi t<W/p dan m<H memberi t>W/(H+p), x_N>0 memberi t<2W/(H+p), x_N<W ekuivalen t>W/(H+p). Jika equality, salah satu hit corner, model pantul corner perlu aturan tambahan. Untuk W=8,H=12,p=7, rentang 8/19<t<16/19 (W/p>16/19). 
Contoh t=1/2: Q=(7/2,0), m=16−7=9, M=(8,9), N=(16−19/2,12)=(13/2,12). d(O,Q)=7/2, d(P,Q)=7√5/2, d(Q,B)=9/2, d(B,M)=9, d(Q,M)=9√5/2, d(M,C)=3, d(M,N)=3√5/2. Untuk θ=30° t=1/√3, periksa rentang, formula menghasilkan Qx=7/√3, m=8√3−7, N_x=16−19/√3, jarak masing-masing dari formula tersebut. 
Jika diberikan s=sinθ, θ acute ⇒cosθ=√(1−s²), t=s/√(1−s²). Maka lima formula:

```math
d(O,Q)=\frac{ps}{\sqrt{1-s^2}},\quad d(P,Q)=\frac p{\sqrt{1-s^2}},\quad d(Q,B)=W-\frac{ps}{\sqrt{1-s^2}},
```

```math
d(B,M)=\frac{W\sqrt{1-s^2}}s-p,\quad d(Q,M)=\frac Ws-\frac p{\sqrt{1-s^2}}.
```

Semua berlaku hanya 0<s<1 dan angular domain for intended sequence. Hubungan ini menyelesaikan keluarga source p271 tentang parameter tan dan sin, bukan sekadar plot. 

![Pantulan pada tiga sisi](assets/billiard-trig.svg)

## 4. Rumus penjumlahan sinus dan kosinus

Tujuan tidak hanya menghafal formula. Kita ingin memperoleh koordinat arah x+y dari arah x dan y, dengan operasi bilangan. R1 memberi pembuktian melalui dua coordinate systems dan squared distance. Gunakan unit circle dan isometri rotasi geometris yang telah dibuktikan (atau perubahan axes orthogonal yang mempertahankan jarak). Jangan menggunakan formula matriks rotasi trig yang sedang ingin dibuktikan, karena ia bergantung rumus penjumlahan.

Ambil P=U_0=(1,0), Q=U_{A+B}=(cos(A+B),sin(A+B)). Dari squared Euclidean distance,

```math
d(P,Q)^2=(\cos(A+B)-1)^2+\sin^2(A+B)=2-2\cos(A+B).
```

Sekarang ubah axes menjadi sumbu x' yang arah A dan sumbu y' yang arah A+π/2. Secara definisi radian dan angle orientation, relatif axes baru P berada pada sudut −A, Q pada sudut B; jarak tidak berubah (unit orthonormal axes; bisa dipahami memutar seluruh figur −A, tanpa menggunakan komponen matrix). Maka P'=(cos A,−sin A), Q'=(cos B,sin B). 

```math
d(P',Q')^2=(\cos B-\cos A)^2+(\sin B+\sin A)^2=2-2\cos A\cos B+2\sin A\sin B.
```

Kedua jarak sama, sehingga 

```math
\boxed{\cos(A+B)=\cos A\cos B-\sin A\sin B}.
```

Untuk sine, gunakan sin(A+B)=cos(A+B−π/2). Terapkan formula cos sum dengan A dan B−π/2. Dari quarter-turn identities cos(B−π/2)=sin B, sin(B−π/2)=−cos B. Maka

```math
\boxed{\sin(A+B)=\sin A\cos B+\cos A\sin B}.
```

Formula berlaku semua real A,B karena modulo, tidak hanya acute. Contoh A=π/3,B=π/4, jumlah7π/12=105°. sin=√3/2·√2/2+1/2·√2/2=(√6+√2)/4, cos=(√2−√6)/4 negative QII. 

Difference formula dari ganti B→−B dengan parity:

```math
\sin(A-B)=\sin A\cos B-\cos A\sin B,\quad
\cos(A-B)=\cos A\cos B+\sin A\sin B.
```

Contoh sin(π/12)=sin(π/3−π/4)=(√6−√2)/4, cos(π/12)=(√6+√2)/4. Periksa masing-masing nonnegative (15° in QI), jumlah kuadrat1. 
Formula tan addition (pengembangan): jika cos A,cos B≠0 dan 1−tan A tan B≠0,

```math
\tan(A+B)=\frac{\tan A+\tan B}{1-\tan A\tan B}.
```

Dari quotient dua rumus dan bagi numerator/denominator dengan cos A cos B. Syarat terakhir ekuivalen cos(A+B)≠0 under syarat awal. Jika cos A nol, formula quotient ini tidak berlaku meskipun tan(A+B) mungkin ada; gunakan rumus sin/cos asli, jangan memperluas secara simbolik. Misal tan(π/4+π/4) undefined (denominator0), sementara sin/cos formula valid. 

## 5. Identitas double-angle, half-angle dan multiple angles

Set A=B=x:

```math
\sin2x=2\sin x\cos x,\quad \cos2x=\cos^2 x-\sin^2 x.
```

Dengan Pythagorean identity, cos2x=2cos²x−1=1−2sin²x. Isolasi kuadrat:

```math
\cos^2 x=\frac{1+\cos2x}{2},\quad \sin^2 x=\frac{1-\cos2x}{2}.
```

Ini empat formula SC6–SC9 R1. Semua untuk real x tanpa pembagi fungsi trig. Untuk half-angle ganti x→x/2:

```math
\cos(x/2)=\pm\sqrt{\frac{1+\cos x}{2}},\quad
\sin(x/2)=\pm\sqrt{\frac{1-\cos x}{2}}.
```

Tanda harus sesuai interval half angle. Jika 0≤x≤π/2, x/2∈[0,π/4], kedua nonnegative. Jika −π/2≤x≤0, x/2∈[−π/4,0], cos positive dan sin nonpositive. Data cos x saja tidak menentukan sign keduanya untuk arbitrary real x, karena x dan x+2π mempunyai cos sama tetapi half angles differ π dan signs flip. 
Contoh cos(π/8)=√((1+√2/2)/2)=√(2+√2)/2, sin(π/8)=√(2−√2)/2. Nilai positif sebab π/8 QI. Contoh x=−3π/4, cos x=−√2/2, x/2=−3π/8 QIV, sin half=−√(2+√2)/2, cos half=√(2−√2)/2. 
Jika sin x=3/5 dan x acute, cos x=4/5, sin2x=24/25, cos2x=1−2·9/25=7/25. Jika sin x=3/5 tanpa quadrant, cos=±4/5, sin2x=±24/25, cos2x=7/25 tetap. **Catatan source R1 p276 exercise5:** meminta satu nilai sin2x dari sin x saja tetapi tidak mencetak interval; dua tanda harus dipertimbangkan, atau jika mengadopsi interval acute dari contoh sebelumnya, sebut asumsi. Exercise6 cos2x memang unik dari sin²x. 

Multiple-angle derivasi: tulis s=sin x,c=cos x. 

```math
\sin3x=\sin(2x+x)=2sc\cdot c+(c^2-s^2)s=3sc^2-s^3=3s-4s^3.
```

Cos3x=(c²−s²)c−2sc·s=c³−3cs²=4c³−3c. 

```math
\sin4x=2\sin2x\cos2x=4sc(c^2-s^2).
```

```math
\sin5x=\sin(4x+x)=\sin4x\,c+\cos4x\,s.
```

Dari cos4x=(c²−s²)²−(2sc)²=c⁴−6s²c²+s⁴, maka sin5x=5sc⁴−10s³c²+s⁵=16s⁵−20s³+5s. 
Satu metode berulang:
sin((n+1)x)=sin(nx)c+cos(nx)s dan cos((n+1)x)=cos(nx)c−sin(nx)s, dimulai n=1. Tidak perlu menghafal polinom panjang. Pastikan rumus hanya exponent pada nilai sin/cos, bukan pada angle.

Product-to-sum untuk m,n integer (nyatanya berlaku semua real):

```math
\sin(mx)\sin(nx)=\frac{\cos((m-n)x)-\cos((m+n)x)}2,
```

```math
\sin(mx)\cos(nx)=\frac{\sin((m+n)x)+\sin((m-n)x)}2,
```

```math
\cos(mx)\cos(nx)=\frac{\cos((m+n)x)+\cos((m-n)x)}2.
```

Bukti: expand cos sum/diff; kurangkan dua persamaan menghasilkan 2 sin·sin, jumlahkan memberi 2 cos·cos. Expand sin sum/diff; jumlah memberi 2 sin·cos. Tanda penting pada perbedaan. Sebaliknya dapat mengurai sum dua fungsi melalui ganti A=(u+v)/2, B=(u−v)/2, misal sin u+sin v=2sin((u+v)/2)cos((u−v)/2). Ini pengembangan yang akan membantu kalkulus integrasi, bukan komposisi musik.

Optimisasi model matematis: panjang horizontal suatu aliran air ideal diberikan d(θ)=2K sinθ cosθ, K>0 tetap dan 0≤θ≤π/2. Gunakan sin2θ: d=K sin2θ≤K. Kesamaan jika 2θ=π/2, θ=π/4 (45°), karena 2θ∈[0,π]. Endpoint θ=0 atauπ/2 memberi d=0.

Jika arah/level/nozzle berbeda atau efek tahanan lingkungan, model tidak otomatis berlaku. R1 memberi dua latihan serupa bentuk 2v²/g sinθ cosθ dan 2c sinθ cosθ; kita menganalisis **ekspresi fungsi** untuk v,g,c konstanta positif, bukan klaim akurasi dunia fisik. Batas maksimum masing-masing v²/g dan c diperoleh karena amplitude pengali.

## 6. Dari polar rotation ke matriks

R1 Bab 11 §6 kini membuktikan formula coordinate rotation yang sebelumnya hanya preview Geometri. Jika P=(x,y) ditulis polar (r,θ), rotasi origin φ mengirim P' ke (r,θ+φ). Gunakan rumus penjumlahan:

```math
\begin{aligned}
x'&=r\cos(\theta+\phi)=r\cos\theta\cos\phi-r\sin\theta\sin\phi\\
&=x\cos\phi-y\sin\phi,\\
y'&=r\sin(\theta+\phi)=r\sin\theta\cos\phi+r\cos\theta\sin\phi\\
&=x\sin\phi+y\cos\phi.
\end{aligned}
```

Kasus r=0 langsung P=P'=origin, sehingga berlaku semua titik. Notasi vektor kolom:

```math
R_\phi=\begin{pmatrix}\cos\phi&-\sin\phi\\\sin\phi&\cos\phi\end{pmatrix},\qquad
R_\phi\begin{pmatrix}x\\y\end{pmatrix}
=\begin{pmatrix}x'\\y'\end{pmatrix}.
```

Definisi multiplication matrix-vector 2×2: untuk M=((a,b),(c,d)), hasil (ax+by,cx+dy). Ini dot tiap baris dengan kolom, bukan operasi komponen satu-satu atau penjumlahan diagonal. Contoh M=((4,−2),(3,1)), P=(2,5), hasil (8−10,6+5)=(−2,11). Ukuran vektor column2×1 cocok karena matrix punya 2 kolom. 
Kolom pertama R ialah image e1=(1,0), kolom kedua image e2=(0,1). Keduanya orthonormal (norm1 dan dot0). Dengan ekspansi (cx−sy)²+(sx+cy)²=x²+y², norm terpelihara. Bukti ini dapat digunakan **setelah** rumus addition sudah terbukti; jika memakai sebagai premis pembuktian addition, circular. Determinan c²+s²=1 sehingga orientasi tetap. 

![Rotasi matriks dan basis](assets/trig-rotation-matrix.svg)

φ=π/2: matrix ((0,−1),(1,0)), image (−y,x); φ=π: ((−1,0),(0,−1)), image (−x,−y); φ=−π/2: ((0,1),(−1,0)), image (y,−x). φ=π/4: matrix √2/2·((1,−1),(1,1)), image ((x−y)√2/2,(x+y)√2/2). φ=π/3: matrix ((1/2,−√3/2),(√3/2,1/2)). φ=−π/3: matrix ((1/2,√3/2),(−√3/2,1/2)). Nilai yang sama dengan formula unit-circle previous. Example P=(2,−4), θ=π/6: x'=2·√3/2−(−4)·1/2=√3+2, y'=2·1/2+(−4)√3/2=1−2√3. Squared norms =20 both. 
Rotasi arbitrary center C=(a,b) bukan linear terhadap origin kecuali C=O atau φ=0; formula P'=C+Rφ(P−C), yaitu translate origin first, rotate, translate back. Contoh C=(1,2),P=(4,3), φ=π/2, shifted (3,1), rotated (−1,3), add C→(0,5). 

Dilation relative origin factor r ialah matrix diag(r,r), image (rx,ry). Mixed dilation F_{a,b} dari Bab 8.3 diagonal (a,b) (x,y)→(ax,by). Jika a,b nonzero, inverses diag(1/a,1/b); jika salah satu nol, tidak injective di plane. Norm faktor sama jika |a|=|b|, tetapi isometri hanya |a|=|b|=1. Reflection in x-axis represented diag(1,−1). Tidak semua 2×2 matrices rotation: M=((2,0),(0,1)) stretches x, M=((1,1),(0,1)) shears (1,1)→(2,1) changing length. 

Komposisi matriks rotation (preview): Rφ setelah Rψ ⇒ R_{φ+ψ}. Perhatikan urutan multiplication matrix ditentukan action pada vector: Rφ Rψ P. Kita dapat menguji entri dengan addition identities, misalnya (1,1)=cosφ cosψ−sinφ sinψ=cos(φ+ψ); (1,2)=−cosφ sinψ−sinφ cosψ=−sin(...); baris kedua analog.

Secara object matrix relation RφRψ=R_{φ+ψ}=RψRφ **untuk rotation center origin**. Inverse R_{−φ}, transpose Rφ^T=R_{−φ}. Teori general matrix multiplication, rank, basis, determinant, dan linear transformations menjadi target Linear Algebra; bab ini cukup interpretasi konkret.

## 7. Latihan bertingkat

1. Ray (2,3), hitung tan dan cot standar.
2. Ray (-4,3), hitung tan dan cot standar.
3. Ray (-3,-7), hitung tan dan cot standar.
4. Ray (8,-2), hitung tan dan cot standar.
5. Ray (0,5), hitung tan dan cot standar.
6. Ray (-5,0), hitung tan dan cot standar.
7. Ray (9,12), hitung tan dan cot standar.
8. Ray (11,-5), hitung tan dan cot standar.
9. Ray (-7,0), hitung tan dan cot standar.
10. Ray (0,-3), hitung tan dan cot standar.
11. Jika tan θ=1, semua possible cos/sin?
12. Jika tan θ=-1, semua possible cos/sin?
13. Jika tan θ=2/3, semua possible cos/sin?
14. Jika tan θ=-3/2, semua possible cos/sin?
15. Jika tan θ=0, semua possible cos/sin?
16. Jika tan θ=3/4, semua possible cos/sin?
17. Jika tan θ=5/12, semua possible cos/sin?
18. Jika tan θ=-5/12, semua possible cos/sin?
19. Jika tan θ=7/24, semua possible cos/sin?
20. Jika tan θ=-2/5, semua possible cos/sin?
21. Observer horizontal 25m dari basis, height mata 1.5m, elevation π/6; tinggi total?
22. Observer horizontal 35m dari basis, height mata 1.5m, elevation π/3; tinggi total?
23. Observer horizontal 45m dari basis, height mata 1.5m, elevation π/4; tinggi total?
24. Observer horizontal 55m dari basis, height mata 1.5m, elevation π/6; tinggi total?
25. Observer horizontal 65m dari basis, height mata 1.5m, elevation π/3; tinggi total?
26. Observer horizontal 75m dari basis, height mata 1.5m, elevation π/4; tinggi total?
27. Observer horizontal 85m dari basis, height mata 1.5m, elevation π/6; tinggi total?
28. Observer horizontal 95m dari basis, height mata 1.5m, elevation π/3; tinggi total?
29. Observer horizontal 105m dari basis, height mata 1.5m, elevation π/4; tinggi total?
30. Observer horizontal 115m dari basis, height mata 1.5m, elevation π/6; tinggi total?
31. Radius lintasan observer ideal d=2, travel 5. Cari sin,cos,tan angle observer.
32. Radius lintasan observer ideal d=3, travel 6. Cari sin,cos,tan angle observer.
33. Radius lintasan observer ideal d=4, travel 7. Cari sin,cos,tan angle observer.
34. Radius lintasan observer ideal d=5, travel 8. Cari sin,cos,tan angle observer.
35. Radius lintasan observer ideal d=6, travel 9. Cari sin,cos,tan angle observer.
36. Radius lintasan observer ideal d=7, travel 10. Cari sin,cos,tan angle observer.
37. Radius lintasan observer ideal d=8, travel 11. Cari sin,cos,tan angle observer.
38. Radius lintasan observer ideal d=9, travel 12. Cari sin,cos,tan angle observer.
39. Biliar ideal W=8,H=12,p=7, tanθ=1/2. Cari hit Q,M,N dan tujuh jarak source family.
40. Biliar ideal W=9,H=13,p=8, tanθ=1/2. Cari hit Q,M,N dan tujuh jarak source family.
41. Biliar ideal W=10,H=14,p=9, tanθ=1/2. Cari hit Q,M,N dan tujuh jarak source family.
42. Biliar ideal W=11,H=15,p=10, tanθ=1/2. Cari hit Q,M,N dan tujuh jarak source family.
43. Biliar ideal W=12,H=16,p=11, tanθ=1/2. Cari hit Q,M,N dan tujuh jarak source family.
44. Biliar ideal W=13,H=17,p=12, tanθ=1/2. Cari hit Q,M,N dan tujuh jarak source family.
45. Biliar ideal W=14,H=18,p=13, tanθ=1/2. Cari hit Q,M,N dan tujuh jarak source family.
46. Biliar ideal W=15,H=19,p=14, tanθ=1/2. Cari hit Q,M,N dan tujuh jarak source family.
47. sin x=1/11 tanpa quadrant. Tentukan sin2x,cos2x.
48. sin x=2/11 tanpa quadrant. Tentukan sin2x,cos2x.
49. sin x=3/11 tanpa quadrant. Tentukan sin2x,cos2x.
50. sin x=4/11 tanpa quadrant. Tentukan sin2x,cos2x.
51. sin x=5/11 tanpa quadrant. Tentukan sin2x,cos2x.
52. sin x=6/11 tanpa quadrant. Tentukan sin2x,cos2x.
53. sin x=7/11 tanpa quadrant. Tentukan sin2x,cos2x.
54. sin x=8/11 tanpa quadrant. Tentukan sin2x,cos2x.
55. sin x=9/11 tanpa quadrant. Tentukan sin2x,cos2x.
56. sin x=10/11 tanpa quadrant. Tentukan sin2x,cos2x.
57. cos x=1/11, x∈[0,π/2]. Cari sin(x/2),cos(x/2); ulangi x∈[−π/2,0].
58. cos x=2/11, x∈[0,π/2]. Cari sin(x/2),cos(x/2); ulangi x∈[−π/2,0].
59. cos x=3/11, x∈[0,π/2]. Cari sin(x/2),cos(x/2); ulangi x∈[−π/2,0].
60. cos x=4/11, x∈[0,π/2]. Cari sin(x/2),cos(x/2); ulangi x∈[−π/2,0].
61. cos x=5/11, x∈[0,π/2]. Cari sin(x/2),cos(x/2); ulangi x∈[−π/2,0].
62. cos x=6/11, x∈[0,π/2]. Cari sin(x/2),cos(x/2); ulangi x∈[−π/2,0].
63. cos x=7/11, x∈[0,π/2]. Cari sin(x/2),cos(x/2); ulangi x∈[−π/2,0].
64. cos x=8/11, x∈[0,π/2]. Cari sin(x/2),cos(x/2); ulangi x∈[−π/2,0].
65. cos x=9/11, x∈[0,π/2]. Cari sin(x/2),cos(x/2); ulangi x∈[−π/2,0].
66. cos x=10/11, x∈[0,π/2]. Cari sin(x/2),cos(x/2); ulangi x∈[−π/2,0].
67. Rotation π/2: tulis matriks dan x',y'.
68. Rotasi π/2 pada (4,2), beri coordinates exact dan plot.
69. Rotasi π/2 pada (5,-3), beri coordinates exact dan plot.
70. Rotasi π/2 pada (-3,4), beri coordinates exact dan plot.
71. Rotasi π/2 pada (1,-2), beri coordinates exact dan plot.
72. Rotasi π/2 pada (0,4), beri coordinates exact dan plot.
73. Rotasi π/2 pada (2,0), beri coordinates exact dan plot.
74. Rotasi π/2 pada (-2,2), beri coordinates exact dan plot.
75. Rotasi π/2 pada (-3,-1), beri coordinates exact dan plot.
76. Rotasi π/2 pada (3,1), beri coordinates exact dan plot.
77. Rotasi π/2 pada (-4,-2), beri coordinates exact dan plot.
78. Rotation π/4: tulis matriks dan x',y'.
79. Rotasi π/4 pada (4,2), beri coordinates exact dan plot.
80. Rotasi π/4 pada (5,-3), beri coordinates exact dan plot.
81. Rotasi π/4 pada (-3,4), beri coordinates exact dan plot.
82. Rotasi π/4 pada (1,-2), beri coordinates exact dan plot.
83. Rotasi π/4 pada (0,4), beri coordinates exact dan plot.
84. Rotasi π/4 pada (2,0), beri coordinates exact dan plot.
85. Rotasi π/4 pada (-2,2), beri coordinates exact dan plot.
86. Rotasi π/4 pada (-3,-1), beri coordinates exact dan plot.
87. Rotasi π/4 pada (3,1), beri coordinates exact dan plot.
88. Rotasi π/4 pada (-4,-2), beri coordinates exact dan plot.
89. Rotation π/3: tulis matriks dan x',y'.
90. Rotasi π/3 pada (4,2), beri coordinates exact dan plot.
91. Rotasi π/3 pada (5,-3), beri coordinates exact dan plot.
92. Rotasi π/3 pada (-3,4), beri coordinates exact dan plot.
93. Rotasi π/3 pada (1,-2), beri coordinates exact dan plot.
94. Rotasi π/3 pada (0,4), beri coordinates exact dan plot.
95. Rotasi π/3 pada (2,0), beri coordinates exact dan plot.
96. Rotasi π/3 pada (-2,2), beri coordinates exact dan plot.
97. Rotasi π/3 pada (-3,-1), beri coordinates exact dan plot.
98. Rotasi π/3 pada (3,1), beri coordinates exact dan plot.
99. Rotasi π/3 pada (-4,-2), beri coordinates exact dan plot.
100. Rotation π/6: tulis matriks dan x',y'.
101. Rotasi π/6 pada (4,2), beri coordinates exact dan plot.
102. Rotasi π/6 pada (5,-3), beri coordinates exact dan plot.
103. Rotasi π/6 pada (-3,4), beri coordinates exact dan plot.
104. Rotasi π/6 pada (1,-2), beri coordinates exact dan plot.
105. Rotasi π/6 pada (0,4), beri coordinates exact dan plot.
106. Rotasi π/6 pada (2,0), beri coordinates exact dan plot.
107. Rotasi π/6 pada (-2,2), beri coordinates exact dan plot.
108. Rotasi π/6 pada (-3,-1), beri coordinates exact dan plot.
109. Rotasi π/6 pada (3,1), beri coordinates exact dan plot.
110. Rotasi π/6 pada (-4,-2), beri coordinates exact dan plot.
111. Rotation 3·π/4: tulis matriks dan x',y'.
112. Rotasi 3·π/4 pada (4,2), beri coordinates exact dan plot.
113. Rotasi 3·π/4 pada (5,-3), beri coordinates exact dan plot.
114. Rotasi 3·π/4 pada (-3,4), beri coordinates exact dan plot.
115. Rotasi 3·π/4 pada (1,-2), beri coordinates exact dan plot.
116. Rotasi 3·π/4 pada (0,4), beri coordinates exact dan plot.
117. Rotasi 3·π/4 pada (2,0), beri coordinates exact dan plot.
118. Rotasi 3·π/4 pada (-2,2), beri coordinates exact dan plot.
119. Rotasi 3·π/4 pada (-3,-1), beri coordinates exact dan plot.
120. Rotasi 3·π/4 pada (3,1), beri coordinates exact dan plot.
121. Rotasi 3·π/4 pada (-4,-2), beri coordinates exact dan plot.
122. Rotation 3·π/2: tulis matriks dan x',y'.
123. Rotasi 3·π/2 pada (4,2), beri coordinates exact dan plot.
124. Rotasi 3·π/2 pada (5,-3), beri coordinates exact dan plot.
125. Rotasi 3·π/2 pada (-3,4), beri coordinates exact dan plot.
126. Rotasi 3·π/2 pada (1,-2), beri coordinates exact dan plot.
127. Rotasi 3·π/2 pada (0,4), beri coordinates exact dan plot.
128. Rotasi 3·π/2 pada (2,0), beri coordinates exact dan plot.
129. Rotasi 3·π/2 pada (-2,2), beri coordinates exact dan plot.
130. Rotasi 3·π/2 pada (-3,-1), beri coordinates exact dan plot.
131. Rotasi 3·π/2 pada (3,1), beri coordinates exact dan plot.
132. Rotasi 3·π/2 pada (-4,-2), beri coordinates exact dan plot.
133. Rotation −π/2: tulis matriks dan x',y'.
134. Rotasi −π/2 pada (4,2), beri coordinates exact dan plot.
135. Rotasi −π/2 pada (5,-3), beri coordinates exact dan plot.
136. Rotasi −π/2 pada (-3,4), beri coordinates exact dan plot.
137. Rotasi −π/2 pada (1,-2), beri coordinates exact dan plot.
138. Rotasi −π/2 pada (0,4), beri coordinates exact dan plot.
139. Rotasi −π/2 pada (2,0), beri coordinates exact dan plot.
140. Rotasi −π/2 pada (-2,2), beri coordinates exact dan plot.
141. Rotasi −π/2 pada (-3,-1), beri coordinates exact dan plot.
142. Rotasi −π/2 pada (3,1), beri coordinates exact dan plot.
143. Rotasi −π/2 pada (-4,-2), beri coordinates exact dan plot.
144. Rotation −π/3: tulis matriks dan x',y'.
145. Rotasi −π/3 pada (4,2), beri coordinates exact dan plot.
146. Rotasi −π/3 pada (5,-3), beri coordinates exact dan plot.
147. Rotasi −π/3 pada (-3,4), beri coordinates exact dan plot.
148. Rotasi −π/3 pada (1,-2), beri coordinates exact dan plot.
149. Rotasi −π/3 pada (0,4), beri coordinates exact dan plot.
150. Rotasi −π/3 pada (2,0), beri coordinates exact dan plot.
151. Rotasi −π/3 pada (-2,2), beri coordinates exact dan plot.
152. Rotasi −π/3 pada (-3,-1), beri coordinates exact dan plot.
153. Rotasi −π/3 pada (3,1), beri coordinates exact dan plot.
154. Rotasi −π/3 pada (-4,-2), beri coordinates exact dan plot.
155. Rotation −π/4: tulis matriks dan x',y'.
156. Rotasi −π/4 pada (4,2), beri coordinates exact dan plot.
157. Rotasi −π/4 pada (5,-3), beri coordinates exact dan plot.
158. Rotasi −π/4 pada (-3,4), beri coordinates exact dan plot.
159. Rotasi −π/4 pada (1,-2), beri coordinates exact dan plot.
160. Rotasi −π/4 pada (0,4), beri coordinates exact dan plot.
161. Rotasi −π/4 pada (2,0), beri coordinates exact dan plot.
162. Rotasi −π/4 pada (-2,2), beri coordinates exact dan plot.
163. Rotasi −π/4 pada (-3,-1), beri coordinates exact dan plot.
164. Rotasi −π/4 pada (3,1), beri coordinates exact dan plot.
165. Rotasi −π/4 pada (-4,-2), beri coordinates exact dan plot.
166. Rotation 5·π/4: tulis matriks dan x',y'.
167. Rotasi 5·π/4 pada (4,2), beri coordinates exact dan plot.
168. Rotasi 5·π/4 pada (5,-3), beri coordinates exact dan plot.
169. Rotasi 5·π/4 pada (-3,4), beri coordinates exact dan plot.
170. Rotasi 5·π/4 pada (1,-2), beri coordinates exact dan plot.
171. Rotasi 5·π/4 pada (0,4), beri coordinates exact dan plot.
172. Rotasi 5·π/4 pada (2,0), beri coordinates exact dan plot.
173. Rotasi 5·π/4 pada (-2,2), beri coordinates exact dan plot.
174. Rotasi 5·π/4 pada (-3,-1), beri coordinates exact dan plot.
175. Rotasi 5·π/4 pada (3,1), beri coordinates exact dan plot.
176. Rotasi 5·π/4 pada (-4,-2), beri coordinates exact dan plot.
177. Hitung sin,cos(π/12) dari π/3−π/4.
178. Hitung sin,cos(5π/12) dari π/4+π/6.
179. Hitung sin,cos(7π/12) dari π/3+π/4.
180. Hitung sin,cos(11π/12).
181. Hitung sin,cos(−π/12).
182. Hitung sin,cos(17π/12).
183. Hitung sin,cos(23π/12).
184. Buktikan cos(A+B) dengan dua sistem coordinate.
185. Turunkan sin(A+B) dari formula cos.
186. Turunkan sin(A−B), cos(A−B).
187. Bukti sin2x formula, cos2x formula.
188. Buktikan cos²x=(1+cos2x)/2 dan sin²x=(1−cos2x)/2.
189. Jika sinx=0.7 dan x tidak diketahui quadrant, sin2x unik?
190. Mengapa tanda half-angle tidak boleh selalu plus?
191. Buktikan sin3x=3sinx−4sin³x.
192. Buktikan sin4x=4sc(c²−s²).
193. Buktikan sin5x=16s⁵−20s³+5s.
194. Product-to-sum sin(3x)sin(5x).
195. Product-to-sum sin(4x)cos(7x).
196. Product-to-sum cos(3x)cos(8x).
197. Buktikan tiga product-to-sum identities untuk m,n integer.
198. Maksimalkan Ksin2θ, K>0, θ∈[0,π/2].
199. Model d=2c sinθ cosθ dengan c=8, maksimum θ dan d?
200. tan domain dan period minimum.
201. Cot reciprocal literal domain dan standard domain?
202. Buktikan 1+tan²=sec² dan 1+cot²=csc².
203. Sketsa tan pada −π/2<x≤0, π/2<x<3π/2, −3π/2<x<−π/2.
204. Sketsa cot standard dan sebut holes literal reciprocal.
205. Sketsa sec dan csc, beri domain/range.
206. Hubungan slope garis nonvertical y=mx+c dan tan direction.
207. Biliar W,H,p dan t=tanθ; beri formula semua 7 distances dan syarat sequence.
208. Biliar dengan input sinθ=s, turunkan 5 formula.
209. Biliar W=8,H=12,p=7, θ=π/6. Hitung Q,M,N dan distances.
210. Matrix [[2,−1],[3,4]] dikalikan vector (−2,3).
211. Dilation r=−2 dan mixed a=3,b=−4, matriks?
212. Matriks rotation φ,ψ,φ+ψ, buktikan product.
213. Buktikan rotation matrix preservation norma.
214. Mengapa formula matriks rotasi diturunkan dari polar, bukan dipakai langsung untuk proof addition?
215. Rotasi pusat (2,−1), P=(3,2), −90°.
216. Jika tan A dan tan B finite, kapan tan(A+B) formula quotient tidak berlaku?
217. Tower elevated angle from horizontal 30°, d=40, eye height1.6; tinggi?
218. Jika A=π/2, B=π/4, tan A undefined tetapi tan(A+B)?

## 8. Pembahasan latihan

1. tan=3/2; cot=2/3.
2. tan=-3/4; cot=-4/3.
3. tan=7/3; cot=3/7.
4. tan=-1/4; cot=-4.
5. tan=tidak terdefinisi; cot=0.
6. tan=0; cot=tidak terdefinisi.
7. tan=4/3; cot=3/4.
8. tan=-5/11; cot=-11/5.
9. tan=0; cot=tidak terdefinisi.
10. tan=tidak terdefinisi; cot=0.
11. cos=ε·1/√2, sin=ε·(1)/√2, ε=±1 bersama.
12. cos=ε·1/√2, sin=ε·(-1)/√2, ε=±1 bersama.
13. cos=ε·3/√13, sin=ε·(2)/√13, ε=±1 bersama.
14. cos=ε·2/√13, sin=ε·(-3)/√13, ε=±1 bersama.
15. cos=ε·1/√1, sin=ε·(0)/√1, ε=±1 bersama.
16. cos=ε·4/√25, sin=ε·(3)/√25, ε=±1 bersama.
17. cos=ε·12/√169, sin=ε·(5)/√169, ε=±1 bersama.
18. cos=ε·12/√169, sin=ε·(-5)/√169, ε=±1 bersama.
19. cos=ε·24/√625, sin=ε·(7)/√625, ε=±1 bersama.
20. cos=ε·5/√29, sin=ε·(-2)/√29, ε=±1 bersama.
21. 25√3/3+1.5 m.
22. 35√3+1.5 m.
23. 45+1.5 m.
24. 55√3/3+1.5 m.
25. 65√3+1.5 m.
26. 75+1.5 m.
27. 85√3/3+1.5 m.
28. 95√3+1.5 m.
29. 105+1.5 m.
30. 115√3/3+1.5 m.
31. c=√29, sin=5/c, cos=2/c, tan=5/2.
32. c=√45, sin=6/c, cos=3/c, tan=2.
33. c=√65, sin=7/c, cos=4/c, tan=7/4.
34. c=√89, sin=8/c, cos=5/c, tan=8/5.
35. c=√117, sin=9/c, cos=6/c, tan=3/2.
36. c=√149, sin=10/c, cos=7/c, tan=10/7.
37. c=√185, sin=11/c, cos=8/c, tan=11/8.
38. c=√225, sin=12/c, cos=9/c, tan=4/3.
39. Q=(3.5,0), M=(8,9), N=(6.5,12); OQ=3.5, PQ=7√5/2, QB=4.5, BM=9, QM=9√5/2, MC=3, MN=3√5/2.
40. Q=(4,0), M=(9,10), N=(7.5,13); OQ=4, PQ=8√5/2, QB=5, BM=10, QM=10√5/2, MC=3, MN=3√5/2.
41. Q=(4.5,0), M=(10,11), N=(8.5,14); OQ=4.5, PQ=9√5/2, QB=5.5, BM=11, QM=11√5/2, MC=3, MN=3√5/2.
42. Q=(5,0), M=(11,12), N=(9.5,15); OQ=5, PQ=10√5/2, QB=6, BM=12, QM=12√5/2, MC=3, MN=3√5/2.
43. Q=(5.5,0), M=(12,13), N=(10.5,16); OQ=5.5, PQ=11√5/2, QB=6.5, BM=13, QM=13√5/2, MC=3, MN=3√5/2.
44. Q=(6,0), M=(13,14), N=(11.5,17); OQ=6, PQ=12√5/2, QB=7, BM=14, QM=14√5/2, MC=3, MN=3√5/2.
45. Q=(6.5,0), M=(14,15), N=(12.5,18); OQ=6.5, PQ=13√5/2, QB=7.5, BM=15, QM=15√5/2, MC=3, MN=3√5/2.
46. Q=(7,0), M=(15,16), N=(13.5,19); OQ=7, PQ=14√5/2, QB=8, BM=16, QM=16√5/2, MC=3, MN=3√5/2.
47. sin2x=±2√120/121; cos2x=119/121.
48. sin2x=±4√117/121; cos2x=113/121.
49. sin2x=±6√112/121; cos2x=103/121.
50. sin2x=±8√105/121; cos2x=89/121.
51. sin2x=±10√96/121; cos2x=71/121.
52. sin2x=±12√85/121; cos2x=49/121.
53. sin2x=±14√72/121; cos2x=23/121.
54. sin2x=±16√57/121; cos2x=-7/121.
55. sin2x=±18√40/121; cos2x=-41/121.
56. sin2x=±20√21/121; cos2x=-79/121.
57. sin half=√(5/11), cos half=√(6/11); pada interval negatif hanya sin half berubah tanda (atau nol jika endpoint).
58. sin half=√(9/22), cos half=√(13/22); pada interval negatif hanya sin half berubah tanda (atau nol jika endpoint).
59. sin half=√(4/11), cos half=√(7/11); pada interval negatif hanya sin half berubah tanda (atau nol jika endpoint).
60. sin half=√(7/22), cos half=√(15/22); pada interval negatif hanya sin half berubah tanda (atau nol jika endpoint).
61. sin half=√(3/11), cos half=√(8/11); pada interval negatif hanya sin half berubah tanda (atau nol jika endpoint).
62. sin half=√(5/22), cos half=√(17/22); pada interval negatif hanya sin half berubah tanda (atau nol jika endpoint).
63. sin half=√(2/11), cos half=√(9/11); pada interval negatif hanya sin half berubah tanda (atau nol jika endpoint).
64. sin half=√(3/22), cos half=√(19/22); pada interval negatif hanya sin half berubah tanda (atau nol jika endpoint).
65. sin half=√(1/11), cos half=√(10/11); pada interval negatif hanya sin half berubah tanda (atau nol jika endpoint).
66. sin half=√(1/22), cos half=√(21/22); pada interval negatif hanya sin half berubah tanda (atau nol jika endpoint).
67. matrix [[0,−1],[1,0]]; x'=0·x+(−1)·y, y'=1·x+(0)·y.
68. (−2, 4); norm²=20.
69. (3, 5); norm²=34.
70. (−4, −3); norm²=25.
71. (2, 1); norm²=5.
72. (−4, 0); norm²=16.
73. (0, 2); norm²=4.
74. (−2, −2); norm²=8.
75. (1, −3); norm²=10.
76. (−1, 3); norm²=10.
77. (2, −4); norm²=20.
78. matrix [[(√2)/2,(−√2)/2],[(√2)/2,(√2)/2]]; x'=(√2)/2·x+((−√2)/2)·y, y'=(√2)/2·x+((√2)/2)·y.
79. (√2, 3√2); norm²=20.
80. (4√2, √2); norm²=34.
81. ((−7√2)/2, (√2)/2); norm²=25.
82. ((3√2)/2, (−√2)/2); norm²=5.
83. (−2√2, 2√2); norm²=16.
84. (√2, √2); norm²=4.
85. (−2√2, 0); norm²=8.
86. (−√2, −2√2); norm²=10.
87. (√2, 2√2); norm²=10.
88. (−√2, −3√2); norm²=20.
89. matrix [[(1)/2,(−√3)/2],[(√3)/2,(1)/2]]; x'=(1)/2·x+((−√3)/2)·y, y'=(√3)/2·x+((1)/2)·y.
90. (2−√3, 1+2√3); norm²=20.
91. ((5+3√3)/2, (−3+5√3)/2); norm²=34.
92. ((−3−4√3)/2, (4−3√3)/2); norm²=25.
93. ((1+2√3)/2, (−2+√3)/2); norm²=5.
94. (−2√3, 2); norm²=16.
95. (1, √3); norm²=4.
96. (−1−√3, 1−√3); norm²=8.
97. ((−3+√3)/2, (−1−3√3)/2); norm²=10.
98. ((3−√3)/2, (1+3√3)/2); norm²=10.
99. (−2+√3, −1−2√3); norm²=20.
100. matrix [[(√3)/2,(−1)/2],[(1)/2,(√3)/2]]; x'=(√3)/2·x+((−1)/2)·y, y'=(1)/2·x+((√3)/2)·y.
101. (−1+2√3, 2+√3); norm²=20.
102. ((3+5√3)/2, (5−3√3)/2); norm²=34.
103. ((−4−3√3)/2, (−3+4√3)/2); norm²=25.
104. ((2+√3)/2, (1−2√3)/2); norm²=5.
105. (−2, 2√3); norm²=16.
106. (√3, 1); norm²=4.
107. (−1−√3, −1+√3); norm²=8.
108. ((1−3√3)/2, (−3−√3)/2); norm²=10.
109. ((−1+3√3)/2, (3+√3)/2); norm²=10.
110. (1−2√3, −2−√3); norm²=20.
111. matrix [[(−√2)/2,(−√2)/2],[(√2)/2,(−√2)/2]]; x'=(−√2)/2·x+((−√2)/2)·y, y'=(√2)/2·x+((−√2)/2)·y.
112. (−3√2, √2); norm²=20.
113. (−√2, 4√2); norm²=34.
114. ((−√2)/2, (−7√2)/2); norm²=25.
115. ((√2)/2, (3√2)/2); norm²=5.
116. (−2√2, −2√2); norm²=16.
117. (−√2, √2); norm²=4.
118. (0, −2√2); norm²=8.
119. (2√2, −√2); norm²=10.
120. (−2√2, √2); norm²=10.
121. (3√2, −√2); norm²=20.
122. matrix [[0,1],[−1,0]]; x'=0·x+(1)·y, y'=−1·x+(0)·y.
123. (2, −4); norm²=20.
124. (−3, −5); norm²=34.
125. (4, 3); norm²=25.
126. (−2, −1); norm²=5.
127. (4, 0); norm²=16.
128. (0, −2); norm²=4.
129. (2, 2); norm²=8.
130. (−1, 3); norm²=10.
131. (1, −3); norm²=10.
132. (−2, 4); norm²=20.
133. matrix [[0,1],[−1,0]]; x'=0·x+(1)·y, y'=−1·x+(0)·y.
134. (2, −4); norm²=20.
135. (−3, −5); norm²=34.
136. (4, 3); norm²=25.
137. (−2, −1); norm²=5.
138. (4, 0); norm²=16.
139. (0, −2); norm²=4.
140. (2, 2); norm²=8.
141. (−1, 3); norm²=10.
142. (1, −3); norm²=10.
143. (−2, 4); norm²=20.
144. matrix [[(1)/2,(√3)/2],[(−√3)/2,(1)/2]]; x'=(1)/2·x+((√3)/2)·y, y'=(−√3)/2·x+((1)/2)·y.
145. (2+√3, 1−2√3); norm²=20.
146. ((5−3√3)/2, (−3−5√3)/2); norm²=34.
147. ((−3+4√3)/2, (4+3√3)/2); norm²=25.
148. ((1−2√3)/2, (−2−√3)/2); norm²=5.
149. (2√3, 2); norm²=16.
150. (1, −√3); norm²=4.
151. (−1+√3, 1+√3); norm²=8.
152. ((−3−√3)/2, (−1+3√3)/2); norm²=10.
153. ((3+√3)/2, (1−3√3)/2); norm²=10.
154. (−2−√3, −1+2√3); norm²=20.
155. matrix [[(√2)/2,(√2)/2],[(−√2)/2,(√2)/2]]; x'=(√2)/2·x+((√2)/2)·y, y'=(−√2)/2·x+((√2)/2)·y.
156. (3√2, −√2); norm²=20.
157. (√2, −4√2); norm²=34.
158. ((√2)/2, (7√2)/2); norm²=25.
159. ((−√2)/2, (−3√2)/2); norm²=5.
160. (2√2, 2√2); norm²=16.
161. (√2, −√2); norm²=4.
162. (0, 2√2); norm²=8.
163. (−2√2, √2); norm²=10.
164. (2√2, −√2); norm²=10.
165. (−3√2, √2); norm²=20.
166. matrix [[(−√2)/2,(√2)/2],[(−√2)/2,(−√2)/2]]; x'=(−√2)/2·x+((√2)/2)·y, y'=(−√2)/2·x+((−√2)/2)·y.
167. (−√2, −3√2); norm²=20.
168. (−4√2, −√2); norm²=34.
169. ((7√2)/2, (−√2)/2); norm²=25.
170. ((−3√2)/2, (√2)/2); norm²=5.
171. (2√2, −2√2); norm²=16.
172. (−√2, −√2); norm²=4.
173. (2√2, 0); norm²=8.
174. (√2, 2√2); norm²=10.
175. (−√2, −2√2); norm²=10.
176. (√2, 3√2); norm²=20.
177. sin=(√6−√2)/4, cos=(√6+√2)/4.
178. sin=(√6+√2)/4, cos=(√6−√2)/4.
179. sin=(√6+√2)/4, cos=(√2−√6)/4.
180. Reference π/12 QII: sin=(√6−√2)/4, cos=−(√6+√2)/4.
181. sin=−(√6−√2)/4, cos=(√6+√2)/4.
182. Reference 5π/12 QIII: sin=−(√6+√2)/4, cos=−(√6−√2)/4.
183. Reference π/12 QIV: sin=−(√6−√2)/4, cos=(√6+√2)/4.
184. d²(U0,U_{A+B})=2−2cos(A+B). Rotate axes by A, coordinates (cosA,−sinA),(cosB,sinB); d²=2−2cosAcosB+2sinAsinB; equate.
185. sin(A+B)=cos(A+B−π/2); cos(B−π/2)=sinB, sin(B−π/2)=−cosB; expand.
186. Ganti B→−B, cos even/sin odd; sinAcosB−cosAsinB, cosAcosB+sinAsinB.
187. Set A=B=x pada sum identities.
188. Tambah/kurang cos2x=cos²−sin² dan identitas cos²+sin²=1; bagi2.
189. Tidak, cosx=±√0.51; sin2x=±1.4√0.51, cos2x=0.02 unik.
190. sin half negative untuk x negative dalam interval −π/2..0; cos/sin sign arbitrary domain ditentukan oleh x/2, x dan x+2π punya cos sama tapi half angles differ π.
191. sin(2x+x)=(2sc)c+(c²−s²)s=3s(1−s²)−s³.
192. sin(2·2x)=2sin2xcos2x, pakai double angle.
193. sin(4x+x)=4sc(c²−s²)c+(c⁴−6s²c²+s⁴)s=5sc⁴−10s³c²+s⁵; substitute c²=1−s².
194. (cos(−2x)−cos8x)/2=(cos2x−cos8x)/2.
195. (sin11x+sin(−3x))/2=(sin11x−sin3x)/2.
196. (cos11x+cos(−5x))/2=(cos11x+cos5x)/2.
197. Perluas sum/diff cos dan sin. Kurangi pasangan cos untuk sin·sin; jumlah cos untuk cos·cos; jumlah sin untuk sin·cos; bagi2.
198. Maximum K pada θ=π/4, karena sin2θ≤1 dan equality at 2θ=π/2.
199. d=8sin2θ≤8, pada θ=45° dalam domain acute.
200. x≠π/2+kπ, T=π; any period must map tan0=0 to zero so multiple π.
201. 1/tan x perlu sin≠0 sekaligus cos≠0; cos/sin standard hanya sin≠0, termasuk cot(π/2)=0.
202. Bagi sin²+cos²=1 dengan cos² atau sin² pada domain respective.
203. Setiap branch strictly increasing, periodπ, vertical asymptotes ujung; tan0=0, tanda di branch mengikuti x−kπ.
204. Branch decreasing, asymptotes kπ, zeros π/2+kπ; reciprocal literal mempunyai holes at zeros karena tan undefined.
205. Sec asymptote cos zeros; csc asymptote sin zeros; range (−∞,−1]∪[1,∞). Sec even,csc odd.
206. Direction (1,m), tan angle =m; titik absolute ratio y/x mungkin tidak sama bila c≠0.
207. OQ=pt; PQ=p√(1+t²); QB=W−pt; BM=W/t−p=m; QM=m√(1+t²); MC=H−m; MN=(H−m)√(1+t²). W/(H+p)<t<min(W/p,2W/(H+p)).
208. t=s/√(1−s²); OQ=ps/√(1−s²), PQ=p/√(1−s²), QB=W−OQ, BM=W√(1−s²)/s−p, QM=W/s−p/√(1−s²), syarat sequence sebelumnya.
209. t=1/√3; Qx=7/√3,m=8√3−7,Nx=16−19/√3. OQ=7/√3, PQ=14/√3, QB=8−7/√3, BM=m, QM=2m/√3, MC=19−8√3, MN=2(19−8√3)/√3.
210. (−7,6).
211. diag(−2,−2), diag(3,−4).
212. Rφ=[[cφ,−sφ],[sφ,cφ]] analog ψ; row-column product identities memberi Rφ+ψ.
213. Expand (cx−sy)²+(sx+cy)²=(c²+s²)(x²+y²)=x²+y².
214. Jika addition diperlukan untuk menetapkan matriks, memakai matriks saat membuktikan addition melingkar; proof dua axes independen.
215. u=(1,3)→(3,−1)→(5,−2).
216. Denominator1−tan A tan B=0 ⇒ cos(A+B)=0, tan undefined; juga jika cos A/B=0 formula tidak dapat dibentuk.
217. 40√3/3+1.6. Jika measured angle antara rays basis dan top, perlu depression/horizontal info.
218. Tan3π/4=−1; gunakan sin/cos langsung, bukan tangent addition quotient.

## 9. Evaluasi mandiri

Target 20/25. Periksa domain dan tanda; buktikan identitas, jangan sekadar tulis ekspresi akhir; gambar rotasi/graph memakai skala dan axis.

1. tan π/6, cot π/6, sec π/6, csc π/6.
2. tan π/2, cot π/2 standard, sec π/2, csc π/2.
3. Ray through (−4,3), tan and cot.
4. tan θ=−2, give all sin and cos possibilities.
5. Domain tan and min period.
6. Domain sec/csc and range.
7. Proof 1+tan²x=sec²x.
8. Angle from horizontal π/3, adjacent 50, eye height1.7. Tower height?
9. Biliar W=8,H=12,p=7,t=1/2. Hit M,N?
10. For billiards t too large so pt≥W, expected Q bottom?
11. cos(A+B) identity and sin(A+B) identity.
12. Compute sin(π/12),cos(π/12).
13. Compute sin(−π/12).
14. sin x=4/5 and x QII. sin2x,cos2x?
15. If cos x=3/5, x∈[0,π/2], exact sin(x/2),cos(x/2)?
16. Same cos x=3/5, x∈[−π/2,0], signs and roots?
17. sin3x in terms s=sin x.
18. Product-to-sum sin(2x)cos(5x).
19. Maximum 2Ksinθcosθ on [0,π/2], K>0.
20. Rotation matrix π/4.
21. Rotation π/2 of (−2,5).
22. Rotation −π/3 of (2,0).
23. Matrix [[3,−1],[2,4]] times column (2,−3).
24. Mixed dilation (x,y)→(2x,−3y), matrix and isometry?
25. Show Rφ Rψ=Rφ+ψ without assuming entry multiplication commutes for arbitrary matrices.

## 10. Pembahasan evaluasi dan audit

1. √3/3,√3,2√3/3,2.
2. Undefined,0,undefined,1.
3. −3/4,−4/3.
4. cos=ε/√5, sin=−2ε/√5, ε=±1.
5. x≠π/2+kπ; π.
6. sec excludes cos0, csc excludes sin0; both (−∞,−1]∪[1,∞).
7. Divide sin²+cos²=1 by cos² when cos nonzero.
8. 50√3+1.7.
9. M=(8,9), N=(13/2,12).
10. No, ray hits wall right or corner first; formulas for specified order no longer applicable.
11. cosAcosB−sinAsinB; sinAcosB+cosAsinB.
12. (√6−√2)/4,(√6+√2)/4.
13. −(√6−√2)/4.
14. −24/25,−7/25.
15. √(1/5),√(4/5), both positive.
16. sin half −√(1/5), cos half +√(4/5).
17. 3s−4s³.
18. (sin7x−sin3x)/2.
19. K at θ=π/4.
20. [[√2/2,−√2/2],[√2/2,√2/2]].
21. (−5,−2).
22. (1,−√3).
23. (9,−8).
24. diag(2,−3), not isometry because norms generally change.
25. Apply addition identities to four entries (or action on polar θ→θ+ψ+φ); for same origin rotations commute, not general matrices.

**Audit:** seluruh R1 §§11.4–11.6 hlm.266–280 dan keluarga akhir telah dicakup: tan/cot/sec/csc domain, table all signed multiples, graph branches, slope, tan-known sign pairs, model height/distance/balloon and billiards 7 distances plus general t and sin with feasibility; sum/difference proof two axes, double/half/multiple-angle sign and SC formulas, exact π/12 multiples, all product-to-sum, bounded optimization, matrix coordinate proof via polar, all 10 rotations ×10 new points plus dilation and matrix composition. P270 cot reciprocal domain and p276 missing quadrant clarified; Fig.11-28 p271 and p280 exercised visually.

All source families covered with original examples. Next Bab 11.2 analytic geometry; R1 chapter 11 coverage fully complete.
