# Bab 12.1 A — Fungsi, polinomial sebagai fungsi dan grafik

**Sumber:** R1 Bab 13 §§1–3 hlm.313–333 sampai heading §4. Bab ini memperjelas fungsi nilai real, operasi pointwise, genap/ganjil, teorema akar dan koefisien, algoritma division, rational functions dan semua keluarga sketsa. Bab 12.1 B akan membahas exponential/log.

## 1. Fungsi: input, domain, hasil

| Istilah | Etimologi | Arti |
|---|---|---|
| Fungsi | Latin *functio*, pelaksanaan (dari *fungi*, melakukan). | Aturan yang untuk tiap input dalam domain memberi tepat satu output. |
| Domain | Latin *dominium*, wilayah/kepemilikan. | Himpunan input yang diizinkan. |
| Kodomain | Domain target yang dinyatakan. | Himpunan yang memuat semua output; tidak harus semuanya tercapai. |
| Range/image | Inggris *range*, jangkauan. | Himpunan output yang benar-benar dihasilkan: f(D). |
| Pointwise | Inggris *point* + *wise*, per titik. | Operasi pada nilai masing-masing input. |
| Polinomial | Yunani *poly*, banyak + akar *nomen* (nama) dalam istilah *nomial*. | Jumlah berhingga dari powers integer nonnegative dengan koefisien. |
| Derajat | Latin *gradus*, langkah. | Pangkat tertinggi dengan koefisien nonzero pada polinomial bukan nol. |
| Akar fungsi | Kiasan root/sumber. | Input c yang memberi f(c)=0, bukan output akar kuadrat. |
| Leading coefficient | Koefisien terdepan. | Koefisien derajat tertinggi nonzero. |
| Sisa / remainder | Latin *remanere*, tertinggal. | R dalam identitas f=qg+r dengan derajat r lebih kecil dari g, atau r=0. |
| Floor | Inggris *floor*, lantai. | Bilangan bulat terbesar tidak melebihi x, ditulis ⌊x⌋. |

R1 memakai istilah *function* ketika input/output adalah bilangan; untuk *mapping* yang lebih umum Bab 14. Konvensi modern fungsi mencakup himpunan arbitrary; dalam bagian ini domain D⊆R, kodomain R, kecuali dinyatakan lain. Tulis f:D→R, x↦f(x). f adalah keseluruhan aturan, f(x) satu nilai. Ungkapan "misalkan f(x) sebuah fungsi" informal menghilangkan quantifier; secara tepat "definisikan f pada D dengan f(x)=... untuk setiap x∈D". 
   
Contoh f(x)=x², domain seluruh R, range [0,∞). f(−3)=9, f(3)=9; fungsi boleh dua input memberi output sama. g(x)=x+2, domain/range R. h(x)=7 konstan, range{7}. Fungsi akar kuadrat √x domain [0,∞), value principal nonnegative; fungsi akar kubik ∛x domain R, value ∛(−8)=−2.

Akar pangkat4 real domain [0,∞), ∜81=3. Reciprocals 1/x domain R\{0}; f(2/3)=3/2,f(−2/5)=−5/2. Untuk f(x)=1/(x²−3), domain excludes ±√3; f(2)=1. f(x)=√(x+2)/(x−1) domain x≥−2 dan x≠1, irisan dua conditions.
   
Aturan tidak harus formula continuous: d(x)=0 jika x rasional,1 jika irasional. Unique output karena setiap real either rational atau irasional exclusive. d(3/5)=0,d(−2)=0,d(√2)=1. Tidak perlu algorithm decimal finite untuk memutuskan semua input; definisi matematis jelas. Data tabel hypothetical:
   
| Tahun relatif t integer | Jumlah item tercatat P(t) |
|---:|---:|
| 0 | 120 |
| 1 | 132 |
| 3 | 156 |
| 5 | 190 |
   
Domain data {0,1,3,5}, value t=2 tidak diketahui, bukan automatically interpolate. Model kontinu berbeda dari survey observations. R1 p316 population historical dan subway fare dipakai untuk menunjukkan nilai depend on year; kita gunakan tabel hipotetis agar tidak menulis data lama seakan statistik kini. Fungsi harga diskret per tahun, misal H(0)=2,H(1)=2,H(2)=3, juga sah jika domain tahun disebut dan satu nilai per input. Unit (orang/rupiah/item) harus jelas.

Dua fungsi sama bila domain sama (dan codomain yang disepakati) dan setiap input memberi value sama. x²/x dan x memiliki nilai sama untuk x≠0, tetapi natural domain pertama excludes0; sebagai functions pada natural domains tidak sama. Pada restricted common domain x≠0, mereka sama. 
   
## 2. Operasi fungsi dan paritas

Jika f,g:D→R, definisikan

```math
(f+g)(x)=f(x)+g(x),\ (fg)(x)=f(x)g(x),\ (-f)(x)=-f(x).
```

Jika domain berbeda, pakai intersection D_f∩D_g; quotient f/g additionally require g(x)≠0. 
Contoh f=x²,g=sin x: (f+g)(π)=π². (fg)(π)=0. Ini berbeda dari composition f∘g(π)=f(sinπ)=0, g∘f(π)=sin(π²) generally not0. Bab 14 membahas composition; jangan baca fg sebagai composition. (−f)(x) adalah −f(x), beda dari f(−x) (untuk f=x², −x² versus x²).
   
Pada domain bersama, zero function 0(x)=0, one function1(x)=1. Hukum closure, commutativity/associativity of sum/product, additive inverse, distributivity semuanya dari real numbers per input. Contoh proof distributivity:
$((f+g)h)(x)=(f(x)+g(x))h(x)=f(x)h(x)+g(x)h(x)=(fh+gh)(x).$
Karena x arbitrary, (f+g)h=fh+gh. **R1 p316 baris terakhir pembuktian tercetak (fh+fg)(x)** (visual verified), tidak konsisten; bentuk benar fh+gh dari dua suku yang dikalikan h. Jangan menjiplak typo. 
   
Fungsi genap apabila domain symmetric (x∈D ⇒−x∈D) dan f(−x)=f(x); graph symmetric y-axis. Fungsi ganjil iff f(−x)=−f(x); graph symmetric origin. Definisi R1 menyebut semua real, tetapi exercises tan/cot (domain bukan seluruh real) tetap dinilai dengan domain symmetric alami.

Contoh x² dan |x| genap; x³ dan 1/x on nonzero ganjil; function defined piecewise f(x)=1/x if x≠0, f(0)=0 juga ganjil, tetapi berbeda dari reciprocal dengan natural domain. Constant nonzero genap not odd; zero function both. f(x)=x²+x neither (check f(1)=2,f(−1)=0). Jika odd domain contains0, f(0)=−f(0) ⇒f(0)=0; tidak menjamin odd hanya karena f(0)=0.
   
Sin odd, cos even, tan odd on its domain, cot odd; sin², cos², tan² even on respective domains. Sum of two evens is even; sum of odds odd; mixed generally neither but can be even/odd if one zero. Product parity: odd·odd even (two minus cancel); even·odd odd; even·even even. Proof for each at −x. 
   
Every real-valued function on symmetric D uniquely decomposes into even and odd:

```math
f_e(x)=\frac{f(x)+f(-x)}2,\quad f_o(x)=\frac{f(x)-f(-x)}2.
```

At −x, f_e same, f_o changes sign; sum=f(x). Uniqueness: if f=e+o where e even,o odd, f(-x)=e(x)−o(x); sum/diff determines e,o. Example f(x)=3x³−2x²+x+4 has even part −2x²+4 and odd part3x³+x. For arbitrary non-symmetric D formula may call f(-x) undefined, do not apply.

## 3. Polinomial sebagai fungsi: akar dan keunikan representasi

A polynomial function f:R→R has expression $f(x)=\sum_{k=0}^n a_k x^k$ with finite n≥0, coefficients real; term x^0=1 for constant polynomial convention even x=0. A formal polynomial and its function of real inputs can be distinguished conceptually; over R they correspond uniquely, as proved below.

Polynomial f not identically zero can be written with leading coefficient a_n≠0; degree n. Missing powers coefficient0 (not absent from system of representation). Example f=−4x⁵+2x³−x−7 has coefficients [−4,0,2,0,−1,−7] descending. R1 p322 example polynomial has −7x³ but listed coefficient +7; signed coefficient must −7 (visual confirmed).

Zero polynomial corresponds all coefficients0, has every real number root and no highest nonzero coefficient; degree undefined (sometimes −∞ convention in abstract algebra). Nonzero constant degree0 and no root. Root c if f(c)=0; one zero value not same as zero function.
   
Quadratic roots formula from Bab 4.3: a≠0, discriminant Δ. Δ<0 no real roots, Δ=0 one distinct potentially repeated, Δ>0 two distinct. If roots c1,c2 real (including equal), factor a(x−c1)(x−c2). If Δ<0, irreducible into real linear factors (but not complex, later).

Higher degree no general easy factoring; theorem Abel–Ruffini states general polynomial of degree≥5 cannot be solved **in radicals** by one universal formula, not that each quintic has no roots/formulas/numerical methods.

Source p322 describes this result without proving; we record status historical theorem, not require proof here.

**Factor theorem using shifted powers (R1 proof).** For polynomial f of degree at most n and root c:
write x=(x−c)+c. Expand each x^k=((x−c)+c)^k using repeated multiplication/distribution (binomial theorem generalized later); gives f(x)=b_0+b_1(x−c)+...+b_n(x−c)^n. At x=c all shifted powers k>0 vanish, hence b_0=f(c)=0. Factor:

```math
f(x)=(x-c)[b_1+b_2(x-c)+\dots+b_n(x-c)^{n-1}].
```

Bracket polynomial g degree≤n−1. If f≠0, degree n≥1 and leading coefficient a_n nonzero, highest shifted power (x−c)^n comes only from a_n x^n and coefficient b_n=a_n, so g degree exactly n−1, leading coefficient a_n.

Zero f can factor (x−c)*0 trivially, degree caveat. Converse if f=(x−c)g then f(c)=0, because 0 times g(c). Example f(x)=2x³−3x²−8x+12, c=2: f(2)=16−12−16+12=0, shift x=z+2: f=2(z³+6z²+12z+8)−3(z²+4z+4)−8z−16+12 =2z³+9z²+4z, factor z(2z²+9z+4) ⇒ (x−2)(2x²+x−6). Check by multiplication.
   
**Root bound.** Nonzero polynomial degree n has at most n distinct real roots. For n=0 constant nonzero no roots. For n≥1, if there is root c1, factor f=(x−c1)g degree n−1. If c2≠c1 also root, evaluate 0=(c2−c1)g(c2) ⇒g(c2)=0 because nonzero factor.

Repeat for distinct roots. After at most n factors, remaining polynomial constant nonzero (leading coefficient unchanged). Any new root not among factors gives product nonzero. Thus at most n distinct. Repeated roots might permit multiplicity, e.g. x² has root0 with multiplicity2 but one distinct.

This proof is iterative decreasing degree, can cast as induction later. It doesn't say all degree n polynomials attain n real roots; f=x²+1 none, g=(x²+1)x one, h=x⁴+1 none.
   
**Uniqueness.** Suppose two expressions equal for every real x, pad lower degree with zeros and subtract. Difference polynomial vanishes for all real x (infinitely many roots). If any difference coefficient nonzero, choose highest nonzero degree m; root bound says at most m, contradiction.

Therefore coefficients equal all, leading degree uniquely determined. This explains why comparing coefficients is legitimate, not mere pattern matching. Test finitely many inputs only enough if known degree bound: at least n+1 distinct inputs for two polys degree≤n.

Example x(x−1)(x−2) and zero agree at 0,1,2 but different elsewhere, three tests not sufficient for degree3. This fact relies on infinite field R, not universal over arbitrary finite sets of inputs.

deg(fg)=deg f+deg g for both nonzero: highest term a_n b_m x^{n+m} unique pair of leading terms, coefficient nonzero in R, all other exponent lower. Sum degree≤max; can cancel top term causing lower degree or zero. If degree3 polynomial factors f=gh with deg g,deg h≥1, sum degrees3 ⇒one degree1 and other2; real linear factor has real root, hence f has root.

Even if cubic irreducible over Q, it has real root by other continuity argument (later), but this exercise is conditional on factorization.

Monic integer polynomial f(x)=x^n+a_{n-1}x^{n-1}+...+a_0. If integer c≠0 root, 0=f(c) implies a_0=−c(c^{n−1}+...+a_1) ⇒c divides constant term. c=0 root iff a_0=0; no finite divisor search on zero. General rational root theorem preview: p/q reduced and nonzero lead a_n, constant a0; cleared q^n, divisibility p|a0,q|a_n. No claim all candidates roots, evaluate. Example x³−2x²−5x+6 possible integer divisors ±1,±2,±3,±6; f(1)=0,f(−2)=0,f(3)=0; factor (x−1)(x+2)(x−3). 
   
For n≥1, roots x^n−1: n odd only x=1 (strictly increasing odd power real); n even x=±1 (absolute value^n=1). x^n+1: n odd only −1; n even none. Geometric factor identity $x^n-1=(x-1)(1+x+\cdots+x^{n-1})$ by telescoping multiplication, even x=1 (identity true, quotient separately undefined). For x^n+1 odd n, factor x+1 and alternating series; check by multiplying. If n=0, x^0−1 zero polynomial, x^0+1=2, different case. 
   
## 4. Long division, remainder theorem, dan fungsi rasional

Analog integer division: n,d positive, find q,r with n=qd+r, 0≤r<d. Example 458/19: 19*24=456, r2. Standard digit process: take prefix45, qdigit2 (2*19=38≤45,3*19=57>45), subtract7, bring8 ⇒78, digit4 (76≤78<95), subtract2. Remainder smaller than divisor. Polynomial adapts *highest degree* not numeric order. 
   
Division theorem over R[x]: for f polynomial, nonzero g, exist unique q,r with f=qg+r, r=0 or deg r<deg g. Source calls this Euclidean algorithm/division; distinction: *division with remainder* one stage, Euclidean algorithm repeated divisions finds GCD (future progression). 
   
If deg f<deg g or f=0, q=0,r=f. Else choose lead term t=(a_n/b_m)x^{n-m} (g leading nonzero), subtract t g to cancel highest degree; remainder new degree lower or zero. Add t to quotient accumulator q. Repeat with degree strictly decreasing natural number, so terminate at r=0 or less than m.

Invariant f=qg+current remainder at every step; initial q=0. This proves existence for any real coefficients (division by leading possible). If g constant nonzero, finish r=0. Uniqueness: if qg+r=q'g+r', then (q−q')g=r'−r. If q−q'≠0, left degree≥m, right zero or degree<m; contradiction. Therefore q=q',r=r'.
   
Worked source-family example original f=5x³−2x²+4x−7, g=x²+2. First 5x, product5x³+10x, subtract:−2x²−6x−7. Next −2, product −2x²−4, subtract:−6x−3. Thus q=5x−2,r=−6x−3. Verification f=(5x−2)(x²+2)−6x−3; expand 5x³−2x²+10x−4−6x−3=f. R1 p325 example actual r=−3x+5 and g=x²+1, but equation (1) prints +3x+5; a later sentence calls g=x²+2. Correct by expansion: (4x−3)(x²+1)+(−3x+5)=4x³−3x²+x+2. This is a source correction, not reproduction of problem set. 
   
Remainder theorem: divide f by x−c ⇒ f=q(x)(x−c)+r, where deg r<1 ⇒ r constant or0. Evaluate at x=c ⇒r=f(c). Thus root iff remainder0 ⇒ factor theorem alternate. Example f=2x³+x−4 and c=−1 gives r=−7; divide by x+1, q=2x²−2x+3; verify (x+1)q−7=f. 
   
For nonzero divisor polynomial, rational function f/g natural domain excludes roots of g. Division f=qg+r gives $f/g=q+r/g$ only on original domain. If cancellation removes roots, simplified polynomial/quotient may have larger natural domain, but original remains excluded. Example (x²−4)/(x−2)=x+2 on x≠2, not same as x+2 all real. 
   
Common denominator method: R=f/g,S=u/v, domain g≠0,v≠0. Sum (fv+ug)/(gv). Can use polynomial LCD when factor common, but full product also valid; preserve restrictions. Example $R=(x^2+1)/(x-3)$, S=(2x−1)/(x+2) ⇒ numerator (x²+1)(x+2)+(2x−1)(x−3)=x³+2x²+x+2+2x²−7x+3=x³+4x²−6x+5, denominator (x−3)(x+2), domain x≠3,−2. If denominators x²+1, no real exclusions; coefficients real, complex roots irrelevant to real domain. Mixed higher-degree numerator, x² denominator, nonmonic 3x+... all handled by same formula. 

## 5. Grafik fungsi dan sign chart

Graph f:D→R = set of (x,f(x)) for x∈D. Every vertical line crosses at most one graph point. Restricted domain means graph no values outside. Parabola, trig, reciprocal from earlier chapters. 
   
For f(x)=k/x² with k>0, x>0, decreasing; as x approaches0 positive large, as x→∞ tends0. If full domain nonzero, even, both positive branches. Model inverse-square magnitude uses distance d>0: units of coefficient depend quantity*d², no claim all physical laws share formula. f=1/x³ odd, signs same x; decreasing on each branch, asymptotes x=0,y=0.

For −1/x³ signs reversed, increasing on branch. f=−1/(x−h)² nonpositive (strict negative domain x≠h), vertical asymptote h, horizontal0, both branches below.
   
Shift trig: f(x)=sin(x−a) translates graph to right by a. Why? Let X=x−a, y=sin X ⇒x=X+a. Negative a shifts left. Cos analogous. sin(x−π)=−sinx, cos(x−π)=−cosx; sin(x−π/4) phase shift, same period and amplitude. Do not confuse right shift with multiplying frequency. 
   
Absolute value graph f=|x−h|+k is V-shape vertex(h,k), slopes −1 left,+1 right. f=−|x| opens down. Mixed f=x+|x| equals 0 if x≤0,2x if x≥0; piecewise branches meet at0. x−|x| equals2x if x≤0,0 if x≥0; |x|−x equals−2x if x≤0,0 if x≥0. −x+|x| same latter. Const shift k sign; f=−2+|x| vertex(0,−2); x→x+h moves left h. Use definitions, not drawing guessing. 
   
For f=(x−r)(x−s), r<s, roots r,s. Sign chart: x<r two negatives product+, r<x<s positive*negative−, x>s ++. At roots0. For leading coefficient negative reverse signs; if repeated root r=s, (x−r)²≥0 and touches x-axis no crossing.

Vertex((r+s)/2,−(s−r)²/4) for leading1 (complete square). y-intercept rs. Example (x+3)(x−2): roots −3,2, vertex(−1/2,−25/4), f(0)=−6, signs +/−/+. This gives quick shape before exact sample. With repeated root e.g. (x+4)² no sign change.

Higher-degree repeated root parity decides sign change (odd crosses, even touches in generic isolated root).
   
Floor ⌊x⌋ greatest integer ≤x (not trunc toward0). For x∈[n,n+1), floor=n. Examples floor 2.8=2, floor−2.1=−3, floor−2=−2; graph staircase horizontal segments left endpoint closed right endpoint open. ⌊x⌋+1 shifts up1; ⌊x+1⌋ shifts left1 and identity ⌊x+1⌋=⌊x⌋+1 for integer shift; prove via n≤x<n+1. Similarly ⌊x+2⌋=⌊x⌋+2. 
Fractional part frac(x)=x−⌊x⌋∈[0,1), period1: x=n+t, t∈[0,1). Graph sawtooth slope+1 each branch, jumps to0 at integer; for x negative frac positive (e.g. −2.1−(−3)=0.9). ⌊x⌋−x=−frac(x) range(−1,0], slope−1 branches. ⌊x⌋+x =2n+t on branch x∈[n,n+1), slope1 with jumps of size1 at integers, not period1 (f(x+1)=f(x)+2). Graph endpoint open/closed important.
   
![Grafik piecewise, floor dan fractional part](assets/function-piecewise.svg)
   
## 6. Latihan bertingkat

1. f(x)=x^2+2x−2, cari f(-6) dan f(−(-6)).
2. f(x)=2x^2+x−1, cari f(-5/2) dan f(−(-5/2)).
3. f(x)=3x^2, cari f(-4/3) dan f(−(-4/3)).
4. f(x)=x^2−x+1, cari f(-3) dan f(−(-3)).
5. f(x)=2x^2−2x−2, cari f(-1) dan f(−(-1)).
6. f(x)=3x^2+2x−1, cari f(-1/3) dan f(−(-1/3)).
7. f(x)=x^2+x, cari f(0) dan f(−(0)).
8. f(x)=2x^2+1, cari f(1/2) dan f(−(1/2)).
9. f(x)=3x^2−x−2, cari f(2/3) dan f(−(2/3)).
10. f(x)=x^2−2x−1, cari f(3) dan f(−(3)).
11. f(x)=2x^2+2x, cari f(2) dan f(−(2)).
12. f(x)=3x^2+x+1, cari f(5/3) dan f(−(5/3)).
13. f(x)=x+|x|,g=x−|x|; nilai pada -6.
14. f(x)=x+|x|,g=x−|x|; nilai pada -5.
15. f(x)=x+|x|,g=x−|x|; nilai pada -4.
16. f(x)=x+|x|,g=x−|x|; nilai pada -3.
17. f(x)=x+|x|,g=x−|x|; nilai pada -2.
18. f(x)=x+|x|,g=x−|x|; nilai pada -1.
19. f(x)=x+|x|,g=x−|x|; nilai pada 0.
20. f(x)=x+|x|,g=x−|x|; nilai pada 1.
21. f(x)=x+|x|,g=x−|x|; nilai pada 2.
22. f(x)=x+|x|,g=x−|x|; nilai pada 3.
23. f(x)=x+|x|,g=x−|x|; nilai pada 4.
24. f(x)=x+|x|,g=x−|x|; nilai pada 5.
25. Domain 1/(x²−25) dan nilai at 6.
26. Domain 1/(x²−16) dan nilai at 5.
27. Domain 1/(x²−9) dan nilai at 4.
28. Domain 1/(x²−4) dan nilai at 3.
29. Domain 1/(x²−1) dan nilai at 2.
30. Domain 1/(x²−0) dan nilai at 1.
31. Domain 1/(x²−1) dan nilai at 2.
32. Domain 1/(x²−4) dan nilai at 3.
33. Domain 1/(x²−9) dan nilai at 4.
34. Domain 1/(x²−16) dan nilai at 5.
35. Domain 1/(x²−25) dan nilai at 6.
36. Domain 1/(x²−36) dan nilai at 7.
37. Dekomposisi even/odd f=−x^3+2x^2−2x−3.
38. Dekomposisi even/odd f=x^4+x^2−x−2.
39. Dekomposisi even/odd f=x^3−1.
40. Dekomposisi even/odd f=x^4+2x^3+2x^2+x.
41. Dekomposisi even/odd f=−x^3+x^2+2x+1.
42. Dekomposisi even/odd f=x^4−2x+2.
43. Dekomposisi even/odd f=x^3+2x^2−x+3.
44. Dekomposisi even/odd f=x^4+2x^3+x^2+4.
45. Dekomposisi even/odd f=−x^3+x+5.
46. Dekomposisi even/odd f=x^4+2x^2+2x+6.
47. Dekomposisi even/odd f=x^3+x^2−2x+7.
48. Dekomposisi even/odd f=x^4+2x^3−x+8.
49. f=x^2−2x−3,g=x^2−2x−1. Deg product and leading coefficient.
50. f=2x^3−x−2,g=x^2−2x. Deg product and leading coefficient.
51. f=3x^4+2x^3+x^2−1,g=x^2−2x+1. Deg product and leading coefficient.
52. f=4x^5−3x^4+3x^3+2x^2+x,g=x^2−2x−1. Deg product and leading coefficient.
53. f=5x^2+2x+1,g=x^2−2x. Deg product and leading coefficient.
54. f=x^3−3x^2+3x+2,g=x^2−2x+1. Deg product and leading coefficient.
55. f=2x^4−x^3−2x^2−3x+3,g=x^2−2x−1. Deg product and leading coefficient.
56. f=3x^5+x^4−x^2−2x−3,g=x^2−2x. Deg product and leading coefficient.
57. f=4x^2−x−2,g=x^2−2x+1. Deg product and leading coefficient.
58. f=5x^3+x^2−1,g=x^2−2x−1. Deg product and leading coefficient.
59. f=x^4+3x^3+2x^2+x,g=x^2−2x. Deg product and leading coefficient.
60. f=2x^5−2x^4−3x^3+3x^2+2x+1,g=x^2−2x+1. Deg product and leading coefficient.
61. f=x^3+8x^2+11x−6; test root c=-6, factor.
62. f=2x^3+11x^2+5x; test root c=-5, factor.
63. f=3x^3+12x^2+x+4; test root c=-4, factor.
64. f=x^3+5x^2+8x+6; test root c=-3, factor.
65. f=2x^3+5x^2+x−2; test root c=-2, factor.
66. f=3x^3+3x^2; test root c=-1, factor.
67. f=x^3+2x^2+x; test root c=0, factor.
68. f=2x^3−x^2+x−2; test root c=1, factor.
69. f=3x^3−6x^2−x+2; test root c=2, factor.
70. f=x^3−x^2−6x; test root c=3, factor.
71. f=2x^3−7x^2−3x−4; test root c=4, factor.
72. f=3x^3−15x^2+2x−10; test root c=5, factor.
73. Quadratic x^2+4x−12; roots and factors.
74. Quadratic 2x^2+4x−30; roots and factors.
75. Quadratic 3x^2−48; roots and factors.
76. Quadratic 4x^2−8x−60; roots and factors.
77. Quadratic x^2−4x−12; roots and factors.
78. Quadratic 2x^2−2x−4; roots and factors.
79. Quadratic 3x^2−9x; roots and factors.
80. Quadratic 4x^2−20x+16; roots and factors.
81. Quadratic x^2−7x+10; roots and factors.
82. Quadratic 2x^2−18x+36; roots and factors.
83. Quadratic 3x^2−18x+24; roots and factors.
84. Quadratic 4x^2−32x+60; roots and factors.
85. Long division 4x^3−x−2 by x−2.
86. Long division 3x^4−x^3+x^2+x+2 by x^2−1.
87. Long division 4x^3−x by x^2+1.
88. Long division 3x^4−x^3+x^2−x+4 by x^2−x.
89. Long division 4x^3−x+2 by x^2−x+1.
90. Long division 3x^4−x^3+x^2+2x+6 by x^2+x−1.
91. Long division 4x^3−x+4 by x^3+2.
92. Long division 3x^4−x^3+x^2+8 by x^3−x+1.
93. Long division 4x^3−x+6 by x^3−1.
94. Long division 3x^4−x^3+x^2−2x+10 by x^2−5.
95. Long division 4x^3−x+8 by x+2.
96. Long division 3x^4−x^3+x^2+x+12 by 3x+1.
97. Long division 4x^3−x+10 by 4x+6.
98. Long division 3x^4−x^3+x^2−x+14 by x^4−x^2+1.
99. Long division 4x^3−x+12 by x^3−5x.
100. Long division 3x^4−x^3+x^2+2x+16 by x^3−2x^2.
101. Long division 4x^3−x+14 by x−2.
102. Long division 3x^4−x^3+x^2+18 by x^2−1.
103. Long division 4x^3−x+16 by x^2+1.
104. Long division 3x^4−x^3+x^2−2x+20 by x^2−x.
105. Long division 4x^3−x+18 by x^2−x+1.
106. Long division 3x^4−x^3+x^2+x+22 by x^2+x−1.
107. Long division 4x^3−x+20 by x^3+2.
108. Long division 3x^4−x^3+x^2−x+24 by x^3−x+1.
109. Long division 4x^3−x+22 by x^3−1.
110. Long division 3x^4−x^3+x^2+2x+26 by x^2−5.
111. Long division 4x^3−x+24 by x+2.
112. Long division 3x^4−x^3+x^2+28 by 3x+1.
113. Long division 4x^3−x+26 by 4x+6.
114. Long division 3x^4−x^3+x^2−2x+30 by x^4−x^2+1.
115. Long division 4x^3−x+28 by x^3−5x.
116. Long division 3x^4−x^3+x^2+x+32 by x^3−2x^2.
117. Remainder 3x^3−2x^2+x−4 divided by x−(-2).
118. Remainder 3x^3−2x^2+x−3 divided by x−(-1).
119. Remainder 3x^3−2x^2+x−2 divided by x−(0).
120. Remainder 3x^3−2x^2+x−1 divided by x−(1).
121. Remainder 3x^3−2x^2+x divided by x−(2).
122. Remainder 3x^3−2x^2+x+1 divided by x−(-2).
123. Remainder 3x^3−2x^2+x+2 divided by x−(-1).
124. Remainder 3x^3−2x^2+x+3 divided by x−(0).
125. Remainder 3x^3−2x^2+x+4 divided by x−(1).
126. Remainder 3x^3−2x^2+x+5 divided by x−(2).
127. Remainder 3x^3−2x^2+x+6 divided by x−(-2).
128. Remainder 3x^3−2x^2+x+7 divided by x−(-1).
129. Jumlah (x+1)/(x+3) + (−3x+2)/(x−2); domain.
130. Jumlah (4x−2)/(3x+1) + (2x−1)/(2x+4); domain.
131. Jumlah (x^2−2)/(x+2) + (2x^3+3)/(x+1); domain.
132. Jumlah (x^2−2x+1)/(3x−4) + (x+3)/(x^2+2); domain.
133. Jumlah (x^3+1)/(x+4) + (x^4−2)/(3x+1); domain.
134. Jumlah (x^4−1)/(x) + (x−1)/(x^2+2); domain.
135. Jumlah (x^3−2x)/(x^2) + (x^2+1)/(x−2); domain.
136. Jumlah (2x^3−1)/(x^2+2) + (x−3)/(x+3); domain.
137. Jumlah (x+3)/(x+3) + (−3x+2)/(x−2); domain.
138. Jumlah (4x)/(3x+1) + (2x−1)/(2x+4); domain.
139. Jumlah (x^2)/(x+2) + (2x^3+3)/(x+1); domain.
140. Jumlah (x^2−2x+3)/(3x−4) + (x+3)/(x^2+2); domain.
141. Jumlah (x^3+3)/(x+4) + (x^4−2)/(3x+1); domain.
142. Jumlah (x^4+1)/(x) + (x−1)/(x^2+2); domain.
143. Jumlah (x^3−2x+2)/(x^2) + (x^2+1)/(x−2); domain.
144. Jumlah (2x^3+1)/(x^2+2) + (x−3)/(x+3); domain.
145. Sketch f=|x−(-5)|+(-2).
146. Sketch f=|x−(-4)|+(-1).
147. Sketch f=|x−(-3)|+(0).
148. Sketch f=|x−(-2)|+(1).
149. Sketch f=|x−(-1)|+(-2).
150. Sketch f=|x−(0)|+(-1).
151. Sketch f=|x−(1)|+(0).
152. Sketch f=|x−(2)|+(1).
153. Sketch f=|x−(3)|+(-2).
154. Sketch f=|x−(4)|+(-1).
155. Sketch f=(x−(-5))(x−(-4)); roots, signs, vertex.
156. Sketch f=(x−(-4))(x−(-2)); roots, signs, vertex.
157. Sketch f=(x−(-3))(x−(0)); roots, signs, vertex.
158. Sketch f=(x−(-2))(x−(2)); roots, signs, vertex.
159. Sketch f=(x−(-1))(x−(0)); roots, signs, vertex.
160. Sketch f=(x−(0))(x−(2)); roots, signs, vertex.
161. Sketch f=(x−(1))(x−(4)); roots, signs, vertex.
162. Sketch f=(x−(2))(x−(6)); roots, signs, vertex.
163. Sketch f=(x−(3))(x−(4)); roots, signs, vertex.
164. Sketch f=(x−(4))(x−(6)); roots, signs, vertex.
165. Sketch f=1/(x−(-4))^2+(-1).
166. Sketch f=−1/(x−(-3))^3+(0).
167. Sketch f=1/(x−(-2))^2+(1).
168. Sketch f=−1/(x−(-1))^3+(-1).
169. Sketch f=1/(x−(0))^2+(0).
170. Sketch f=−1/(x−(1))^3+(1).
171. Sketch f=1/(x−(2))^2+(-1).
172. Sketch f=−1/(x−(3))^3+(0).
173. Domain ∛x and ∜x; ∛−64,∜81.
174. 1/x at 2/5 and −3/4.
175. Domain √(x−4)/(x+2).
176. Rule 0 if rational, 1 otherwise a function?
177. Parity x,x²,x³,|x|.
178. Parity 1/x and extension f(0)=0.
179. Parity sin,cos,tan,cot,sin²,cos²,tan².
180. Prove even+odd decomposition unique.
181. Prove two odds sum odd; two evens sum even.
182. Proof product odd·odd even, odd·even odd, even·even even.
183. Proof distributivity pointwise.
184. Nonzero polynomial deg n has more than n roots?
185. Degree zero polynomial?
186. Cubic factors into nonconstant real polys implies real root.
187. Examples degree2/3/4 with 0/1/0 real roots.
188. Monic integer poly integer root c≠0 divides a0, proof.
189. Roots x^n−1 and x^n+1,n≥1.
190. Proof x^n−1 factor x−1 sum powers.
191. Why compare coefficients if equal for every x?
192. Why division terminates?
193. Why q,r unique?
194. Graph x+|x|,x−|x|.
195. Graph −x+|x| and |x|−x.
196. Graph −2+|x|.
197. Graph sin(x−π),cos(x−π).
198. Graph sin(x−π/4),cos(x−π/4).
199. Graph x(x+4).
200. Graph (x−3)².
201. Graph floor⌊x⌋; −2.1,3.7.
202. Graph ⌊x⌋+1 and ⌊x+1⌋.
203. Graph ⌊x+2⌋.
204. Graph x−⌊x⌋ and ⌊x⌋−x.
205. Graph x+⌊x⌋.
206. Original denominator root canceled: restore x?
207. Inverse-square magnitude k/x² x>0 vs full domain.
208. Factor 2x²−3x−1 over reals.
209. Factor 3x²−2x−4 over reals.
210. Factor x²−6x+9.
211. Can 2x²+x+4 factor into real linear factors?
212. Sketch y=1/x³ and y=−1/x³.
213. Sketch y=−1/x² and y=−1/(x−3)².
214. Evaluate f=2x+x²−5 at ±2.
215. Give one example of nonformula data table & domain.

## 7. Pembahasan latihan

1. 22,46.
2. 9,14.
3. 16/3,16/3.
4. 13,7.
5. 2,-2.
6. -4/3,0.
7. 0,0.
8. 3/2,3/2.
9. -4/3,0.
10. 2,14.
11. 12,4.
12. 11,23/3.
13. f=0,g=-12.
14. f=0,g=-10.
15. f=0,g=-8.
16. f=0,g=-6.
17. f=0,g=-4.
18. f=0,g=-2.
19. f=0,g=0.
20. f=2,g=0.
21. f=4,g=0.
22. f=6,g=0.
23. f=8,g=0.
24. f=10,g=0.
25. x≠±5; f=1/11.
26. x≠±4; f=1/9.
27. x≠±3; f=1/7.
28. x≠±2; f=1/5.
29. x≠±1; f=1/3.
30. x≠0; f=1.
31. x≠±1; f=1/3.
32. x≠±2; f=1/5.
33. x≠±3; f=1/7.
34. x≠±4; f=1/9.
35. x≠±5; f=1/11.
36. x≠±6; f=1/13.
37. even 2x^2−3, odd −x^3−2x.
38. even x^4+x^2−2, odd −x.
39. even −1, odd x^3.
40. even x^4+2x^2, odd 2x^3+x.
41. even x^2+1, odd −x^3+2x.
42. even x^4+2, odd −2x.
43. even 2x^2+3, odd x^3−x.
44. even x^4+x^2+4, odd 2x^3.
45. even 5, odd −x^3+x.
46. even x^4+2x^2+6, odd 2x.
47. even x^2+7, odd x^3−2x.
48. even x^4+8, odd 2x^3−x.
49. degree 4, lead 1.
50. degree 5, lead 2.
51. degree 6, lead 3.
52. degree 7, lead 4.
53. degree 4, lead 5.
54. degree 5, lead 1.
55. degree 6, lead 2.
56. degree 7, lead 3.
57. degree 4, lead 4.
58. degree 5, lead 5.
59. degree 6, lead 1.
60. degree 7, lead 2.
61. f(c)=0; (x−(-6))(x^2+2x−1).
62. f(c)=0; (x−(-5))(2x^2+x).
63. f(c)=0; (x−(-4))(3x^2+1).
64. f(c)=0; (x−(-3))(x^2+2x+2).
65. f(c)=0; (x−(-2))(2x^2+x−1).
66. f(c)=0; (x−(-1))(3x^2).
67. f(c)=0; (x−(0))(x^2+2x+1).
68. f(c)=0; (x−(1))(2x^2+x+2).
69. f(c)=0; (x−(2))(3x^2−1).
70. f(c)=0; (x−(3))(x^2+2x).
71. f(c)=0; (x−(4))(2x^2+x+1).
72. f(c)=0; (x−(5))(3x^2+2).
73. Roots -6,2; 1(x−(-6))(x−(2)).
74. Roots -5,3; 2(x−(-5))(x−(3)).
75. Roots -4,4; 3(x−(-4))(x−(4)).
76. Roots -3,5; 4(x−(-3))(x−(5)).
77. Roots -2,6; 1(x−(-2))(x−(6)).
78. Roots -1,2; 2(x−(-1))(x−(2)).
79. Roots 0,3; 3(x−(0))(x−(3)).
80. Roots 1,4; 4(x−(1))(x−(4)).
81. Roots 2,5; 1(x−(2))(x−(5)).
82. Roots 3,6; 2(x−(3))(x−(6)).
83. Roots 4,2; 3(x−(4))(x−(2)).
84. Roots 5,3; 4(x−(5))(x−(3)).
85. q=4x^2+8x+15,r=28; f=qg+r, deg r smaller or zero.
86. q=3x^2−x+4,r=6; f=qg+r, deg r smaller or zero.
87. q=4x,r=−5x; f=qg+r, deg r smaller or zero.
88. q=3x^2+2x+3,r=2x+4; f=qg+r, deg r smaller or zero.
89. q=4x+4,r=−x−2; f=qg+r, deg r smaller or zero.
90. q=3x^2−4x+8,r=−10x+14; f=qg+r, deg r smaller or zero.
91. q=4,r=−x−4; f=qg+r, deg r smaller or zero.
92. q=3x−1,r=4x^2−4x+9; f=qg+r, deg r smaller or zero.
93. q=4,r=−x+10; f=qg+r, deg r smaller or zero.
94. q=3x^2−x+16,r=−7x+90; f=qg+r, deg r smaller or zero.
95. q=4x^2−8x+15,r=−22; f=qg+r, deg r smaller or zero.
96. q=x^3−2/3x^2+5/9x+4/27,r=320/27; f=qg+r, deg r smaller or zero.
97. q=x^2−3/2x+2,r=−2; f=qg+r, deg r smaller or zero.
98. q=3,r=−x^3+4x^2−x+11; f=qg+r, deg r smaller or zero.
99. q=4,r=19x+12; f=qg+r, deg r smaller or zero.
100. q=3x+5,r=11x^2+2x+16; f=qg+r, deg r smaller or zero.
101. q=4x^2+8x+15,r=44; f=qg+r, deg r smaller or zero.
102. q=3x^2−x+4,r=−x+22; f=qg+r, deg r smaller or zero.
103. q=4x,r=−5x+16; f=qg+r, deg r smaller or zero.
104. q=3x^2+2x+3,r=x+20; f=qg+r, deg r smaller or zero.
105. q=4x+4,r=−x+14; f=qg+r, deg r smaller or zero.
106. q=3x^2−4x+8,r=−11x+30; f=qg+r, deg r smaller or zero.
107. q=4,r=−x+12; f=qg+r, deg r smaller or zero.
108. q=3x−1,r=4x^2−5x+25; f=qg+r, deg r smaller or zero.
109. q=4,r=−x+26; f=qg+r, deg r smaller or zero.
110. q=3x^2−x+16,r=−3x+106; f=qg+r, deg r smaller or zero.
111. q=4x^2−8x+15,r=−6; f=qg+r, deg r smaller or zero.
112. q=x^3−2/3x^2+5/9x−5/27,r=761/27; f=qg+r, deg r smaller or zero.
113. q=x^2−3/2x+2,r=14; f=qg+r, deg r smaller or zero.
114. q=3,r=−x^3+4x^2−2x+27; f=qg+r, deg r smaller or zero.
115. q=4,r=19x+28; f=qg+r, deg r smaller or zero.
116. q=3x+5,r=11x^2+x+32; f=qg+r, deg r smaller or zero.
117. r=f(-2)=-38, q=3x^2−8x+17.
118. r=f(-1)=-9, q=3x^2−5x+6.
119. r=f(0)=-2, q=3x^2−2x+1.
120. r=f(1)=1, q=3x^2+x+2.
121. r=f(2)=18, q=3x^2+4x+9.
122. r=f(-2)=-33, q=3x^2−8x+17.
123. r=f(-1)=-4, q=3x^2−5x+6.
124. r=f(0)=3, q=3x^2−2x+1.
125. r=f(1)=6, q=3x^2+x+2.
126. r=f(2)=23, q=3x^2+4x+9.
127. r=f(-2)=-28, q=3x^2−8x+17.
128. r=f(-1)=1, q=3x^2−5x+6.
129. (−2x^2−8x+4)/(x^2+x−6); x+3≠0 dan x−2≠0.
130. (14x^2+11x−9)/(6x^2+14x+4); 3x+1≠0 dan 2x+4≠0.
131. (2x^4+5x^3+x^2+x+4)/(x^2+3x+2); x+2≠0 dan x+1≠0.
132. (x^4−2x^3+6x^2+x−10)/(3x^3−4x^2+6x−8); 3x−4≠0 dan x^2+2≠0.
133. (x^5+7x^4+x^3+x−7)/(3x^2+13x+4); x+4≠0 dan 3x+1≠0.
134. (x^6+2x^4−x−2)/(x^3+2x); x≠0 dan x^2+2≠0.
135. (2x^4−2x^3−x^2+4x)/(x^3−2x^2); x^2≠0 dan x−2≠0.
136. (2x^4+7x^3−3x^2+x−9)/(x^3+3x^2+2x+6); x^2+2≠0 dan x+3≠0.
137. (−2x^2−6x)/(x^2+x−6); x+3≠0 dan x−2≠0.
138. (14x^2+15x−1)/(6x^2+14x+4); 3x+1≠0 dan 2x+4≠0.
139. (2x^4+5x^3+x^2+3x+6)/(x^2+3x+2); x+2≠0 dan x+1≠0.
140. (x^4−2x^3+8x^2+x−6)/(3x^3−4x^2+6x−8); 3x−4≠0 dan x^2+2≠0.
141. (x^5+7x^4+x^3+7x−5)/(3x^2+13x+4); x+4≠0 dan 3x+1≠0.
142. (x^6+2x^4+2x^2−x+2)/(x^3+2x); x≠0 dan x^2+2≠0.
143. (2x^4−2x^3−x^2+6x−4)/(x^3−2x^2); x^2≠0 dan x−2≠0.
144. (2x^4+7x^3−3x^2+3x−3)/(x^3+3x^2+2x+6); x^2+2≠0 dan x+3≠0.
145. V vertex(-5,-2), slopes −1,+1; range [-2,∞).
146. V vertex(-4,-1), slopes −1,+1; range [-1,∞).
147. V vertex(-3,0), slopes −1,+1; range [0,∞).
148. V vertex(-2,1), slopes −1,+1; range [1,∞).
149. V vertex(-1,-2), slopes −1,+1; range [-2,∞).
150. V vertex(0,-1), slopes −1,+1; range [-1,∞).
151. V vertex(1,0), slopes −1,+1; range [0,∞).
152. V vertex(2,1), slopes −1,+1; range [1,∞).
153. V vertex(3,-2), slopes −1,+1; range [-2,∞).
154. V vertex(4,-1), slopes −1,+1; range [-1,∞).
155. Roots -5,-4, +outside −between; vertex(-9/2,-1/4), intercept 20.
156. Roots -4,-2, +outside −between; vertex(-3,-1), intercept 8.
157. Roots -3,0, +outside −between; vertex(-3/2,-9/4), intercept 0.
158. Roots -2,2, +outside −between; vertex(0,-4), intercept -4.
159. Roots -1,0, +outside −between; vertex(-1/2,-1/4), intercept 0.
160. Roots 0,2, +outside −between; vertex(1,-1), intercept 0.
161. Roots 1,4, +outside −between; vertex(5/2,-9/4), intercept 4.
162. Roots 2,6, +outside −between; vertex(4,-4), intercept 12.
163. Roots 3,4, +outside −between; vertex(7/2,-1/4), intercept 12.
164. Roots 4,6, +outside −between; vertex(5,-1), intercept 24.
165. Domain x≠-4; asymptote x=-4,y=-1; above horizontal asymptote, symmetric.
166. Domain x≠-3; asymptote x=-3,y=0; opposite signs relative center, increasing branches.
167. Domain x≠-2; asymptote x=-2,y=1; above horizontal asymptote, symmetric.
168. Domain x≠-1; asymptote x=-1,y=-1; opposite signs relative center, increasing branches.
169. Domain x≠0; asymptote x=0,y=0; above horizontal asymptote, symmetric.
170. Domain x≠1; asymptote x=1,y=1; opposite signs relative center, increasing branches.
171. Domain x≠2; asymptote x=2,y=-1; above horizontal asymptote, symmetric.
172. Domain x≠3; asymptote x=3,y=0; opposite signs relative center, increasing branches.
173. R,[0,∞); −4,3.
174. 5/2,−4/3.
175. [4,∞), denominator exclusion −2 already outside.
176. Yes, unique output for all real inputs.
177. Odd x,x³; even x²,|x|.
178. Both odd on respective domains.
179. Odd sin,tan,cot; even cos and squares.
180. Sum difference f(x)±f(−x) forces e,o.
181. Signs at −x both reversed or both maintained.
182. Multiply signs at −x.
183. Expand (f(x)+g(x))h(x) for all x, gives fh+gh.
184. No, factor distinct roots successively, degree decreases.
185. Undefined; nonzero constant degree0.
186. Degrees sum3, one linear factor.
187. x²+2,x(x²+2),x⁴+2.
188. Move a0, factor c on other terms.
189. First odd n 1, even ±1; second odd −1, even none.
190. Expand telescoping.
191. Difference infinite roots; nonzero polynomial contradiction.
192. Degree remainder strictly decreases.
193. (q−q')g=r'−r, unequal degree bounds contradiction.
194. 0 left/2x right; 2x left/0 right.
195. −2x left,0 right.
196. V vertex(0,−2).
197. Right shiftπ, negated originals.
198. Right shiftπ/4, period2π amplitude1.
199. Roots−4,0, vertex(−2,−4), positive outside.
200. Vertex(3,0), touches axis nonnegative.
201. −3,3; horizontal left closed right open.
202. Same, upward1 or left1.
203. Floor+2.
204. Sawtooth period1, ranges[0,1) and(−1,0].
205. On [n,n+1), y=x+n, slope1 jumps1, not periodic.
206. No; may define extension separately.
207. Magnitude positive decreasing x>0; full even, x≠0.
208. Roots (3±√17)/4, f=2(x−(3+√17)/4)(x−(3−√17)/4).
209. Roots (1±√13)/3; f=3 times both linear factors.
210. (x−3)², repeated root.
211. Δ=1−32<0, no.
212. Asymptotes x=0,y=0; first odd same signs/decreasing branches, second opposite signs/increasing.
213. Both below horizontal0; vertical asymptotes 0 and3, each symmetric about its vertical asymptote.
214. f(2)=3, f(−2)=−5.
215. t∈{0,2,5}, f(0)=1,f(2)=4,f(5)=9, other data undefined.

## 8. Evaluasi mandiri

Target 20/25. Nyatakan domain dan codomain, prove with actual rules, verify qg+r, mark endpoints on graph.

1. Function f(x)=1/(x²−4), domain and f(3).
2. ∜(−16) real? ∛(−27)?
3. Evaluate f(x)=x²+|x| at −3.
4. Distinguish f and f(x).
5. For f(x)=x²+x, even and odd components.
6. Function defined all real, odd and even simultaneously?
7. Parity tan²x and sinx.
8. Polynomial f=5x⁴−2x²+1, coefficient list.
9. f and g degree3/5 nonzero, deg product?
10. Does polynomial of degree4 need four distinct real roots?
11. f=x³−4x, root factorization.
12. f=x²−2x−1, real factorization.
13. Integer monic polynomial constant6, candidates nonzero integer roots?
14. Real roots x⁶+1; x⁷+1.
15. Divide 2x³+x²+3 by x²+1.
16. Remainder x³−2x+1 by x−2.
17. Prove polynomial division uniqueness.
18. Sum 1/(x−1)+1/(x+1).
19. Simplify (x²−9)/(x−3).
20. Sketch y=|x+2|−1, vertex.
21. Sketch y=(x−1)(x+2), signs roots.
22. floor−1.2 and fractional part.
23. Graph floor x−x range and period.
24. Graph cos(x−π/4) compared cosx.
25. Why polynomial representation unique over R?

## 9. Pembahasan evaluasi dan audit

1. R\{−2,2}, f(3)=1/5.
2. Undefined real; −3.
3. 12.
4. f entire function, f(x) value at x.
5. x² and x.
6. Only zero function.
7. Even on domain, odd on R.
8. [5,0,−2,0,1], degree4.
9. 8.
10. No, e.g. x⁴+1 none.
11. x(x−2)(x+2), roots−2,0,2.
12. (x−(1+√2))(x−(1−√2)).
13. ±1,±2,±3,±6; test.
14. None; −1.
15. q=2x+1,r=−2x+2.
16. f(2)=5.
17. (q−q')g=r'−r; degrees contradiction if q−q' nonzero.
18. 2x/(x²−1), exclude±1.
19. x+3 only x≠3.
20. (−2,−1), V opening up.
21. −2,1; positive outside, negative inside; vertex(−1/2,−9/4).
22. −2;0.8.
23. (−1,0], period1.
24. Shift rightπ/4, period/amplitude unchanged.
25. Difference vanishes infinitely, nonzero root bound contradicts.

**Audit:** R1 §§13.1–13.3 (pp313–333) full. Function definitions, arbitrary/data/domain, pointwise laws and parity proofs; polynomial degree, shifted-power factor theorem, root bound and uniqueness, leading coefficient, rational roots, quadratics real-irrational/repeated/no real, nth ±1, Euclidean division with exact rational coefficients and identity/remainder, rational sums all eight families; graph all reciprocal/trig/abs/factored/floor variants.

Printed typos distributivity fh+fg p316, coefficient −7 p322 and remainder +3x p325 resolved. Original examples and exercises, not reproducing source sets. Exponential/log reserved next chapter.
