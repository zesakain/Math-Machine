# Bab 12.1 B — Eksponensial, logaritma dan pemodelan perubahan

**Sumber:** R1 Bab 13 §§4–5 hlm.333–343, hlm.344 kosong, hingga Bab14. Fokus pangkat real positif dan sifatnya, exponential/log inverse, perubahan base, grafik, seluruh keluarga model pertumbuhan/peluruhan dan penentuan parameter. Domain dan asumsi matematika dijaga ketat.

## 1. Dari pangkat rasional ke eksponen real

| Istilah | Etimologi | Arti |
|---|---|---|
| Eksponen | Latin *exponere*, menaruh ke luar/menyatakan. | Bilangan x pada a^x yang menentukan tingkat pangkat. |
| Basis | Yunani *basis*, alas/tumpuan. | Bilangan a yang dipangkatkan; untuk fungsi exponential real semua x, pilih a>0. |
| Eksponensial | Dari eksponen. | Fungsi x↦a^x dengan basis tetap dan input di eksponen. |
| Logaritma | Yunani *logos*, rasio/perhitungan + *arithmos*, bilangan. | Eksponen yang diperlukan agar basis a menghasilkan y. |
| Monoton | Yunani *monos*, satu + *tonos*, nada/tegangan. | Fungsi selalu increasing atau selalu decreasing di interval. |
| Waktu paruh | *Half-life*. | Interval yang membuat model amount berkurang menjadi setengah, jika rate fractional constant. |
| Parameter | Yunani *para* dan *metron*, ukuran. | Konstanta yang memilih anggota keluarga fungsi, bukan selalu input bebas. |

Dalam Bab 2.3 D, untuk a>0 dan x=m/n rasional (n>0), $a^{m/n}=(\sqrt[n]{a})^m$ dengan akar positif dan inverse jika m negative. Tidak cukup menulis formula ini saat x irasional karena tidak ada pasangan integer m,n yang tepat. R1 secara jujur **mengasumsikan keberadaan** perluasan pangkat real a^x, dengan sifat EXP1–4, tanpa membuktikan analisis/kelengkapan real.

Kita mengikuti status tersebut; calculus akan mengembangkan exp dari limit/series/integral. Jangan mendefinisikan a^π melalui sekadar decimal truncation tanpa membuktikan limit exists and independent approximation.

Asumsi untuk setiap a,b>0 dan x,y real:

```math
a^{x+y}=a^x a^y,\quad (a^x)^y=a^{xy},\quad (ab)^x=a^x b^x,\quad a>1,\ x<y\Rightarrow a^x<a^y.
```

Nilai a^x positive (as part of exponential function extension). Dari a^0=a^{0+0}=(a^0)² dan a^0≠0 ⇒a^0=1. Lalu a^x a^{−x}=a^0=1⇒a^{−x}=1/a^x. Quotient a^x/a^y=a^{x−y}. 
   
Jika a>1, x>0⇒a^x>1, x<0⇒0<a^x<1. Jika 0<a<1, b=1/a>1 dan a^x=b^{−x} dari power/product identities, sehingga x<y ⇒−x>−y⇒a^x>a^y: strictly decreasing, positive all. Jika a=1, exponent extension gives 1^x=1 (1^x=(1·1)^x=(1^x)^2 and positive), constant. a=0 tidak bisa mendefinisikan all real x karena negative powers; a<0 tidak real untuk arbitrary rational/irrational x. 
   
Exponential graph domain R, range (0,∞) untuk a≠1 (surjectivity ke positive R diasumsikan seperti R1 §5); y-intercept1; no x-intercept; horizontal asymptote y=0 ketika x→−∞ bagi a>1, x→+∞ bagi a<1. Untuk integer n≥0, a^n grows unbounded as a>1 (write a=1+δ, δ>0; (1+δ)^n≥1+nδ from induction or binomial positivity; proof induction later); inverse tends0 opposite.

Monotonic extends bounds to real x via adjacent integers. Continuity assumed as part of standard extension, not established from sample tables; can be derived from inequalities/power laws and completeness in Precalculus.
   
Sample a=3, x=−2,−1,−1/2,0,1/2,1,2 gives 1/9,1/3,1/√3,1,√3,3,9. a=1/3 gives reciprocal order, graph reflection in y-axis since (1/3)^x=3^{−x}. For 1<a<b, at x>0, b^x>a^x (ratio (b/a)^x>1); at x<0, b^x<a^x; x=0 equal.

Source "which steeper" graph comparison means growth higher for x>0 and lower for x<0, not formal derivative steepness at every negative x. Derivative later: slope as local rate not identical to height comparison.

Graph f(x)=C a^{kx}, C>0, y-intercept C. For a>1, k>0 growth, k<0 decay, k=0 constant. If 0<a<1 signs reverse; express as base>1 and signed exponent for consistent convention.

![Exponential and inverse log graph](assets/exp-log-graphs.svg)

## 2. Model exponential: unit waktu dan konstanta

Jika quantity P(t) multiplied by fixed positive ratio r each interval τ>0, P(t+τ)=r P(t). For integer multiples nτ, P(nτ)=P(0)r^n (successive multiplication). Continuous extension model

```math
P(t)=C r^{t/\tau}
```

if t real, C=P(0); this interpolation is additional modeling assumption, not implied by discrete data alone. For counting organisms, real-valued model approximates expectation/trend; counts physically integer, no claim exact fractional organism. 
   
Contoh hypothetical inventory doubles every 4 days, C=75. P(t)=75·2^{t/4}; t=0 75,4 150,8 300,12 600. At t=2 model gives75√2, noninteger acceptable as modeled expectation. Triples every 30 years starting 20,000, formula 20000·3^{t/30}, after 60 years180000,90 years540000. Doubling every 5 min starting 2,000, model 2000·2^{t/5}, after 20 min32000. Note exponent t/τ dimensionless, if t minutes τ minutes, convert hours before substitution. 
   
General function C a^{kt}: C initial. If k has unit reciprocal time, exponent dimensionless. Decay e.g. A(t)=48·2^{-t/6}; time unit years, A(6)=24, A(12)=12, A(−6)=96 mathematically, negative time may outside physical model domain t≥0. In R1 §13.4 radiation/decay models express decreasing quantity; we treat abstract decay constant, not instructions for handling any substance. R1 p337 exercise4 states initial 4 g but formula coefficient5; both can't be true, verified visual.

Formula f(t)=5a^{-3t} yields f(0)=5; if initial amount 4 intended, use 4a^{-3t}. Any answer must declare which data assumed. Our examples consistent.
   
If a=16, C=3, exponent t in hours, f(1/4)=3·16^{1/4}=6, f(1/2)=12, f(1)=48. Distinguish t=quarter,half from 5 hours. For decay C=80, base2, exponent−0.01t with t years, t=100 gives40,500 gives80/32=2.5,1000 gives80/1024. Exact ratio even if tiny, not zero; under model no finite t with quantity exactly zero. 
   
A simple check: if C>0 and a>1, expected decreasing data require k<0 in exponent +kt. If someone gives positive k and claims decay, check model sign/rate. Model rate proportional to present amount is described in source; solving differential equation is later calculus. Here assume given exponential formula, do algebra to calibrate/evaluate.

## 3. Logaritma sebagai inverse dengan domain tegas

Pilih a>0,a≠1. For y>0 define x=log_a y iff a^x=y. Existence across all y positive assumed by R1 (range of exponential) and uniqueness from strict monotonicity (a>1 or a<1). Not defined real for y≤0, or base0/negative/1. Base1: output1 for every exponent, inverse not single-valued for y=1 and no output other y. 
   
Example log_2 32=5 because 2^5=32, log_3(1/27)=−3, log_5√5=1/2, log_{1/2}8=−3, log_{1/2}(1/8)=3. log_a 1=0, log_a a=1. 

```math
a^{\log_a y}=y\ (y>0),\qquad\log_a(a^x)=x\ (x\in R).
```

First formula requires y>0; second all real x. Do not use log_a(a x) as x; multiplication a·x not exponent. 
   
Graph log inverse a^x: switch x,y, reflection on line y=x. Domain (0,∞), range R; passes (1,0),(a,1),(1/a,−1). Vertical asymptote x=0. For a>1 increasing strictly, a<1 decreasing. Example base3 table y inputs 1/9,1/3,1,3,9; outputs−2,−1,0,1,2. Graph axes draw only positive x; log approaches −∞ near0+ for a>1, +∞ for a<1. Log never crosses y-axis x=0. 
   
Proof LOG1: x,y>0, let u=log_a x,v=log_a y. Then xy=a^u a^v=a^{u+v}, so log_a(xy)=u+v by uniqueness.
LOG2: log_a1=0 since a^0=1.
LOG3: if a>1 and 0<x<y, suppose u≥v; exponential monotone implies x≥y, contradiction, so log x<log y. For 0<a<1 inequality reverses. 
Quotient log_a(x/y)=log_a x−log_a y, since x/y=a^{u−v}; x,y positive. Power log_a(x^r)=r log_a x, x>0 and r real: x=a^u ⇒x^r=a^{ur}. If x<0 and power even yields positive, log(x²) may exist but 2log x undefined; use $\log_a(x^2)=2\log_a|x|$ for x≠0. Do not claim log(x+y)=log x+log y.

Counterexample base2, log2(2+2)=2, sum1+1=2 coincidentally same; choose x=y=1: log2 2=1 but sum0. Likewise log of a product of two negative numbers may exist (product positive) but splitting each log invalid. All identities preserve their domain.
   
Change of base with b>0,b≠1: let z=log_a y, so y=a^z. Apply log_b: log_b y=z log_b a. Denominator nonzero because a≠1. Therefore

```math
\log_a y=\frac{\log_b y}{\log_b a}.
```

R1 uses symbol e for an arbitrary fixed base>1 when discussing formalism, and mentions there is one especially useful base in calculus. Modern standard $e\approx2.71828$ Euler number, $\ln=\log_e$ natural logarithm. R1 exercise p341 supposes base chosen so log2=0.6; that hypothetical base $b=2^{1/0.6}=2^{5/3}$ is **not** standard Euler e. In that exercise, log denotes fixed hypothetical base b; e used as arbitrary letter.

Use notation log_b to avoid confusion. E.g. if log_b2=0.6 then log_b(2^{3/5})=0.36, log_b(2^{5/2})=1.5, log_b(2^{1/6})=0.1, log_b8=1.8, log_b(1/2)=−0.6, log_b(1/16)=−2.4. If a arbitrary positive, log_b(a^x)=x log_b a by property power; valid even base a<1.

Euler e definition and calculus reasons will be developed later; for now ln properties apply given same base assumptions.

## 4. Solving equations and calibrating models

If $C a^{kt}=Y$ with C>0,Y>0,a>0≠1:
divide C, take log_a of positive quantity, kt=log_a(Y/C); if t unknown and k≠0,

```math
t=\frac{\log_a(Y/C)}k.
```

If k unknown and t≠0, $k=\log_a(Y/C)/t$. If k=0, model constant C; every t solution when Y=C, otherwise none. If t=0 in calibration, gives C only, cannot identify k. If Y≤0 and C>0, no solution in positive model. Check sign of t and physically allowed interval. 
   
Example starting 120 units, observed 45 at t=2 hours, model C2^{kt}: k=(1/2)log_2(45/120)=(1/2)log_2(3/8)<0. If use natural exp C e^{kt}, then k=ln(3/8)/2 reciprocal hours. These are different numeric parameters but same family when base change (k_e=k_2 ln2). 
   
Time to fraction f∈(0,1) of initial amount C under A(t)=Ce^{-kt},k>0: solve Ce^{-kt}=f C, cancel C because C≠0; −kt=ln f, t=−ln f/k. Half-life T=ln2/k, one-third time ln3/k. Example d(t)=C3^{-4t}: one-third ratio (1/3)=3^{-1}⇒t=1/4, no C dependence when C positive. If C=0, all amounts0 and time to fraction undefined as meaningful proportion; equation 0=0 all times. 
   
If growth ratio over observation time τ>0 is R=P(τ)/C, with R>0, model general:

```math
P(t)=C e^{(\ln R/\tau)t}=C R^{t/\tau}.
```

For target Y, $t=\tau \ln(Y/C)/\ln R$ if R≠1. This ratio formula avoids computing k separately. 
   
**Worked model families (original):**
- Count grows from 2,000 to 4,000 in 15 min, target 20,000: ratio R=2, t=15 ln10/ln2 ≈49.83 min. Check unit and monotonic. 
- Decay amount loses 20% after 5 min: remaining fraction0.8, not0.2. At half remaining, t=5 ln0.5/ln0.8 ≈15.53 min. The phrase “half has decomposed” means half remains. 
- Hypothetical population C=80,000 at t=0 (year 2000) and 120,000 at t=20: R=1.5. In 2035 (t=35) model P=80,000·1.5^{35/20}; target160,000 time t=20ln2/ln1.5 ≈34.19 years after2000; if asked first whole year at/above target, round **up** to2035 (nearest year depends question). 
- Atmospheric pressure model p(h)=C e^{−kh}: at sea level h=0, C=100 units; at h=4km, p=62. Then p(7km)=100(0.62)^{7/4}. Units conversion if heights given in feet/meters; no universal model accuracy claim. 
- Quantity decomposes from 45 to15 in 3 h, R=1/3. At 95% decomposed, remaining Y=0.05*45=2.25; t=3 ln0.05/ln(1/3)≈8.18 h. 
- Speed model s(t)=18e^{−kt} units/min, halved in 3 min. k=ln2/3; target10 units/min time t=3 ln(18/10)/ln2 ≈2.54 min. Speed itself positive scalar, not position or displacement; don't integrate (calculus later).
- Temperature difference to ambient d(t)=Ce^{−kt}, d(0)=80,d(30)=20. R=1/4, then d(15)=80(1/4)^{1/2}=40. d=50 time t=30 ln(5/8)/ln(1/4), d=5 time t=30 ln(1/16)/ln(1/4)=60. If ambient temp is T0, actual temperature T=T0+d; model for difference, not ratio absolute temperatures. 
- Initial amount unknown C, f(t)=Ce^{3t}, given f(2)=12 ⇒C=12e^{−6}. Positive remains. 
- Given C3^{-2t}, one-half time log_3 2 /2, one-third time1/2. Exact logs acceptable. 
   
In a log-linear representation, $y=\ln P(t)$ ⇒ y=ln C+kt. Slope k from two positive observations, intercept ln C. Plot log of amount vs t, not amount vs log time (different model). Data fitting from two points fixes parameters but not proof that model valid at future times; need model assumptions and empirical verification. 
   
![Model growth and decay with fixed ratios](assets/exponential-models.svg)

## 5. Latihan bertingkat

1. Sketch f=2^(1t), sample t=−2,−1,0,1,2.
2. Sketch f=2^(-1t), sample t=−2,−1,0,1,2.
3. Sketch f=3^(1t), sample t=−2,−1,0,1,2.
4. Sketch f=3^(-1t), sample t=−2,−1,0,1,2.
5. Sketch f=4^(1t), sample t=−2,−1,0,1,2.
6. Sketch f=4^(-1t), sample t=−2,−1,0,1,2.
7. Sketch f=5^(1t), sample t=−2,−1,0,1,2.
8. Sketch f=5^(-1t), sample t=−2,−1,0,1,2.
9. Sketch f=7^(1t), sample t=−2,−1,0,1,2.
10. Sketch f=7^(-1t), sample t=−2,−1,0,1,2.
11. Sketch f=9^(1t), sample t=−2,−1,0,1,2.
12. Sketch f=9^(-1t), sample t=−2,−1,0,1,2.
13. Hitung log_2(1/8).
14. Hitung log_2(1/4).
15. Hitung log_2(1/2).
16. Hitung log_2(1).
17. Hitung log_2(2).
18. Hitung log_2(4).
19. Hitung log_2(8).
20. Hitung log_3(1/27).
21. Hitung log_3(1/9).
22. Hitung log_3(1/3).
23. Hitung log_3(1).
24. Hitung log_3(3).
25. Hitung log_3(9).
26. Hitung log_3(27).
27. Hitung log_4(1/64).
28. Hitung log_4(1/16).
29. Hitung log_4(1/4).
30. Hitung log_4(1).
31. Hitung log_4(4).
32. Hitung log_4(16).
33. Hitung log_4(64).
34. Hitung log_5(1/125).
35. Hitung log_5(1/25).
36. Hitung log_5(1/5).
37. Hitung log_5(1).
38. Hitung log_5(5).
39. Hitung log_5(25).
40. Hitung log_5(125).
41. Hitung log_7(1/343).
42. Hitung log_7(1/49).
43. Hitung log_7(1/7).
44. Hitung log_7(1).
45. Hitung log_7(7).
46. Hitung log_7(49).
47. Hitung log_7(343).
48. Hitung log_10(1/1000).
49. Hitung log_10(1/100).
50. Hitung log_10(1/10).
51. Hitung log_10(1).
52. Hitung log_10(10).
53. Hitung log_10(100).
54. Hitung log_10(1000).
55. Hitung log_2(2^(1)) dan log_(1/2)(2^(1)).
56. Hitung log_2(2^(1/2)) dan log_(1/2)(2^(1/2)).
57. Hitung log_2(2^(1/3)) dan log_(1/2)(2^(1/3)).
58. Hitung log_2(2^(1/4)) dan log_(1/2)(2^(1/4)).
59. Hitung log_3(3^(1)) dan log_(1/3)(3^(1)).
60. Hitung log_3(3^(1/2)) dan log_(1/3)(3^(1/2)).
61. Hitung log_3(3^(1/3)) dan log_(1/3)(3^(1/3)).
62. Hitung log_3(3^(1/4)) dan log_(1/3)(3^(1/4)).
63. Hitung log_5(5^(1)) dan log_(1/5)(5^(1)).
64. Hitung log_5(5^(1/2)) dan log_(1/5)(5^(1/2)).
65. Hitung log_5(5^(1/3)) dan log_(1/5)(5^(1/3)).
66. Hitung log_5(5^(1/4)) dan log_(1/5)(5^(1/4)).
67. Hitung log_8(8^(1)) dan log_(1/8)(8^(1)).
68. Hitung log_8(8^(1/2)) dan log_(1/8)(8^(1/2)).
69. Hitung log_8(8^(1/3)) dan log_(1/8)(8^(1/3)).
70. Hitung log_8(8^(1/4)) dan log_(1/8)(8^(1/4)).
71. Hitung log_11(11^(1)) dan log_(1/11)(11^(1)).
72. Hitung log_11(11^(1/2)) dan log_(1/11)(11^(1/2)).
73. Hitung log_11(11^(1/3)) dan log_(1/11)(11^(1/3)).
74. Hitung log_11(11^(1/4)) dan log_(1/11)(11^(1/4)).
75. Quantity starts 1000, factor 2 every 2 min. Formula dan after 6 min, 10 min.
76. Quantity starts 2000, factor 3 every 3 min. Formula dan after 9 min, 15 min.
77. Quantity starts 3000, factor 2 every 4 min. Formula dan after 12 min, 20 min.
78. Quantity starts 4000, factor 3 every 5 min. Formula dan after 15 min, 25 min.
79. Quantity starts 5000, factor 2 every 2 min. Formula dan after 6 min, 10 min.
80. Quantity starts 6000, factor 3 every 3 min. Formula dan after 9 min, 15 min.
81. Quantity starts 7000, factor 2 every 4 min. Formula dan after 12 min, 20 min.
82. Quantity starts 8000, factor 3 every 5 min. Formula dan after 15 min, 25 min.
83. Quantity starts 9000, factor 2 every 2 min. Formula dan after 6 min, 10 min.
84. Quantity starts 10000, factor 3 every 3 min. Formula dan after 9 min, 15 min.
85. Decay A(t)=80·2^{−t/2}. Initial, after 6, time to 1/2 fraction.
86. Decay A(t)=160·3^{−t/3}. Initial, after 9, time to 1/3 fraction.
87. Decay A(t)=240·4^{−t/4}. Initial, after 12, time to 1/4 fraction.
88. Decay A(t)=320·2^{−t/5}. Initial, after 15, time to 1/2 fraction.
89. Decay A(t)=400·3^{−t/2}. Initial, after 6, time to 1/3 fraction.
90. Decay A(t)=480·4^{−t/3}. Initial, after 9, time to 1/4 fraction.
91. Decay A(t)=560·2^{−t/4}. Initial, after 12, time to 1/2 fraction.
92. Decay A(t)=640·3^{−t/5}. Initial, after 15, time to 1/3 fraction.
93. Decay A(t)=720·4^{−t/2}. Initial, after 6, time to 1/4 fraction.
94. Decay A(t)=800·2^{−t/3}. Initial, after 9, time to 1/2 fraction.
95. f(t)=8·16^t, evaluate t=0,1/4,1/2,1.
96. f(t)=12·81^t, evaluate t=0,1/4,1/2,1.
97. f(t)=16·625^t, evaluate t=0,1/4,1/2,1.
98. f(t)=20·1296^t, evaluate t=0,1/4,1/2,1.
99. f(t)=24·16^t, evaluate t=0,1/4,1/2,1.
100. f(t)=28·81^t, evaluate t=0,1/4,1/2,1.
101. f(t)=32·625^t, evaluate t=0,1/4,1/2,1.
102. f(t)=36·1296^t, evaluate t=0,1/4,1/2,1.
103. Known f(t)=C·2^{kt}, C=100, f(2)=50, find k.
104. Known f(t)=C·3^{kt}, C=200, f(3)=55, find k.
105. Known f(t)=C·4^{kt}, C=300, f(4)=60, find k.
106. Known f(t)=C·2^{kt}, C=400, f(5)=65, find k.
107. Known f(t)=C·3^{kt}, C=500, f(6)=70, find k.
108. Known f(t)=C·4^{kt}, C=600, f(7)=75, find k.
109. Known f(t)=C·2^{kt}, C=700, f(8)=80, find k.
110. Known f(t)=C·3^{kt}, C=800, f(9)=85, find k.
111. Decay fraction 0.4 remains after 2 h. Time until fraction 0.1 remains?
112. Decay fraction 0.6 remains after 3 h. Time until fraction 0.2 remains?
113. Decay fraction 0.8 remains after 4 h. Time until fraction 0.3 remains?
114. Decay fraction 1 remains after 5 h. Time until fraction 0.1 remains?
115. Decay fraction 0.4 remains after 6 h. Time until fraction 0.2 remains?
116. Decay fraction 0.6 remains after 7 h. Time until fraction 0.3 remains?
117. Decay fraction 0.8 remains after 8 h. Time until fraction 0.1 remains?
118. Decay fraction 1 remains after 9 h. Time until fraction 0.2 remains?
119. Decay fraction 0.4 remains after 10 h. Time until fraction 0.3 remains?
120. Decay fraction 0.6 remains after 11 h. Time until fraction 0.1 remains?
121. Decay fraction 0.8 remains after 12 h. Time until fraction 0.2 remains?
122. Decay fraction 1 remains after 13 h. Time until fraction 0.3 remains?
123. Population model C=10000, factor 2 per 20 years. After 40, time to 80000.
124. Population model C=20000, factor 3 per 25 years. After 50, time to 540000.
125. Population model C=30000, factor 4 per 30 years. After 60, time to 1920000.
126. Population model C=40000, factor 2 per 35 years. After 70, time to 320000.
127. Population model C=50000, factor 3 per 40 years. After 80, time to 1350000.
128. Population model C=60000, factor 4 per 45 years. After 90, time to 3840000.
129. Population model C=70000, factor 2 per 50 years. After 100, time to 560000.
130. Population model C=80000, factor 3 per 55 years. After 110, time to 2160000.
131. Population model C=90000, factor 4 per 60 years. After 120, time to 5760000.
132. Population model C=100000, factor 2 per 65 years. After 130, time to 800000.
133. Pressure model p(0)=50, p(2)=15. Find p(4).
134. Pressure model p(0)=60, p(3)=21. Find p(6).
135. Pressure model p(0)=70, p(4)=28. Find p(8).
136. Pressure model p(0)=80, p(5)=36. Find p(10).
137. Pressure model p(0)=90, p(6)=45. Find p(12).
138. Pressure model p(0)=100, p(7)=55.00000000000001. Find p(14).
139. Pressure model p(0)=110, p(8)=66. Find p(16).
140. Pressure model p(0)=120, p(9)=78. Find p(18).
141. f(t)=C·2^{1t}, f(1)=6, find C.
142. f(t)=C·3^{2t}, f(1)=54, find C.
143. f(t)=C·4^{3t}, f(1)=576, find C.
144. f(t)=C·5^{4t}, f(1)=7500, find C.
145. f(t)=C·6^{5t}, f(1)=116640, find C.
146. f(t)=C·7^{1t}, f(1)=126, find C.
147. f(t)=C·8^{2t}, f(1)=1344, find C.
148. f(t)=C·9^{3t}, f(1)=17496, find C.
149. f(t)=C·10^{4t}, f(1)=270000, find C.
150. f(t)=C·11^{5t}, f(1)=4831530, find C.
151. Given log_b(2)=u, log_b(3)=v, express log_b(2^5/3²).
152. Given log_b(3)=u, log_b(4)=v, express log_b(3^6/4²).
153. Given log_b(4)=u, log_b(5)=v, express log_b(4^7/5²).
154. Given log_b(5)=u, log_b(6)=v, express log_b(5^8/6²).
155. Given log_b(2)=u, log_b(7)=v, express log_b(2^9/7²).
156. Given log_b(3)=u, log_b(8)=v, express log_b(3^10/8²).
157. Given log_b(4)=u, log_b(9)=v, express log_b(4^11/9²).
158. Given log_b(5)=u, log_b(10)=v, express log_b(5^12/10²).
159. Given log_b(2)=u, log_b(11)=v, express log_b(2^13/11²).
160. Given log_b(3)=u, log_b(12)=v, express log_b(3^14/12²).
161. Proof a^{-x}=1/a^x and quotient law.
162. If 0<a<1, compare a^x,a^y for x<y.
163. Why a>0 for all-real exponential definition?
164. Do a=1 have inverse log?
165. Given 1<a<b, compare a^x and b^x at x>0, x<0.
166. Graph log2 x and log3 x with sample inverse values.
167. Graph log_(1/3)x.
168. Proof log_a(xy)=log_a x+log_a y.
169. Proof log_a x^r=r log_a x.
170. Proof change of base.
171. Can log(−2) real? Can log((-2)²) split as 2log(−2)?
172. Is log(x+y)=log x+log y?
173. Given log_b2=0.6, log_b(2^{3/5}),log_b(2^{5/2}),log_b(2^{1/6}),log_b8,log_b(1/2),log_b(1/16).
174. If initial amount text C=4 but formula coefficient 5, what to do?
175. If C=0, decay time to 1/3 original amount unique?
176. A(t)=Ce^{-5t}, one-half time.
177. A(t)=Ce^{-7t}, one-third time.
178. C3^{-5t}, time to one-third.
179. Bacterial model C positive, doubles every12 min, target 10C.
180. After 3 min, 10% lost. Time to half decomposed.
181. Population t=0 year2000 P=40k, t=50 P=80k. Year when160k?
182. Pressure 30 at sea level, 24 at6000ft, find 10000ft.
183. Quantity from 36 to12 over 4h, time until 95% decomposed.
184. Speed s0=20, halves after4min, time to12.
185. Temperature difference d0=100,d(40)=40. Find d(20) and t for16.
186. Population C=80k grows factor5 every100yr. P after200yr, time to800k.
187. What units does k have in e^{kt}?
188. Explain discrete growth vs continuous assumption.
189. If k=0 in C e^{kt}, solve target Y.
190. If Y<0 and C>0, solve Ce^{kt}=Y.

## 6. Pembahasan latihan

1. Values [1/4, 1/2, 1, 2, 4], increasing, tends0 to left, range (0,∞).
2. Values [4, 2, 1, 1/2, 1/4], decreasing, tends0 to right, range (0,∞).
3. Values [1/9, 1/3, 1, 3, 9], increasing, tends0 to left, range (0,∞).
4. Values [9, 3, 1, 1/3, 1/9], decreasing, tends0 to right, range (0,∞).
5. Values [1/16, 1/4, 1, 4, 16], increasing, tends0 to left, range (0,∞).
6. Values [16, 4, 1, 1/4, 1/16], decreasing, tends0 to right, range (0,∞).
7. Values [1/25, 1/5, 1, 5, 25], increasing, tends0 to left, range (0,∞).
8. Values [25, 5, 1, 1/5, 1/25], decreasing, tends0 to right, range (0,∞).
9. Values [1/49, 1/7, 1, 7, 49], increasing, tends0 to left, range (0,∞).
10. Values [49, 7, 1, 1/7, 1/49], decreasing, tends0 to right, range (0,∞).
11. Values [1/81, 1/9, 1, 9, 81], increasing, tends0 to left, range (0,∞).
12. Values [81, 9, 1, 1/9, 1/81], decreasing, tends0 to right, range (0,∞).
13. -3 karena 2^-3=1/8.
14. -2 karena 2^-2=1/4.
15. -1 karena 2^-1=1/2.
16. 0 karena 2^0=1.
17. 1 karena 2^1=2.
18. 2 karena 2^2=4.
19. 3 karena 2^3=8.
20. -3 karena 3^-3=1/27.
21. -2 karena 3^-2=1/9.
22. -1 karena 3^-1=1/3.
23. 0 karena 3^0=1.
24. 1 karena 3^1=3.
25. 2 karena 3^2=9.
26. 3 karena 3^3=27.
27. -3 karena 4^-3=1/64.
28. -2 karena 4^-2=1/16.
29. -1 karena 4^-1=1/4.
30. 0 karena 4^0=1.
31. 1 karena 4^1=4.
32. 2 karena 4^2=16.
33. 3 karena 4^3=64.
34. -3 karena 5^-3=1/125.
35. -2 karena 5^-2=1/25.
36. -1 karena 5^-1=1/5.
37. 0 karena 5^0=1.
38. 1 karena 5^1=5.
39. 2 karena 5^2=25.
40. 3 karena 5^3=125.
41. -3 karena 7^-3=1/343.
42. -2 karena 7^-2=1/49.
43. -1 karena 7^-1=1/7.
44. 0 karena 7^0=1.
45. 1 karena 7^1=7.
46. 2 karena 7^2=49.
47. 3 karena 7^3=343.
48. -3 karena 10^-3=1/1000.
49. -2 karena 10^-2=1/100.
50. -1 karena 10^-1=1/10.
51. 0 karena 10^0=1.
52. 1 karena 10^1=10.
53. 2 karena 10^2=100.
54. 3 karena 10^3=1000.
55. 1, -1.
56. 1/2, -1/2.
57. 1/3, -1/3.
58. 1/4, -1/4.
59. 1, -1.
60. 1/2, -1/2.
61. 1/3, -1/3.
62. 1/4, -1/4.
63. 1, -1.
64. 1/2, -1/2.
65. 1/3, -1/3.
66. 1/4, -1/4.
67. 1, -1.
68. 1/2, -1/2.
69. 1/3, -1/3.
70. 1/4, -1/4.
71. 1, -1.
72. 1/2, -1/2.
73. 1/3, -1/3.
74. 1/4, -1/4.
75. P(t)=1000·2^{t/2}; 8000, 32000.
76. P(t)=2000·3^{t/3}; 54000, 486000.
77. P(t)=3000·2^{t/4}; 24000, 96000.
78. P(t)=4000·3^{t/5}; 108000, 972000.
79. P(t)=5000·2^{t/2}; 40000, 160000.
80. P(t)=6000·3^{t/3}; 162000, 1458000.
81. P(t)=7000·2^{t/4}; 56000, 224000.
82. P(t)=8000·3^{t/5}; 216000, 1944000.
83. P(t)=9000·2^{t/2}; 72000, 288000.
84. P(t)=10000·3^{t/3}; 270000, 2430000.
85. C=80, A(6)=10, time 2.
86. C=160, A(9)=160/27, time 3.
87. C=240, A(12)=15/4, time 4.
88. C=320, A(15)=40, time 5.
89. C=400, A(6)=400/27, time 2.
90. C=480, A(9)=15/2, time 3.
91. C=560, A(12)=70, time 4.
92. C=640, A(15)=640/27, time 5.
93. C=720, A(6)=45/4, time 2.
94. C=800, A(9)=100, time 3.
95. 8,16,32,128.
96. 12,36,108,972.
97. 16,80,400,10000.
98. 20,120,720,25920.
99. 24,48,96,384.
100. 28,84,252,2268.
101. 32,160,800,20000.
102. 36,216,1296,46656.
103. k=log_2(1/2)/2, negative.
104. k=log_3(11/40)/3, negative.
105. k=log_4(1/5)/4, negative.
106. k=log_2(13/80)/5, negative.
107. k=log_3(7/50)/6, negative.
108. k=log_4(1/8)/7, negative.
109. k=log_2(4/35)/8, negative.
110. k=log_3(17/160)/9, negative.
111. t=2 ln(0.1)/ln(0.4)≈5.0259 h.
112. t=3 ln(0.2)/ln(0.6)≈9.4520 h.
113. t=4 ln(0.3)/ln(0.8)≈21.5820 h.
114. R=1, model constant; no finite time when target fraction <1.
115. t=6 ln(0.2)/ln(0.4)≈10.5388 h.
116. t=7 ln(0.3)/ln(0.6)≈16.4984 h.
117. t=8 ln(0.1)/ln(0.8)≈82.5508 h.
118. R=1, model constant; no finite time when target fraction <1.
119. t=10 ln(0.3)/ln(0.4)≈13.1396 h.
120. t=11 ln(0.1)/ln(0.6)≈49.5833 h.
121. t=12 ln(0.2)/ln(0.8)≈86.5508 h.
122. R=1, model constant; no finite time when target fraction <1.
123. P(40)=40000; t=3·20=60 years.
124. P(50)=180000; t=3·25=75 years.
125. P(60)=480000; t=3·30=90 years.
126. P(70)=160000; t=3·35=105 years.
127. P(80)=450000; t=3·40=120 years.
128. P(90)=960000; t=3·45=135 years.
129. P(100)=280000; t=3·50=150 years.
130. P(110)=720000; t=3·55=165 years.
131. P(120)=1440000; t=3·60=180 years.
132. P(130)=400000; t=3·65=195 years.
133. p(h)=50·0.3^{h/2}; target 4.5 (or exact product).
134. p(h)=60·0.35^{h/3}; target 7.35 (or exact product).
135. p(h)=70·0.4^{h/4}; target 11.200000000000001 (or exact product).
136. p(h)=80·0.45^{h/5}; target 16.2 (or exact product).
137. p(h)=90·0.5^{h/6}; target 22.5 (or exact product).
138. p(h)=100·0.55^{h/7}; target 30.250000000000007 (or exact product).
139. p(h)=110·0.6^{h/8}; target 39.6 (or exact product).
140. p(h)=120·0.65^{h/9}; target 50.7 (or exact product).
141. C=3.
142. C=6.
143. C=9.
144. C=12.
145. C=15.
146. C=18.
147. C=21.
148. C=24.
149. C=27.
150. C=30.
151. 5u−2v.
152. 6u−2v.
153. 7u−2v.
154. 8u−2v.
155. 9u−2v.
156. 10u−2v.
157. 11u−2v.
158. 12u−2v.
159. 13u−2v.
160. 14u−2v.
161. a^xa^{-x}=a^0=1; a^x/a^y=a^x a^{-y}.
162. a=b^{-1}, b>1, -x>-y ⇒a^x>a^y.
163. Negative base has nonreal even-root for rational 1/2, zero lacks reciprocal negative exponent.
164. No, constant exponential1.
165. b^x>a^x for positive x, reverse for negative; equal at0.
166. log_a inputs 1/a²,1/a,1,a,a² gives −2,−1,0,1,2; increasing, vertical asymptote x=0.
167. Decreasing, passes (1,0),(1/3,1),(3,−1), x>0.
168. x=a^u,y=a^v ⇒xy=a^{u+v}; uniqueness log.
169. x=a^u, x^r=(a^u)^r=a^{ur}.
170. Let z=log_a x, x=a^z; log_b x=z log_b a; divide nonzero.
171. First undefined real; second log4 exists but split invalid. Use 2log|−2|.
172. No, x=y=1: log2 2=1 vs 0.
173. 0.36,1.5,0.1,1.8,−0.6,−2.4; b is hypothetical, not Euler e.
174. Inconsistent: formula gives f(0)=5; if C4 intended correct coefficient to4; distinguish assumptions.
175. No, all t satisfy 0=0, fraction ratio not meaningful; require C>0.
176. ln2/5.
177. ln3/7.
178. t=1/5.
179. 12ln10/ln2 min.
180. 3 ln(1/2)/ln(0.9).
181. t=100, 2100 under model.
182. 30(24/30)^{10000/6000}=30(4/5)^{5/3}.
183. 4ln0.05/ln(1/3) h.
184. 4 ln(12/20)/ln0.5 min.
185. 100√0.4, t=80 min (0.4²=0.16).
186. 2,000,000; 100ln10/ln5 years.
187. 1/time; exponent dimensionless.
188. Multiplicative observations only dictate times nτ; real t interpolation requires model assumption.
189. Every t if Y=C, none otherwise.
190. No real solution because exponential positive.

## 7. Evaluasi mandiri

Target 20/25; setiap model nyatakan unit, domain, ratio remaining vs loss, positive quantities and parameter. Tulis exact log dulu, baru decimal.

1. Why exponential all-real basis positive?
2. For a=3 compute 3^{-2},3^{1/2},3^0.
3. Graph f=(1/4)^x increasing/decreasing?
4. If 1<a<b, compare at x=−1.
5. Compute log_2 128, log_5(1/125).
6. Compute log_9 3.
7. Compute log_{1/3}27.
8. Domain log_a x? Conditions base?
9. Why log_a1=0?
10. Proof log products from exponential law.
11. Express log_2 5 via ln.
12. Can log(−1) split from log((-1)*(-1))?
13. Given hypothetical log_b2=0.6, log_b 32 and log_b√2.
14. Population C=2000 doubles every5 days. After15?
15. Decay A=64·2^{-t/4}; t=12?
16. Decay A(t)=Ce^{-3t}, half-life.
17. Given f(t)=Ce^{2t}, f(1)=5, C?
18. Given f(t)=40·2^{kt}, f(3)=5; find k.
19. Quantity remaining 75% after10 min; time to half?
20. Twice initial after8min; target 8× initial.
21. p(0)=30,p(4000)=20; exponential p(8000)?
22. Temperature difference 80→20 in30min, d(15)?
23. Quantity from30→10 over4h, time to 90% lost.
24. Speed halves in2min, time to quarter initial.
25. If C>0 and Y≤0, solve Ce^{kt}=Y.

## 8. Pembahasan evaluasi dan audit

1. Negative base even roots not real; zero lacks inverse.
2. 1/9,√3,1.
3. Decreasing, positive, passes (0,1), tends0 right.
4. 1/a>1/b, a^x>b^x.
5. 7,−3.
6. 1/2.
7. −3.
8. x>0, a>0,a≠1.
9. a^0=1.
10. Let u,v logs then targets=a^u,a^v, product=a^{u+v}.
11. ln5/ln2.
12. No, product positive log1=0 but individual logs undefined.
13. 3 and0.3.
14. 16000.
15. 8.
16. ln2/3.
17. 5e^{-2}.
18. k=−1, ratio1/8=2^−3.
19. 10 ln0.5/ln0.75 ≈24.09min.
20. 24min.
21. 30(2/3)²=40/3.
22. 40.
23. 4 ln0.1/ln(1/3) h.
24. 4min.
25. No real t solution.

**Audit:** R1 §§13.4–13.5 dibaca lengkap hlm.333–343, hlm.344 kosong. EXP 1–4 asumsi perluasan real dan positive/inverse/monotonic bases, growth/decay graph comparisons, semua model integer/fractional time, source initial C contradiction p337, log existence/range as assumption, laws and proof/change of base, hypothetical log2=0.6 distinction from Euler e, all model calibration/time families (population, growth, decay, pressure, sugar, speed, cooling). Original exercises, not copied source. Bab13 R1 complete.
