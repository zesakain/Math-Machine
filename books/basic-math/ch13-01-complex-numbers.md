# Bab 13.1 — Bilangan kompleks, konjugat, modulus dan akar polar

**Sumber:** R1 Bab 15 §§1–2 hlm.375–382 sampai Bab16, semua keluarga latihan. Tujuan: memperluas real secara konsisten, membuktikan aturan kompleks dari pasangan real, memahami rotasi/polar, dan memperoleh tepat n akar nonzero tanpa menganggap setiap polynomial otomatis punya akar (teorema fundamental aljabar lebih lanjut).

## 1. Mengapa memperluas bilangan real?

| Istilah | Etimologi | Definisi |
|---|---|---|
| Kompleks | Latin *complexus*, terjalin/terlipat bersama. | Pasangan real (x,y) dengan operasi khusus, ditulis x+iy. |
| Imajiner | Latin *imaginari*, membayangkan. | Nama historis bagi satuan i dengan i²=−1 dan bagian koefisiennya; bukan berarti tidak bermakna matematis. |
| Konjugat | Latin *conjugare*, memasangkan. | \(\bar z=x-iy\) untuk z=x+iy. |
| Modulus | Latin *modulus*, ukuran kecil. | \(|z|=\sqrt{x^2+y^2}\), jarak ke origin. |
| Argumen | Latin *argumentum*, penjelasan/tanda bukti. | Sudut radial θ modulo2π untuk z≠0. |
| Bentuk polar | Akar *polus*, poros. | z=r(cosθ+i sinθ), r=|z|≥0. |
| Akar kesatuan | *Root of unity*. | Bilangan w dengan w^n=1 untuk n positive integer. |

Dalam real, square x²≥0, jadi x²=−1 tak mempunyai solusi. Pertanyaan: dapatkah membuat sistem bilangan baru yang memuat real, mempertahankan aturan arithmetic, tetapi mempunyai i²=−1? R1 menyatakan keberadaan sistem dan aksioma, menunjukkan pair model lalu mengasumsikan properties. Kita ambil **definisi konstruktif**: C=R² sebagai set, dengan addition dan product:
$$(x,y)+(u,v)=(x+u,y+v),\quad (x,y)(u,v)=(xu-yv,xv+yu).$$
Embed real a→(a,0); 0=(0,0),1=(1,0),i=(0,1). Maka i²=(−1,0)=−1. Every z=(x,y) can write z=(x,0)+(y,0)(0,1)=x+iy. Representation unique karena pasangan coordinates unique. Equality z=w iff x=u,y=v. Tidak menafsirkan i sebagai real value atau koordinat y sebagai bilangan imajiner sendiri: y adalah real coefficient, term iy pure imaginary. Real axis y=0; imaginary axis x=0.
   
Addition closure/comm/assoc dari real componentwise; additive identity0 dan inverse (−x,−y). Product closure karena semua komponen real. Product commutative: xu−yv=ux−vy; xv+yu=uy+vx. Multiplicative identity (1,0)z=z, zero times z=0, product real × real cocok. Distribusi langsung:
\((x,y)((u,v)+(a,b))=(x(u+a)-y(v+b),x(v+b)+y(u+a))\)
sama dengan jumlah dua product setelah expand. Associativity: untuk z=(x,y),w=(u,v),h=(a,b),
\[
(zw)h=( (xu-yv)a-(xv+yu)b,\ (xu-yv)b+(xv+yu)a).
\]
z(wh)=(x(ua−vb)−y(ub+va),x(ub+va)+y(ua−vb)); expand masing-masing:
real xua−yva−xvb−yub, imaginary xub−yvb+xva+yua; kedua sisi sama karena arithmetic real. Ini memverifikasi aturan tanpa menganggap aksioma yang akan dibuktikan. 
   
Dengan i²=−1, product symbolic biasa:
\((x+iy)(u+iv)=(xu-yv)+i(xv+yu)\). Example (3−2i)(−1+4i)=−3+12i+2i−8i²=5+14i. i³=−i,i⁴=1, powers repeat modulo4; i^0=1, i^{-1}=−i (product1), i^k untuk negative reduce modulo4. 
Solve z²=−1: z=x+iy ⇒real x²−y²=−1, imaginary2xy=0. If y=0 then x²=−1 impossible; if x=0, −y²=−1 gives y=±1. Jadi i dan −i precisely. Notation √−1 ambiguous if not selecting branch; we choose i as specified positive imaginary unit. 
   
![Complex plane and conjugation](assets/complex-plane.svg)

## 2. Konjugat, bagian real/imajiner, modulus, inverse

\(\bar z=x-iy\) reflection in real axis, \(\overline{\bar z}=z\). Product \(z\bar z=x^2+y^2\), a nonnegative real; zero iff x=y=0. 
$$\operatorname{Re}z=\frac{z+\bar z}{2}=x,\qquad
\operatorname{Im}z=\frac{z-\bar z}{2i}=y.$$
**R1 p378** prints \(z-\bar z=2y=2\operatorname{Im}z\); missing i, verified visual. Correct z−barz=2iy. For z=3+4i, difference8i, Im=4. Use factor2i, not divide by2 alone. 
   
Theorem conjugate:
- \(\overline{z+w}=\bar z+\bar w\) by changing sign sum imaginary coordinates.
- \(\overline{zw}=\bar z\bar w\): left real xu−yv, imaginary−(xv+yu); right product (x−iy)(u−iv) gives same.
- double conjugate z. 
Thus conjugation preserves addition/product and fixes real coefficients, maps i↔−i.
   
For z≠0, x²+y²>0; inverse
$$z^{-1}=\frac{\bar z}{x^2+y^2}=\frac{\bar z}{|z|^2}.$$
Product z z^{-1}=1, both directions from commutativity. Unique: if wz=1 and vz=1, w=w(zv)=(wz)v=v. If z=0 no inverse; multiplication by0 always0. Division by nonzero w: z/w=z\bar w/|w|². Example 1/(2−3i)=(2+3i)/13. Example (3+2i)/(1−4i) multiply conjugate (1+4i):
numerator (3+2i)(1+4i)=3−8+14i=−5+14i, denominator17, answer−5/17+14i/17. Verify multiply back original. Example i denominator: (2−i)/i=(2−i)(−i)=−1−2i (no division by0). 
   
No zero divisors: zw=0 and z≠0 ⇒multiply z^{-1}, w=0. Hence polynomial factor theorem and distinct root bound from Bab12.1 A transfer to coefficients in C, because proof used algebra laws and nonzero factors, not real order. Quadratic formula valid algebraically over C when roots of discriminant exist; negative real Δ gives ±i√|Δ|. Example x²−2x+5=(x−1)²+4=0 ⇒x=1±2i.
   
Modulus \(|z|=\sqrt{x²+y²}\). \(|\bar z|=|z|\), \(|−z|=|z|\), real z agrees absolute value. Distance d(z,w)=|z−w|. \(|zw|²=zw\overline{zw}=zw\bar z\bar w=(z\bar z)(w\bar w)=|z|²|w|²\), both nonnegative ⇒|zw|=|z||w|. If w≠0, |1/w|=1/|w|, |z/w|=|z|/|w|. Hence \(|z/\bar z|=1\) when z≠0 (exercise p379), since |\bar z|=|z|. 
   
Triangle inequality \(|z+w|\le |z|+|w|\): in pair model sum parallelogram and Euclidean triangle inequality. Algebraically expand |z+w|²=(x+u)²+(y+v)²=|z|²+|w|²+2(xu+yv). Dot product bound xu+yv≤|z||w| (proved 9.2 A via projection, includes zero). Thus ≤(|z|+|w|)², roots nonnegative preserve inequality. Reverse triangle \(\big||z|-|w|\big|\le|z-w|\): z=(z−w)+w gives |z|−|w|≤|z−w| and exchange z,w. Also \( \operatorname{Im}z\le |\operatorname{Im}z|\le|z|\) as source p379 last exercise; y≤|y| and y²≤x²+y², same for Re. Do not compare complex numbers using >/< natural real order; imaginary coefficients and modulus are real. A field order compatible with multiplication can't have i²=−1 because square of nonzero ordered element positive, contradiction with −1<0. Complex plane is not ordered like real line. 
   
## 3. Bentuk polar dan notasi Euler sebagai definisi

For z≠0, r=|z|>0, normalized z/r has modulus1 and coordinates (x/r,y/r). From unit circle, exists θ∈R with cosθ=x/r and sinθ=y/r. Thus z=r(cosθ+i sinθ), θ unique modulo2π; principal arg can be [0,2π) or (−π,π] depending convention (here [0,2π)). z=0 special: r=0, any θ gives0, no uniquely defined argument, cannot normalize 0/r. Source p380 division by r must state r≠0.
   
Example z=−2+2√3 i, r=4, cos=−1/2,sin=√3/2 ⇒θ=2π/3. z=−3−3i, r=3√2,θ=5π/4. z=−5 real, r5,θπ; z=−2i, r2,θ3π/2. Conjugate flips θ→−θ; negative z addsπ, |same|. Mixed stretch not same complex multiplication except uniform rotation/scale. 
   
Define symbol \(e^{i\theta}:=\cos\theta+i\sin\theta\) as **definition for purely imaginary exponent** in R1, not yet deriving general complex exponential from Taylor series or analytic calculus. This notation appropriate because multiplication works:
\[
e^{i\theta}e^{i\phi}=(\cos\theta+i\sin\theta)(\cos\phi+i\sin\phi)
=\cos(\theta+\phi)+i\sin(\theta+\phi)=e^{i(\theta+\phi)}.
\]
Uses trig sum formulas from 11.1 B. Thus \(e^{i0}=1, e^{i\pi}=-1, e^{2\pi i}=1\). The identity often written \(e^{i\pi}+1=0\) follows. No need invoke complex logarithm (multi-valued phase) or general a^{complex} now. \(\overline{e^{i\theta}}=e^{-i\theta}=(e^{i\theta})^{-1}\). 
   
If z=r e^{iθ}, w=s e^{iφ}, then zw=rs e^{i(θ+φ)}: multiply lengths and add angles modulo2π. If w≠0, z/w=(r/s)e^{i(θ−φ)}. Multiplication by fixed complex c=s e^{iφ} rotates every point around origin by φ and scales by s (if c=0, collapse to origin); proof from polar identity. Multiplication by i rotates +π/2: i(x+iy)=−y+ix. Example (2e^{iπ/3})(3e^{iπ/6})=6e^{iπ/2}=6i.
   
Powers: by repeated product, De Moivre identity \((r e^{iθ})^n=r^n e^{inθ}\) for n positive integer, valid n=0 when z≠0 (zero to zero exponent convention separately), negative n when z≠0 via inverse. Formula real/imag parts:
$$\cos\theta=\frac{e^{i\theta}+e^{-i\theta}}2,\quad \sin\theta=\frac{e^{i\theta}-e^{-i\theta}}{2i}.$$
Prove by adding/subtracting two definitions. Notice factor i again.

![Polar product rotates and scales](assets/complex-polar-product.svg)

## 4. Exactly n distinct nth roots

For z≠0, write z=r e^{iθ},r>0. Seek w=ρe^{iφ},ρ>0. w^n=z iff 
\(ρ^n=r\) (modulus) and \(e^{inφ}=e^{iθ}\) (unit circle point equality). Unique positive radius ρ=r^{1/n}. Angle congruence nφ=θ+2kπ, k any integer.
$$\boxed{w_k=r^{1/n}e^{i(\theta+2k\pi)/n},\quad k=0,\dots,n-1.}$$
Proof existence direct substitution yields w_k^n=r e^{iθ}e^{2kπi}=z. Distinct for k,l in range with k≠l: angle difference2π(k−l)/n not multiple2π since 0<|k−l|<n. All other integer k differ by multiples of n, yield same points; thus precisely n. Alternative root bound degree n of f(w)=w^n−z over C guarantees no others, after n distinct shown. For z=0, w^n=0 ⇒|w|^n=0 ⇒w=0, only one distinct root (multiplicity n). n positive, not n=0. 
   
Square roots z example z=−12+16i, r=20, angle with cos−3/5,sin4/5; roots ±√20 e^{iθ/2}. In rectangular form half-angle cos positive, sin positive because θ∈QII and θ/2∈QI. cos half=√((1−3/5)/2)=1/√5, sin half=√((1+3/5)/2)=2/√5; roots ±(2+4i). Verify (2+4i)²=−12+16i. z=4e^{iπ/2}, n=2: roots 2e^{iπ/4}=√2+√2 i and 2e^{i5π/4}=−√2−√2 i. Exactly two distinct for any z≠0, not two branches simultaneously returned by a single-valued principal square root unless defined as solution set. 
   
Cube roots of \(8e^{i\pi/3}\): radius2, angles π/9,7π/9,13π/9. Fourth roots of −16: r16, θπ, fourth roots radius2, angles π/4,3π/4,5π/4,7π/4. 
   
Roots of unity z=1, radius1, θ=0. w_k=e^{2πik/n}; vertices regular n-gon if n≥3, n=2 antipodal, n=1 only1. n=2: 1,−1. n=3:1,−1/2+i√3/2,−1/2−i√3/2. n=4:1,i,−1,−i. n=5:1 and directions2π/5,4π/5,6π/5,8π/5 (exact polar acceptable). All n roots same modulus1, equally spaced angle2π/n. For any n, multiply two roots unity gives another (angles add modulo n); inverse equals conjugate. 
   
![Roots of unity n=2,3,4,5](assets/roots-unity.svg)

## 5. Latihan bertingkat

1. For z=-7 + (-2)i,w=-3 + (3)i, find sum,difference,product.
2. For z=-6 + (-1)i,w=-2 + (2)i, find sum,difference,product.
3. For z=-5 + (0)i,w=-1 + (1)i, find sum,difference,product.
4. For z=-4 + (1)i,w=0 + (0)i, find sum,difference,product.
5. For z=-3 + (2)i,w=1 + (-1)i, find sum,difference,product.
6. For z=-2 + (-2)i,w=2 + (-2)i, find sum,difference,product.
7. For z=-1 + (-1)i,w=3 + (3)i, find sum,difference,product.
8. For z=0 + (0)i,w=-3 + (2)i, find sum,difference,product.
9. For z=1 + (1)i,w=-2 + (1)i, find sum,difference,product.
10. For z=2 + (2)i,w=-1 + (0)i, find sum,difference,product.
11. For z=3 + (-2)i,w=0 + (-1)i, find sum,difference,product.
12. For z=4 + (-1)i,w=1 + (-2)i, find sum,difference,product.
13. For z=5 + (0)i,w=2 + (3)i, find sum,difference,product.
14. For z=6 + (1)i,w=3 + (2)i, find sum,difference,product.
15. For z=7 + (2)i,w=-3 + (1)i, find sum,difference,product.
16. For z=8 + (-2)i,w=-2 + (0)i, find sum,difference,product.
17. Divide z=-6 + (-2)i by w=1 + (-3)i; inverse w.
18. Divide z=-5 + (-1)i by w=2 + (-2)i; inverse w.
19. Divide z=-4 + (0)i by w=3 + (-1)i; inverse w.
20. Divide z=-3 + (1)i by w=4 + (0)i; inverse w.
21. Divide z=-2 + (2)i by w=1 + (1)i; inverse w.
22. Divide z=-1 + (-2)i by w=2 + (2)i; inverse w.
23. Divide z=0 + (-1)i by w=3 + (3)i; inverse w.
24. Divide z=1 + (0)i by w=4 + (-3)i; inverse w.
25. Divide z=2 + (1)i by w=1 + (-2)i; inverse w.
26. Divide z=3 + (2)i by w=2 + (-1)i; inverse w.
27. Divide z=4 + (-2)i by w=3 + (0)i; inverse w.
28. Divide z=5 + (-1)i by w=4 + (1)i; inverse w.
29. Divide z=6 + (0)i by w=1 + (2)i; inverse w.
30. Divide z=7 + (1)i by w=2 + (3)i; inverse w.
31. Divide z=8 + (2)i by w=3 + (-3)i; inverse w.
32. Divide z=9 + (-2)i by w=4 + (-2)i; inverse w.
33. Divide z=10 + (-1)i by w=1 + (-1)i; inverse w.
34. Divide z=11 + (0)i by w=2 + (0)i; inverse w.
35. z=-6 + (-3)i; conjugate, Re, Im, mod, zbarz.
36. z=-5 + (-2)i; conjugate, Re, Im, mod, zbarz.
37. z=-4 + (-1)i; conjugate, Re, Im, mod, zbarz.
38. z=-3 + (0)i; conjugate, Re, Im, mod, zbarz.
39. z=-2 + (1)i; conjugate, Re, Im, mod, zbarz.
40. z=-1 + (2)i; conjugate, Re, Im, mod, zbarz.
41. z=0 + (3)i; conjugate, Re, Im, mod, zbarz.
42. z=1 + (-3)i; conjugate, Re, Im, mod, zbarz.
43. z=2 + (-2)i; conjugate, Re, Im, mod, zbarz.
44. z=3 + (-1)i; conjugate, Re, Im, mod, zbarz.
45. z=4 + (0)i; conjugate, Re, Im, mod, zbarz.
46. z=5 + (1)i; conjugate, Re, Im, mod, zbarz.
47. Simplify i^-101.
48. Simplify i^-12.
49. Simplify i^-7.
50. Simplify i^-4.
51. Simplify i^-1.
52. Simplify i^0.
53. Simplify i^1.
54. Simplify i^2.
55. Simplify i^3.
56. Simplify i^4.
57. Simplify i^5.
58. Simplify i^17.
59. Simplify i^28.
60. Simplify i^63.
61. Simplify i^80.
62. Simplify i^103.
63. Find both square roots of z=7 + (24)i.
64. Find both square roots of z=5 + (12)i.
65. Find both square roots of z=3 + (4)i.
66. Find both square roots of z=1 + (0)i.
67. Find both square roots of z=-1 + (0)i.
68. Find both square roots of z=-3 + (4)i.
69. Find both square roots of z=-5 + (-12)i.
70. Find both square roots of z=5 + (-12)i.
71. Find both square roots of z=15 + (-8)i.
72. Find both square roots of z=25 + (0)i.
73. Polar form of 2+2i.
74. Polar form of −3+3i.
75. Polar form of −4−4i.
76. Polar form of 5−5i.
77. Polar form of 3+3√3 i.
78. Polar form of −2+2√3 i.
79. Polar form of −1−√3 i.
80. Polar form of 4−4√3 i.
81. Polar form of 7.
82. Polar form of −8.
83. Polar form of 6i.
84. Polar form of −9i.
85. Rectangular form and plot 2e^{iπ/6}.
86. Rectangular form and plot 4e^{iπ/3}.
87. Rectangular form and plot 3e^{iπ/4}.
88. Rectangular form and plot e^{3πi}.
89. Rectangular form and plot 5e^{−iπ/2}.
90. Rectangular form and plot 2e^{−iπ/3}.
91. Rectangular form and plot e^{−5πi/4}.
92. Rectangular form and plot 3e^{2πi/3}.
93. Rectangular form and plot e^{−iπ}.
94. Rectangular form and plot 2 e^{−iπ/6}.
95. Find all 2th roots of z=4e^{i-3π/6}.
96. Find all 3th roots of z=27e^{i-2π/6}.
97. Find all 4th roots of z=256e^{i-1π/6}.
98. Find all 5th roots of z=32e^{i0π/6}.
99. Find all 2th roots of z=9e^{i1π/6}.
100. Find all 3th roots of z=64e^{i2π/6}.
101. Find all 4th roots of z=16e^{i3π/6}.
102. Find all 5th roots of z=243e^{i-3π/6}.
103. Find all 2th roots of z=16e^{i-2π/6}.
104. Find all 3th roots of z=8e^{i-1π/6}.
105. Find all 4th roots of z=81e^{i0π/6}.
106. Find all 5th roots of z=1024e^{i1π/6}.
107. Plot all nth roots unity n=2, give polar list.
108. Plot all nth roots unity n=3, give polar list.
109. Plot all nth roots unity n=4, give polar list.
110. Plot all nth roots unity n=5, give polar list.
111. Plot all nth roots unity n=6, give polar list.
112. Plot all nth roots unity n=7, give polar list.
113. Plot all nth roots unity n=8, give polar list.
114. Plot all nth roots unity n=9, give polar list.
115. Expand (2+πi)(π−3i).
116. Expand (2√2 i)(π−4i).
117. Expand (i+2)(i−3)(i+4).
118. Compute (1−2i)πi.
119. Compute (2+i)/i.
120. Prove addition and multiplication commutative in pair model.
121. Prove multiplication associative.
122. Prove only ±i square to −1.
123. Prove conjugate sum/product/double identities.
124. Correct z−barz=2Im(z)?
125. Prove inverse exists unique for z≠0.
126. Show no zero divisors.
127. Proof |zw|=|z||w|.
128. Proof triangle inequality.
129. Proof Im(z)≤|Im(z)|≤|z|.
130. |z/barz| for z≠0?
131. Why arg(0) not unique?
132. Prove complex product polar angle adds.
133. Derive cosθ and sinθ in e^{±iθ}.
134. Prove exactly n distinct nth roots of z≠0.
135. How many distinct nth roots of zero for n≥1?
136. Why general polynomial root bound transfers to C?
137. Solve z²−6z+13=0.
138. If z=2e^{iπ/4},w=3e^{iπ/6}, product and quotient.
139. What is i multiplication geometrically?
140. Why e^{iθ} definition not proof of analytic exp series?
141. How roots unity combine under multiplication and inverse?

## 6. Pembahasan latihan

1. Sum -10 + (1)i; diff -4 + (-5)i; prod 27 + (-15)i.
2. Sum -8 + (1)i; diff -4 + (-3)i; prod 14 + (-10)i.
3. Sum -6 + (1)i; diff -4 + (-1)i; prod 5 + (-5)i.
4. Sum -4 + (1)i; diff -4 + (1)i; prod 0 + (0)i.
5. Sum -2 + (1)i; diff -4 + (3)i; prod -1 + (5)i.
6. Sum 0 + (-4)i; diff -4 + (0)i; prod -8 + (0)i.
7. Sum 2 + (2)i; diff -4 + (-4)i; prod 0 + (-6)i.
8. Sum -3 + (2)i; diff 3 + (-2)i; prod 0 + (0)i.
9. Sum -1 + (2)i; diff 3 + (0)i; prod -3 + (-1)i.
10. Sum 1 + (2)i; diff 3 + (2)i; prod -2 + (-2)i.
11. Sum 3 + (-3)i; diff 3 + (-1)i; prod -2 + (-3)i.
12. Sum 5 + (-3)i; diff 3 + (1)i; prod 2 + (-9)i.
13. Sum 7 + (3)i; diff 3 + (-3)i; prod 10 + (15)i.
14. Sum 9 + (3)i; diff 3 + (-1)i; prod 16 + (15)i.
15. Sum 4 + (3)i; diff 10 + (1)i; prod -23 + (1)i.
16. Sum 6 + (-2)i; diff 10 + (-2)i; prod -16 + (4)i.
17. z/w=0 + (-2)i; inverse 1/10 + (3/10)i; denom 10.
18. z/w=-1 + (-3/2)i; inverse 1/4 + (1/4)i; denom 8.
19. z/w=-6/5 + (-2/5)i; inverse 3/10 + (1/10)i; denom 10.
20. z/w=-3/4 + (1/4)i; inverse 1/4 + (0)i; denom 16.
21. z/w=0 + (2)i; inverse 1/2 + (-1/2)i; denom 2.
22. z/w=-3/4 + (-1/4)i; inverse 1/4 + (-1/4)i; denom 8.
23. z/w=-1/6 + (-1/6)i; inverse 1/6 + (-1/6)i; denom 18.
24. z/w=4/25 + (3/25)i; inverse 4/25 + (3/25)i; denom 25.
25. z/w=0 + (1)i; inverse 1/5 + (2/5)i; denom 5.
26. z/w=4/5 + (7/5)i; inverse 2/5 + (1/5)i; denom 5.
27. z/w=4/3 + (-2/3)i; inverse 1/3 + (0)i; denom 9.
28. z/w=19/17 + (-9/17)i; inverse 4/17 + (-1/17)i; denom 17.
29. z/w=6/5 + (-12/5)i; inverse 1/5 + (-2/5)i; denom 5.
30. z/w=17/13 + (-19/13)i; inverse 2/13 + (-3/13)i; denom 13.
31. z/w=1 + (5/3)i; inverse 1/6 + (1/6)i; denom 18.
32. z/w=2 + (1/2)i; inverse 1/5 + (1/10)i; denom 20.
33. z/w=11/2 + (9/2)i; inverse 1/2 + (1/2)i; denom 2.
34. z/w=11/2 + (0)i; inverse 1/2 + (0)i; denom 4.
35. bar z=-6 + (3)i, Re=-6, Im=-3, |z|=√45, zbarz=45.
36. bar z=-5 + (2)i, Re=-5, Im=-2, |z|=√29, zbarz=29.
37. bar z=-4 + (1)i, Re=-4, Im=-1, |z|=√17, zbarz=17.
38. bar z=-3 + (0)i, Re=-3, Im=0, |z|=√9, zbarz=9.
39. bar z=-2 + (-1)i, Re=-2, Im=1, |z|=√5, zbarz=5.
40. bar z=-1 + (-2)i, Re=-1, Im=2, |z|=√5, zbarz=5.
41. bar z=0 + (-3)i, Re=0, Im=3, |z|=√9, zbarz=9.
42. bar z=1 + (3)i, Re=1, Im=-3, |z|=√10, zbarz=10.
43. bar z=2 + (2)i, Re=2, Im=-2, |z|=√8, zbarz=8.
44. bar z=3 + (1)i, Re=3, Im=-1, |z|=√10, zbarz=10.
45. bar z=4 + (0)i, Re=4, Im=0, |z|=√16, zbarz=16.
46. bar z=5 + (-1)i, Re=5, Im=1, |z|=√26, zbarz=26.
47. −i
48. 1
49. i
50. 1
51. −i
52. 1
53. i
54. −1
55. −i
56. 1
57. i
58. i
59. 1
60. −i
61. 1
62. −i
63. ±(-4 + (-3)i), verify squares.
64. ±(-3 + (-2)i), verify squares.
65. ±(-2 + (-1)i), verify squares.
66. ±(-1 + (0)i), verify squares.
67. ±(0 + (1)i), verify squares.
68. ±(1 + (2)i), verify squares.
69. ±(2 + (-3)i), verify squares.
70. ±(3 + (-2)i), verify squares.
71. ±(4 + (-1)i), verify squares.
72. ±(5 + (0)i), verify squares.
73. (r,θ)=(2√2, π/4), z=r e^{iθ}.
74. (r,θ)=(3√2,3π/4), z=r e^{iθ}.
75. (r,θ)=(4√2,5π/4), z=r e^{iθ}.
76. (r,θ)=(5√2,7π/4), z=r e^{iθ}.
77. (r,θ)=(6,π/3), z=r e^{iθ}.
78. (r,θ)=(4,2π/3), z=r e^{iθ}.
79. (r,θ)=(2,4π/3), z=r e^{iθ}.
80. (r,θ)=(8,5π/3), z=r e^{iθ}.
81. (r,θ)=(7,0), z=r e^{iθ}.
82. (r,θ)=(8,π), z=r e^{iθ}.
83. (r,θ)=(6,π/2), z=r e^{iθ}.
84. (r,θ)=(9,3π/2), z=r e^{iθ}.
85. √3+i
86. 2+2√3 i
87. 3√2/2+3√2 i/2
88. −1
89. −5i
90. 1−√3 i
91. −√2/2+√2 i/2
92. −3/2+3√3 i/2
93. −1
94. √3−i
95. w_k=2 e^{i((-3π/6+2kπ)/2)}, k=0,...,1; distinct by phase.
96. w_k=3 e^{i((-2π/6+2kπ)/3)}, k=0,...,2; distinct by phase.
97. w_k=4 e^{i((-1π/6+2kπ)/4)}, k=0,...,3; distinct by phase.
98. w_k=2 e^{i((0π/6+2kπ)/5)}, k=0,...,4; distinct by phase.
99. w_k=3 e^{i((1π/6+2kπ)/2)}, k=0,...,1; distinct by phase.
100. w_k=4 e^{i((2π/6+2kπ)/3)}, k=0,...,2; distinct by phase.
101. w_k=2 e^{i((3π/6+2kπ)/4)}, k=0,...,3; distinct by phase.
102. w_k=3 e^{i((-3π/6+2kπ)/5)}, k=0,...,4; distinct by phase.
103. w_k=4 e^{i((-2π/6+2kπ)/2)}, k=0,...,1; distinct by phase.
104. w_k=2 e^{i((-1π/6+2kπ)/3)}, k=0,...,2; distinct by phase.
105. w_k=3 e^{i((0π/6+2kπ)/4)}, k=0,...,3; distinct by phase.
106. w_k=4 e^{i((1π/6+2kπ)/5)}, k=0,...,4; distinct by phase.
107. e^{2πik/2} for k=0,...,1; equally spaced, norm1.
108. e^{2πik/3} for k=0,...,2; equally spaced, norm1.
109. e^{2πik/4} for k=0,...,3; equally spaced, norm1.
110. e^{2πik/5} for k=0,...,4; equally spaced, norm1.
111. e^{2πik/6} for k=0,...,5; equally spaced, norm1.
112. e^{2πik/7} for k=0,...,6; equally spaced, norm1.
113. e^{2πik/8} for k=0,...,7; equally spaced, norm1.
114. e^{2πik/9} for k=0,...,8; equally spaced, norm1.
115. Real 2π+3π=5π, imaginary π²−6, result5π+(π²−6)i.
116. 8√2+2π√2 i.
117. First −7−i; times 4+i gives −27−11i.
118. 2π+πi.
119. 1−2i.
120. Swap components; real commutativity makes both formulas same.
121. Expand (zw)h and z(wh) in pairs; components same by distributivity.
122. x²−y²=−1,2xy=0; y=0 impossible ⇒x=0,y=±1.
123. Expand pair arithmetic; imaginary sign flipped, product conjugation both signs.
124. No, z−barz=2i Im(z), so divide2i.
125. barz/(x²+y²) multiplies to1; any two inverses cancel.
126. zw=0 and z≠0 multiply inverse ⇒w=0.
127. Square norms via zbarz and conjugate product, take nonnegative roots.
128. Dot cross term ≤|z||w|; square bound.
129. y≤|y| and y²≤x²+y².
130. 1 because equal moduli.
131. r=0, any angle yields origin; cannot normalize.
132. Expand unit factors and use sine/cos sum.
133. Sum definitions /(2), difference /(2i).
134. ρ^n=r positive unique; nφ=θ+2kπ. Representatives k=0..n−1 distinct and cover modulo n.
135. One, w=0, since |w|^n=0.
136. Proof uses factorization and no zero divisors; both hold in C.
137. (z−3)²=−4 ⇒3±2i.
138. 6e^{i5π/12}, (2/3)e^{iπ/12}.
139. CCW90° rotation, modulus1.
140. We define by trig; relation to exp extension of calculus is later.
141. Add phase index modulo n, inverse index−k, stays root.

## 7. Evaluasi mandiri

Target20/25. Tulis rectangular/polar form, sign, principal argument modulo, nonzero denominator and exact roots; verify using product.

1. Compute (3+2i)+(−5+4i), product.
2. Compute (2−i)(2+i).
3. Find inverse 3+4i.
4. Divide (3+i)/(2−i).
5. i^37, i^(−9).
6. For z=−4+7i, Re,Im,barz,modulus.
7. Correct formula z−barz.
8. Proof zbarz=|z|².
9. Show |zw| multiplicative.
10. Compute |z/barz| when z≠0.
11. Triangle inequality complex?
12. Solve z²=−1.
13. Polar form −3−3i.
14. Polar form −2√3+2i.
15. Rectangular form 4e^{−iπ/3}.
16. Rectangular form e^{iπ}.
17. Multiply 3e^{iπ/6}·2e^{iπ/3}.
18. Divide 8e^{iπ/2} by2e^{iπ/4}.
19. Proof e^{iθ}e^{iφ}=e^{i(θ+φ)}.
20. Find square roots 8i.
21. Find all cube roots −8.
22. Find all fourth roots unity.
23. Why n roots distinct when z≠0?
24. How many distinct roots of z^5=0?
25. Express sinθ via e^{±iθ}.

## 8. Pembahasan evaluasi dan audit

1. Sum−2+6i; product−23+2i.
2. 5.
3. (3−4i)/25.
4. (3+i)(2+i)/5=(5+5i)/5=1+i.
5. i,−i.
6. −4,7,−4−7i,√65.
7. 2i Im(z).
8. (x+iy)(x−iy)=x²+y².
9. Square norm and conjugate product; take positive roots.
10. 1.
11. |z+w|≤|z|+|w| from Euclidean/dot.
12. ±i.
13. 3√2 e^{i5π/4}.
14. 4e^{i5π/6}.
15. 2−2√3 i.
16. −1.
17. 6e^{iπ/2}=6i.
18. 4e^{iπ/4}.
19. Expand with trig addition identities.
20. 2√2 e^{iπ/4} and2√2 e^{i5π/4} ⇒±(2+2i).
21. 2e^{i(π+2kπ)/3}, k=0,1,2.
22. 1,i,−1,−i.
23. Different k in0..n−1 yield angle diff not multiple2π.
24. One, z=0.
25. (e^{iθ}−e^{-iθ})/(2i).

**Audit:** seluruh R1 Bab15 §§1–2 pp375–382, termasuk full end exercises. Pair model and all arithmetic properties, inverse uniqueness, conjugation, missing i in p378 corrected per visual, modulus inequalities and z/barz, pure imaginary and ±i, rectangular including irrational/π/triple products, polar all quadrants/zero, Euler symbol as definition, theorem addition/product, inverse/quotient/powers, square and nth roots distinct/exhaustive, roots unity n2–5, cos/sin expressions. Original exercise variants and explanations, not copies. Next induction and sums.
