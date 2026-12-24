# Bab 12.2 — Pemetaan umum, komposisi, invers dan permutasi

**Sumber:** R1 Bab 14 §§1–3 hlm.345–374 sampai Bab15. Ini memperluas fungsi real dan isometri menjadi pemetaan himpunan umum, parametrization/region, iterasi, inverse, permutation transpositions/cycles dan parity proof. Semua kelompok latihan akhir termasuk J4/J5/J6, inverse, orbit dan factorial enumeration.

## 1. Pemetaan umum dan citra: jenis input berbeda bukan masalah

| Istilah | Etimologi | Definisi |
|---|---|---|
| Pemetaan | Kiasan peta. | f:S→T, setiap x∈S memiliki tepat satu nilai f(x)∈T. |
| Parametrisasi | Yunani para/metron. | Pemetaan parameter ke titik/objek; image adalah kurva atau region. |
| Prapeta (*preimage*) | *Pre-* sebelum + image. | $f^{-1}(B)=\{x\in S:f(x)\in B\}$ untuk subset target; tidak harus inverse map. |
| Bijeksi | Latin *bi*, dua + akar *jacere*, melempar. | Injektif sekaligus surjektif. |
| Orbit | Latin *orbita*, lintasan. | Set titik yang diperoleh melalui iterasi invertible motion, untuk permutation finite berupa cycle. |
| Siklus | Yunani *kyklos*, lingkaran. | Urutan titik orbit dengan mapping dari setiap titik ke berikutnya, terakhir ke pertama. |
| Transposisi | Latin *transponere*, memindah posisi. | Permutasi yang menukar persis dua label dan menetapkan sisanya. |
| Paritas | Latin *paritas*, kesamaan. | Genap/ganjil jumlah transpositions modulo2. |
| Faktorial | Dari faktor. | n!=n(n−1)…1, 0!=1. |

Jika S,T arbitrary sets, f:S→T memberikan persis satu nilai setiap x; domain S, codomain T. R1 memakai function jika nilai real, sehingga f:R²→R seperti f(x,y)=x²+cos(xy) fungsi dua peubah; mapping R→R² seperti t↦(t,t²) bukan fungsi nilai real menurut convention sumber, meskipun secara modern tetap fungsi. 
Citra subset A⊆S: f(A)={f(x):x∈A}. Beda dengan f(x) satu nilai. Range f(S)⊆T. Prapeta B⊆T: set semua input menuju B; notasi f^{-1}(B) tidak memerlukan invertible f (misalnya x², preimage {4}={−2,2}). Jika inverse exists, preimage singleton corresponds inverse value. Empty image empty; sum/union images f(A∪B)=f(A)∪f(B), intersection hanya subset f(A∩B)⊆f(A)∩f(B), equality if injective; example x²,A={−1},B={1}: image intersection empty but common value1. Ini perluasan dasar.
   
Parametric line t↦P+tA, A≠0, image entire line; t restricted [0,1] segment, t≥0 ray. Circle θ↦(cosθ,sinθ) image unit circle, periodic not injective from R; can restrict θ∈[0,2π) for bijection. θ↦(cos2θ,sin2θ) same image, parameter wraps twice over [0,2π). Radius r positive: (r cosθ,r sinθ); region if radius varies. Mixed stretch θ↦(a cosθ,b sinθ), a,b>0 image ellipse by two directions normalized unit circle. 
   
Other curves: t↦(t²,t³), x=t²≥0,y=t³, relation y²=x³. Conversely for x>0 and y²=x³, t=y/x gives t²=x,t³=y, plus t=0 origin. Curve cusp, not parabola; x increases as |t| grows, not as t increases globally (negative side decreases toward0).

Source p346 says increases with t; clarify. t↦(1−t²,t) image full sideways parabola x=1−y², since t=y any real. t↦(t²,t⁴) gives y=x² with x≥0, only right half parabola; converse choose t=√x. t↦(t⁴,t⁸) likewise right half y=x²; t↦(t²,−t⁴) gives right half downward y=−x².

Distinguish equation from exact image when parameter restricted: must include inequalities and recover parameter.
    
![Parametric curve and polar regions](assets/mapping-parameters.svg)
   
Model coordinate trajectory hypothetical animation: x(t)=ct, y(t)=h−at², h,a,c>0, define t∈[0,√(h/a)] until y=0. Height at t known, solve y=q≥0: t=√((h−q)/a), q≤h. At ground t0=√(h/a); horizontal displacement and distance from origin (x0,0) = c√(h/a) positive.

Eliminating t=x/c yields y=h−(a/c²)x² over 0≤x≤c√(h/a), part of parabola. Example c=4,h=18,a=2, t0=3, x0=12, t at height10 equals2; height0 at t3. Source p347 uses half g and units ft/sec; as model $a=g/2$ if gravity acceleration constant, no drag, horizontal initial velocity. We use hypothetical numerical positions/trajectory to learn parametrization rather than target any object.
Other source family path x=ct,y=h−at³ with t≥0. Example c=2,h=16,a=2; x≥0, y=16−x³/4. t at x-axis =∛8=2, position(4,0). For d units below axis, y=−d ⇒t=∛((h+d)/a), not negative root. At 2 units below, t=∛9; at5 below ∛(21/2); at7 below ∛(23/2). Distance from origin at hit=4; at below axis actual Euclidean distance √(x²+d²), not horizontal coordinate alone. Source p349 uses particle with specified formula; model law assumed, not derived from physical magnets.
   
Polar map F:R²→R², F(r,θ)=(r cosθ,r sinθ). If r allowed all real, negative radius same as positive −r and θ+π; for r≥0,θ∈[0,2π) unique for nonzero points. Origin all θ images. Rectangle in parameter plane r1≤r≤r2, θ1≤θ≤θ2 with 0≤r1<r2,0≤θ1<θ2≤2π: image annular sector between circles radii r1,r2 and the two radial rays, inclusive boundaries. If r1=0, solid sector. If θ range0..π/2, first-quadrant sector; if θ full0..2π and r1>0, full annulus; angle endpoints represent same ray.

Example r1=2,r2=4, θ1=π/6,θ2=2π/3: annular sector crossing y-axis, exact area=(r2²−r1²)(θ2−θ1)/2=12·π/2/2=3π.
Map H(x,y)=(2^y cos x,2^y sin x) (R1 p350): for y fixed c, radius2^c>0, x varies full R ⇒circle; y=3 radius8; y=−4 radius1/16. For x fixed θ, y∈R makes radius2^y all positive ⇒ray direction θ **excluding origin** (no finite y gives radius0).

Examples x=π/4 diagonal first quadrant, x=π/3 ray ratio tan√3, x=−3π/2 equivalent π/2 positive y-axis, x=4π/3 QIII. The domain plane includes x as angle and y exponent, not Cartesian destination coords. Whole image plane except origin, proof via polar and log_2 radius.
   
Distance function d_P:R²→[0,∞), X↦d(X,P), range all nonnegative. Circle radius r is preimage {r}, disk preimage [0,r]. Example d_{(2,−1)}((5,3))=5. Also f(x,y)=x²+cos(xy), at (2,π/2)=4+cosπ=3. Arbitrary association temperature t↦T(t) with domain time. These show target dimension need not match domain.

## 2. Komposisi dan invers dengan domain/kodomain

If f:S→T, g:U→V, T⊆U ensures (g∘f):S→V well-defined. More generally enough f(S)⊆U even if declared T not subset U. If this fails, can restrict S'={x∈S:f(x)∈U}, do **not** claim entire original domain; source p352 sec example reflects restriction.

Example f:R→R,x↦3x−2, g(u)=1/cos u with domain u≠π/2+kπ. Composite g∘f(x)=1/cos(3x−2), domain x≠(2+π/2+kπ)/3. Composition sin(x²) from f square and g sin; f∘g=sin²x, generally different. For f:S→T and identity I_S,I_T, f∘I_S=f=I_T∘f (identity on correct set).

Composition associative: h∘(g∘f)=(h∘g)∘f because h(g(f(x))) every x. Works arbitrary sets with compatible types.
   
Inverse g:T→S is two identities $g∘f=I_S,\ f∘g=I_T$. If inverse exists, injective and surjective: f(x)=f(y) ⇒g values x=y; every z∈T reached by f(g(z)). Conversely if both, unique preimage defines g; then both identities.

Inverse uniqueness if g,h both: g=g∘I_T=g∘(f∘h)=(g∘f)∘h=h. Example square f:(0,∞)→(0,∞) bijective, inverse positive sqrt; [0,∞) variant also bijective; on R square not injective. Exp a^x:R→(0,∞),a>0≠1, inverse log; if declare codomain R, not onto, so inverse as map R→R unavailable. Translation/rotation inverse earlier.
   
Mixed dilation F_{a,b}(x,y)=(ax,by), a,b nonzero. Inverse (u,v)→(u/a,v/b); both directions verified. If either coefficient zero no injectivity. Another f(x,y)=(2x+y,x−3y), solve u=2x+y,v=x−3y. Multiply v by2, subtract from u: u−2v=7y (check 2x+y−(2x−6y)=7y), y=(u−2v)/7, x=(3u+v)/7.

Substitute both identities. In general M=[[a,b],[c,d]], determinant D=ad−bc. If D≠0, inverse (u,v)→((du−bv)/D,(−cu+av)/D). Derive elimination by multiplication and subtraction, no matrix general theory needed. If D=0, either zero matrix or two columns dependent; nonzero kernel vector (b,−a) when first row nonzero, second dot cb−da=−D=0; if first row zero pick perpendicular to second. Then noninjective, no inverse.
   
Cancellation h∘f=h∘g and h invertible ⇒ compose h^{-1} left, f=g. Left cancellation needs injective h; right cancellation for f∘h=g∘h needs h surjective. Inverses of composition reverse order: (f∘g)^{-1}=g^{-1}∘f^{-1}, general list reverse by cancellation adjacent. If every f_i involution f_i²=I and f_1∘...∘f_m∘f=I, compose inverse of product left ⇒f=f_m∘...∘f_1. Do not reorder arbitrary noncommuting functions.

## 3. Iteration of self-mappings, powers and identities

For f:S→S, f^k means composition k times, f^0=I_S. For x fixed f²(x)=f(f(x)), not f(x)². Example f(x)=x+3 ⇒f^k(x)=x+3k; invertible f^{-k}=x−3k. Translation F(X)=X+A ⇒F^k(X)=X+kA for integer k. f(x)=x³ ⇒f^2(x)=x^9,f^3=x^{27},f^k=x^{3^k} (nonnegative k). For negative k, inverse f^{-1}(x)=∛x and iterated root of index3^k, valid all real since odd root. Do not write general negative rational power of negative x without careful convention; root notation handles it. 
   
For m,n≥0, f^{m+n}=f^m∘f^n, grouping iteration. If invertible define f^{-k}=(f^{-1})^k. Cancellation f^k∘f^{-k}=I: base1 definition; induction step f^{k+1}∘f^{-(k+1)}=f∘(f^k∘f^{-k})∘f^{-1}=I. Opposite direction analogous. This proves integer exponent law by signs/length reduction; induction formal chapter16. 
   
If f^m=f^n, invertible, compose f^{-n} ⇒f^{m−n}=I. Example f^4=f ⇒f³=I, not necessarily f=I (3-cycle example). If f^3=f^5=I then f²=I (difference), f^3/f² composition gives f=I. If f^4=f^{11}=I, gcd1 ⇒ f=I via exponent Euclid. If f^n=I, inverse f^{n−1} (if n=1 then f=I, any positive power I). If f,g commute and both invertible, integer powers commute: from fg=gf, multiply by inverses gives relations with inverse; grouping can collect powers. Examples f³g² f^{-2}f⁵g^{-5}=f^6 g^{−3}; f⁴g⁵ f^{-5}g^{-7}g²f²=f¹g^0=f. Only if commute! 
   
For commuting involutions f²=g²=I, (fg)²=f g f g=f²g²=I, thus (fg)^n=I for n even, fg for n odd (integer negative too, because inverse itself). **R1 p359 exercise10 asks to prove (fg)^3=I.** Printed visual confirms; false generally. Counterexample set{1,2}, f swap 1↔2, g=I, commute both squared identity; fg=f≠I, cube f≠I. Correct (fg)^3=fg. If additionally fg=I then cube I. This is logical source audit rather than reproducing false statement.

## 4. Permutations: representation, product and inverse

Let J_n={1,…,n}. A permutation σ:J_n→J_n is injective; because n finite, n distinct values within n labels imply onto ⇒ bijection. We use list [σ(1),σ(2),…,σ(n)] for second row of standard two-row notation. Example σ=[2,4,1,3] on J4: σ(1)=2, σ(2)=4, etc. Invalid [2,2,1,3] repeats output. Identity [1,2,3,4]. 
   
Product στ means σ∘τ, τ done first: (στ)(i)=σ(τ(i)). Example σ=[2,3,1,4], τ=[1,4,3,2]. Compute στ=[2,4,1,3]; τσ=[4,3,1,2] different. Show every i, don't concatenate lists or multiply componentwise. Inverse σ^{-1}(j)=i iff σ(i)=j, so inverse list computed by place index i at slot σ(i). For σ=[2,4,1,3], inverse=[3,1,4,2]; composition both ways identity. Product inverse reverses order, powers from previous. 
   
Transposition (a b) swaps a,b distinct and fixes all others. Square I, inverse itself. R1 uses bracket cycle [a,b]; to avoid ambiguity with whole-image list we use parentheses for cycles. Identity empty product of transpositions (0 factors).

Every permutation can factor into transpositions via fixing labels descending: if σ(n)=k≠n, left-multiply τ_n=(n k), so τ_nσ(n)=n. If already fixed τ_n=I. This leaves remaining labels in J_{n−1} because permutation injective, now fix n−1 similarly without disturbing n.

Continue to 1. Then τ_1…τ_n σ=I ⇒σ=τ_n…τ_1 (reverse inverse; each τ involution). Omit identity factors. Example σ=[4,1,3,2] J4: σ(4)=2, τ4=(4 2), product sends4→4, list[2,1,3,4]. σ'(3)=3 no action; next τ2=(2 1) sends2→2, remainder I.

Hence σ=(4 2)(2 1). Nonunique: insert ττ anywhere to get same permutation with two extra factors. Does this imply parity unique? Need proof below, not assumption from these examples.

## 5. Orbit/cycle decomposition, periods

For any label i, sequence i,σ(i),σ²(i),... cannot all distinct because n finite. If σ^r(i)=σ^s(i), r<s, apply σ^{-r} ⇒σ^{s-r}(i)=i. Choose least positive k with σ^k(i)=i; first k labels distinct, otherwise subtract exponents to deduce smaller positive period. Orbit set {i,…,σ^{k−1}(i)}. Cycle (i σ(i) … σ^{k−1}(i)) maps each to next, last to first; rotating start position same cycle, reversing usually inverse not same. Fixed point length1. 
   
Orbits either equal or disjoint: if σ^r(a)=σ^s(b), then a=σ^{s−r}(b) with inverse allowed, so every iterate of a belongs orbit b (reduce exponent modulo its period); conversely b orbit a. Hence disjoint partitions J_n.

Permutation equals product of disjoint cycles (each acts identity outside support), cycles commute because supports disjoint. Order of cycles not important but order **within** cycle essential. Example σ=[3,5,1,6,2,4,7] on J7 ⇒(1 3)(2 5)(4 6)(7) three transpositions and fixed7.

Period of each moved element2, fixed7 order1. Another σ=[2,3,1,5,6,4,7] ⇒(1 2 3)(4 5 6)(7), each 3-cycle order3. Whole permutation order lcm of cycle lengths including1: σ^m=I iff m divisible by each length. If lengths2 and3, order6; if identity n singletons, order1.
   
A k-cycle (a1 a2 … ak) can express as transpositions (a1 ak)(a1 a_{k-1})…(a1 a2); check rightmost mapping a1→a2, a_j→a_{j+1}, ak→a1. Exactly k−1 factors. Example (1 4 2 6)=(1 6)(1 2)(1 4). This creates an alternative to descending fixing algorithm; if disjoint cycles count c incl fixed, sum(k_i−1)=n−c. 
   
![Cycle split and merge](assets/permutation-cycles.svg)

## 6. Sign theorem and split/merge proof

Let τ=(a b) and multiply on left τσ. This changes only arrows whose targets are a or b: instead of predecessor of a→a, goes to b; predecessor of b→b goes to a. All other arrows unchanged. Two cases:
   
- a,b belong to **same** cycle. Rotate cycle written (a,u1,…,ur,b,v1,…,vs), with either list possibly empty. After τσ, predecessor of b (ur or a if none) now points to a, closing first cycle (a,u1,…,ur). Predecessor of a (vs or b) now points to b, closing second (b,v1,…,vs). Other cycles untouched, count increases1. Examples σ=(1 2 3 4 5), τ=(2 5): σ arrows 1→2 swapped to5,4→5 swapped to2, cycles (1 5)(2 3 4), count1→2.
- a,b belong to **different** cycles (a,u1,…,ur) and (b,v1,…,vs). Swap the two arrows closing them; first cycle goes at predecessor a onward to b then traverses second, predecessor b returns a. Merged cycle (a,u1,…,ur,b,v1,…,vs), count decreases1. Works fixed singleton (empty lists). Example σ=(1 2)(3 4 5), τ=(1 3): product cycle(1 2 3 4 5).
   
Thus left multiplication by any transposition changes orbit count by ±1, regardless which labels and current σ. Start identity with n cycles (all singleton). If σ=τ1…τm, apply τm first, then ...,τ1. After m operations, count c satisfies c−n≡m mod2 because each ±1≡1 mod2. Hence

```math
m\equiv n-c\pmod2.
```

m may differ between decompositions but parity fixed. Define sign $\operatorname{sgn}σ=(-1)^m=(-1)^{n-c}$. Even iff sign+1, odd iff−1. Identity sign+1. Transposition sign−1. Product sign multiplicative: concatenate transposition factorizations, number sums, parity exponent adds; sign inverse same because reverse factors same count. 
   
Example σ=(1 5 2)(3 4)(6) on J6 has c=3, n−c=3 odd, sign−1; transposition representation (1 2)(1 5)(3 4) length3. Counting cycles faster than explicitly forming transpositions for sign, though both can verify.
   
Alternative check via inversion count: list σ(1)…σ(n), count pairs i<j with σ(i)>σ(j). Swapping adjacent **outputs** changes exactly one inversion parity; arbitrary transposition of values can be decomposed into odd number of adjacent swaps (distance d gives 2d−1). Starting identity inversion0, sign=(-1)^{#inversions}. This is independent computational check; no need use it to replace split/merge proof. 
   
For n≥2, number even permutations equals odd: fix transposition τ, map E→odd by σ↦τσ (sign flips). It is bijective because inverse same τ. n=1 only identity even, n=0 empty bijection convention. 
   
Number of permutations J_n is n!, proof: choose image of1 n options, image2 remaining n−1, ...; product n!. R1 asks inductive proof using transposition cosets: assume J_n has n!, extend each σ to fix n+1. Every permutation π of J_{n+1} has π(n+1)=k, if k≠n+1 left-multiply τ_k=(k n+1) so fixes n+1, giving unique extended σ.

Thus π=τσ for k=1..n or τ=I for k=n+1. Different k yield different image of n+1; same k and different σ differ by cancellation, all distinct. Therefore |S_{n+1}|=(n+1)|S_n|=(n+1)! from base n=1. Even/odd each n!/2 for n≥2. This proof recovers actual construction, not assumption group size.
   
## 7. Latihan bertingkat

1. Permutasi σ=[2,4,1,3] J4: transposition factorization, inverse, disjoint cycles, sign and order.
2. Permutasi σ=[1,2,3,4] J4: transposition factorization, inverse, disjoint cycles, sign and order.
3. Permutasi σ=[3,4,2,1] J4: transposition factorization, inverse, disjoint cycles, sign and order.
4. Permutasi σ=[3,4,1,2] J4: transposition factorization, inverse, disjoint cycles, sign and order.
5. Permutasi σ=[2,1,4,3] J4: transposition factorization, inverse, disjoint cycles, sign and order.
6. Permutasi σ=[2,3,4,1] J4: transposition factorization, inverse, disjoint cycles, sign and order.
7. Permutasi σ=[1,3,2,4] J4: transposition factorization, inverse, disjoint cycles, sign and order.
8. Permutasi σ=[2,4,3,1] J4: transposition factorization, inverse, disjoint cycles, sign and order.
9. Permutasi σ=[1,4,3,2] J4: transposition factorization, inverse, disjoint cycles, sign and order.
10. Permutasi σ=[4,1,2,3] J4: transposition factorization, inverse, disjoint cycles, sign and order.
11. Permutasi σ=[4,1,2,5,3] J5: transposition factorization, inverse, disjoint cycles, sign and order.
12. Permutasi σ=[2,4,5,3,1] J5: transposition factorization, inverse, disjoint cycles, sign and order.
13. Permutasi σ=[5,4,1,3,2] J5: transposition factorization, inverse, disjoint cycles, sign and order.
14. Permutasi σ=[4,1,5,3,2] J5: transposition factorization, inverse, disjoint cycles, sign and order.
15. Permutasi σ=[2,1,5,3,4] J5: transposition factorization, inverse, disjoint cycles, sign and order.
16. Permutasi σ=[5,1,4,3,2] J5: transposition factorization, inverse, disjoint cycles, sign and order.
17. Permutasi σ=[4,1,2,3,5] J5: transposition factorization, inverse, disjoint cycles, sign and order.
18. Permutasi σ=[2,4,1,3,5] J5: transposition factorization, inverse, disjoint cycles, sign and order.
19. Permutasi σ=[2,4,1,5,3] J5: transposition factorization, inverse, disjoint cycles, sign and order.
20. Permutasi σ=[2,5,4,3,1] J5: transposition factorization, inverse, disjoint cycles, sign and order.
21. Permutasi σ=[1,5,3,2,4,6] J6: transposition factorization, inverse, disjoint cycles, sign and order.
22. Permutasi σ=[3,6,2,1,4,5] J6: transposition factorization, inverse, disjoint cycles, sign and order.
23. Permutasi σ=[3,6,5,4,1,2] J6: transposition factorization, inverse, disjoint cycles, sign and order.
24. Permutasi σ=[2,5,4,3,6,1] J6: transposition factorization, inverse, disjoint cycles, sign and order.
25. Permutasi σ=[1,6,3,2,5,4] J6: transposition factorization, inverse, disjoint cycles, sign and order.
26. Permutasi σ=[6,4,3,1,2,5] J6: transposition factorization, inverse, disjoint cycles, sign and order.
27. Permutasi σ=[3,2,1,4,5,6] J6: transposition factorization, inverse, disjoint cycles, sign and order.
28. Permutasi σ=[6,4,1,3,2,5] J6: transposition factorization, inverse, disjoint cycles, sign and order.
29. Permutasi σ=[1,6,5,2,3,4] J6: transposition factorization, inverse, disjoint cycles, sign and order.
30. Permutasi σ=[2,4,5,6,3,1] J6: transposition factorization, inverse, disjoint cycles, sign and order.
31. σ=[2,3,1],τ=[2,1,3]. Calculate στ,τσ; commute? sign product.
32. σ=[2,3,1],τ=[2,1,3]. Calculate στ,τσ; commute? sign product.
33. σ=[3,1,2],τ=[2,3,1]. Calculate στ,τσ; commute? sign product.
34. σ=[2,3,1],τ=[2,3,1]. Calculate στ,τσ; commute? sign product.
35. σ=[2,3,1],τ=[2,3,1]. Calculate στ,τσ; commute? sign product.
36. σ=[1,4,3,2],τ=[2,1,4,3]. Calculate στ,τσ; commute? sign product.
37. σ=[3,2,1,4],τ=[2,3,4,1]. Calculate στ,τσ; commute? sign product.
38. σ=[3,4,1,2],τ=[4,1,2,3]. Calculate στ,τσ; commute? sign product.
39. σ=[1,3,2,4],τ=[2,4,3,1]. Calculate στ,τσ; commute? sign product.
40. σ=[1,4,3,2],τ=[2,4,1,3]. Calculate στ,τσ; commute? sign product.
41. σ=[5,1,4,3,2],τ=[4,1,5,3,2]. Calculate στ,τσ; commute? sign product.
42. σ=[2,4,1,3,5],τ=[5,1,4,3,2]. Calculate στ,τσ; commute? sign product.
43. σ=[5,1,4,3,2],τ=[2,5,1,3,4]. Calculate στ,τσ; commute? sign product.
44. σ=[4,5,2,3,1],τ=[4,5,2,3,1]. Calculate στ,τσ; commute? sign product.
45. σ=[5,4,1,3,2],τ=[2,1,4,5,3]. Calculate στ,τσ; commute? sign product.
46. σ=[5,4,1,2,3,6],τ=[6,5,2,1,4,3]. Calculate στ,τσ; commute? sign product.
47. σ=[3,2,1,6,5,4],τ=[2,5,4,3,6,1]. Calculate στ,τσ; commute? sign product.
48. σ=[1,3,4,5,6,2],τ=[3,5,2,6,4,1]. Calculate στ,τσ; commute? sign product.
49. σ=[3,2,1,4,5,6],τ=[2,4,5,3,6,1]. Calculate στ,τσ; commute? sign product.
50. σ=[3,5,1,2,6,4],τ=[2,6,5,1,4,3]. Calculate στ,τσ; commute? sign product.
51. σ=[3,4,1,2], left multiply τ=(1 3). Give orbit decomposition before/after and count change.
52. σ=[2,1,4,3], left multiply τ=(2 4). Give orbit decomposition before/after and count change.
53. σ=[1,3,2,4], left multiply τ=(3 1). Give orbit decomposition before/after and count change.
54. σ=[2,4,3,1], left multiply τ=(4 2). Give orbit decomposition before/after and count change.
55. σ=[1,4,3,2], left multiply τ=(1 3). Give orbit decomposition before/after and count change.
56. σ=[3,4,5,2,1], left multiply τ=(1 3). Give orbit decomposition before/after and count change.
57. σ=[1,5,3,2,4], left multiply τ=(2 4). Give orbit decomposition before/after and count change.
58. σ=[3,4,1,5,2], left multiply τ=(3 5). Give orbit decomposition before/after and count change.
59. σ=[1,3,5,2,4], left multiply τ=(4 1). Give orbit decomposition before/after and count change.
60. σ=[1,5,3,2,4], left multiply τ=(5 2). Give orbit decomposition before/after and count change.
61. σ=[2,4,3,5,6,1], left multiply τ=(1 3). Give orbit decomposition before/after and count change.
62. σ=[3,6,5,4,1,2], left multiply τ=(2 4). Give orbit decomposition before/after and count change.
63. σ=[2,4,6,3,5,1], left multiply τ=(3 5). Give orbit decomposition before/after and count change.
64. σ=[1,5,4,6,3,2], left multiply τ=(4 6). Give orbit decomposition before/after and count change.
65. σ=[2,4,5,1,6,3], left multiply τ=(5 1). Give orbit decomposition before/after and count change.
66. Parametric x=2t,y=6−1t², until y=0. Time, hit coordinate, equation image.
67. Parametric x=3t,y=8−2t², until y=0. Time, hit coordinate, equation image.
68. Parametric x=4t,y=10−3t², until y=0. Time, hit coordinate, equation image.
69. Parametric x=2t,y=12−4t², until y=0. Time, hit coordinate, equation image.
70. Parametric x=3t,y=14−1t², until y=0. Time, hit coordinate, equation image.
71. Parametric x=4t,y=16−2t², until y=0. Time, hit coordinate, equation image.
72. Parametric x=2t,y=18−3t², until y=0. Time, hit coordinate, equation image.
73. Parametric x=3t,y=20−4t², until y=0. Time, hit coordinate, equation image.
74. Parametric x=4t,y=22−1t², until y=0. Time, hit coordinate, equation image.
75. Parametric x=2t,y=24−2t², until y=0. Time, hit coordinate, equation image.
76. Path x=1t,y=9−1t³, t≥0. Time y=0 and y=−5, path equation.
77. Path x=2t,y=10−2t³, t≥0. Time y=0 and y=−5, path equation.
78. Path x=3t,y=11−3t³, t≥0. Time y=0 and y=−5, path equation.
79. Path x=1t,y=12−4t³, t≥0. Time y=0 and y=−5, path equation.
80. Path x=2t,y=13−1t³, t≥0. Time y=0 and y=−5, path equation.
81. Path x=3t,y=14−2t³, t≥0. Time y=0 and y=−5, path equation.
82. Path x=1t,y=15−3t³, t≥0. Time y=0 and y=−5, path equation.
83. Path x=2t,y=16−4t³, t≥0. Time y=0 and y=−5, path equation.
84. Parametrization θ↦(1cosθ,1sinθ) all real. Describe image, proof.
85. Parametrization θ↦(2cosθ,2sinθ) all real. Describe image, proof.
86. Parametrization θ↦(3cosθ,3sinθ) all real. Describe image, proof.
87. Parametrization θ↦(4cosθ,4sinθ) all real. Describe image, proof.
88. Parametrization θ↦(1cosθ,5sinθ) all real. Describe image, proof.
89. Parametrization θ↦(2cosθ,1sinθ) all real. Describe image, proof.
90. Parametrization θ↦(3cosθ,2sinθ) all real. Describe image, proof.
91. Parametrization θ↦(4cosθ,3sinθ) all real. Describe image, proof.
92. Parametrization θ↦(1cosθ,4sinθ) all real. Describe image, proof.
93. Parametrization θ↦(2cosθ,5sinθ) all real. Describe image, proof.
94. Polar rectangle r∈[1,3],θ∈[0π/6,2π/6]. Image region area?
95. Polar rectangle r∈[2,4],θ∈[1π/6,3π/6]. Image region area?
96. Polar rectangle r∈[3,5],θ∈[2π/6,4π/6]. Image region area?
97. Polar rectangle r∈[1,3],θ∈[0π/6,2π/6]. Image region area?
98. Polar rectangle r∈[2,4],θ∈[1π/6,3π/6]. Image region area?
99. Polar rectangle r∈[3,5],θ∈[2π/6,4π/6]. Image region area?
100. Polar rectangle r∈[1,3],θ∈[0π/6,2π/6]. Image region area?
101. Polar rectangle r∈[2,4],θ∈[1π/6,3π/6]. Image region area?
102. f(x)=x+(-5); find f^1,f^{−1}, value at -2.
103. f(x)=x+(-4); find f^2,f^{−2}, value at -1.
104. f(x)=x+(-3); find f^3,f^{−3}, value at 0.
105. f(x)=x+(-2); find f^4,f^{−4}, value at 1.
106. f(x)=x+(-1); find f^1,f^{−1}, value at 2.
107. f(x)=x+(0); find f^2,f^{−2}, value at -2.
108. f(x)=x+(1); find f^3,f^{−3}, value at -1.
109. f(x)=x+(2); find f^4,f^{−4}, value at 0.
110. f(x)=x+(3); find f^1,f^{−1}, value at 1.
111. f(x)=x+(4); find f^2,f^{−2}, value at 2.
112. F(x,y)=(2x+(0)y,-1x+(3)y); find inverse.
113. F(x,y)=(3x+(1)y,0x+(4)y); find inverse.
114. F(x,y)=(4x+(-1)y,1x+(5)y); find inverse.
115. F(x,y)=(1x+(0)y,2x+(2)y); find inverse.
116. F(x,y)=(2x+(1)y,-2x+(3)y); find inverse.
117. F(x,y)=(3x+(-1)y,-1x+(4)y); find inverse.
118. F(x,y)=(4x+(0)y,0x+(5)y); find inverse.
119. F(x,y)=(1x+(1)y,1x+(2)y); find inverse.
120. F(x,y)=(2x+(-1)y,2x+(3)y); find inverse.
121. Define mapping f:S→T and image of subset A.
122. Square preimage of {4}, inverse function on R?
123. Parametric (cos2θ,sin2θ), image all real θ.
124. t↦(1−t²,t), image.
125. t↦(t²,t⁴), image.
126. t↦(t⁴,t⁸), image.
127. t↦(t²,−t⁴), image.
128. t↦(t²,t³), exact image.
129. H(x,y)=(2^y cos x,2^y sin x), image lines y=3 and y=−4.
130. H image x=π/4 and x=−3π/2.
131. H image entire R²?
132. Polar region r∈[0,3],θ∈[0,π/2].
133. Polar region r∈[2,3],θ∈[0,2π].
134. Distance function from P=(2,−1) and X=(5,3).
135. f(x,y)=x²+cos(xy), at (2,π/2).
136. Compose f(x)=3x−2, g(u)=sec u, domain.
137. Compare f∘g and g∘f for f=x²,g=sin x.
138. Proof mapping composition associative.
139. Proof inverse unique.
140. Invertible ⇒ injective and onto.
141. Inverse mixed dilation (ax,by).
142. Inverse of product f1...fm.
143. If f^4=f and f invertible, what follows?
144. If f³=f^5=I, show f=I.
145. If f^4=f^11=I, show f=I.
146. If f^n=I, inverse?
147. If f,g commute, simplify f³g²f^{-2}f⁵g^{-5}.
148. If f,g commute, simplify f⁴g⁵f^{-5}g^{-7}g²f².
149. If f,g commute, simplify f⁴ f^{-8} g² f³ g³ f^{-2}.
150. If involutions f_i and f1…fm f=I, solve f.
151. If f²=g²=I and commute, (fg)³=I?
152. For f=x³, f^k and f^{-k} on R.
153. Why permutation injective on Jn onto?
154. Show transpositions generate permutations.
155. Why cycles disjoint or equal?
156. Proof cycle k implies element period k.
157. Express cycle (1 4 2 6) transpositions.
158. Why sign well-defined independent factorization?
159. Proof same-cycle split and different-cycle merge.
160. Sign σ inverse sign and sign product?
161. Even/odd number equality for n≥2.
162. Count permutations by induction using τ extensions.
163. Which is faster sign by orbit or transpositions?
164. Identity permutation orbit count and sign J6.
165. Count even and odd permutations J5.

## 8. Pembahasan latihan

1. Transpositions (4 3)(3 1)(2 1), inverse [3,1,4,2], cycles (1 2 4 3), c=1, sign -1, order 4.
2. Transpositions I, inverse [1,2,3,4], cycles (1)(2)(3)(4), c=4, sign 1, order 1.
3. Transpositions (4 1)(3 2)(2 1), inverse [4,3,1,2], cycles (1 3 2 4), c=1, sign -1, order 4.
4. Transpositions (4 2)(3 1), inverse [3,4,1,2], cycles (1 3)(2 4), c=2, sign 1, order 2.
5. Transpositions (4 3)(2 1), inverse [2,1,4,3], cycles (1 2)(3 4), c=2, sign 1, order 2.
6. Transpositions (4 1)(3 1)(2 1), inverse [4,1,2,3], cycles (1 2 3 4), c=1, sign -1, order 4.
7. Transpositions (3 2), inverse [1,3,2,4], cycles (1)(2 3)(4), c=3, sign -1, order 2.
8. Transpositions (4 1)(2 1), inverse [4,1,3,2], cycles (1 2 4)(3), c=2, sign 1, order 3.
9. Transpositions (4 2), inverse [1,4,3,2], cycles (1)(2 4)(3), c=3, sign -1, order 2.
10. Transpositions (4 3)(3 2)(2 1), inverse [2,3,4,1], cycles (1 4 3 2), c=1, sign -1, order 4.
11. Transpositions (5 3)(4 3)(3 2)(2 1), inverse [2,3,5,1,4], cycles (1 4 5 3 2), c=1, sign 1, order 5.
12. Transpositions (5 1)(4 3)(3 1)(2 1), inverse [5,1,4,2,3], cycles (1 2 4 3 5), c=1, sign 1, order 5.
13. Transpositions (5 2)(4 3)(3 1)(2 1), inverse [3,5,4,2,1], cycles (1 5 2 4 3), c=1, sign 1, order 5.
14. Transpositions (5 2)(4 3)(3 2)(2 1), inverse [2,5,4,1,3], cycles (1 4 3 5 2), c=1, sign 1, order 5.
15. Transpositions (5 4)(4 3)(2 1), inverse [2,1,4,5,3], cycles (1 2)(3 5 4), c=2, sign -1, order 6.
16. Transpositions (5 2)(4 3)(2 1), inverse [2,5,4,3,1], cycles (1 5 2)(3 4), c=2, sign -1, order 6.
17. Transpositions (4 3)(3 2)(2 1), inverse [2,3,4,1,5], cycles (1 4 3 2)(5), c=2, sign -1, order 4.
18. Transpositions (4 3)(3 1)(2 1), inverse [3,1,4,2,5], cycles (1 2 4 3)(5), c=2, sign -1, order 4.
19. Transpositions (5 3)(4 3)(3 1)(2 1), inverse [3,1,5,2,4], cycles (1 2 4 5 3), c=1, sign 1, order 5.
20. Transpositions (5 1)(4 3)(2 1), inverse [5,1,4,3,2], cycles (1 2 5)(3 4), c=2, sign -1, order 6.
21. Transpositions (5 4)(4 2), inverse [1,4,3,5,2,6], cycles (1)(2 5 4)(3)(6), c=4, sign 1, order 3.
22. Transpositions (6 5)(5 4)(4 1)(3 2)(2 1), inverse [4,3,1,5,6,2], cycles (1 3 2 6 5 4), c=1, sign -1, order 6.
23. Transpositions (6 2)(5 1)(3 1), inverse [5,6,1,4,3,2], cycles (1 3 5)(2 6)(4), c=3, sign -1, order 6.
24. Transpositions (6 1)(5 1)(4 3)(2 1), inverse [6,1,4,3,2,5], cycles (1 2 5 6)(3 4), c=2, sign 1, order 4.
25. Transpositions (6 4)(4 2), inverse [1,4,3,6,5,2], cycles (1)(2 6 4)(3)(5), c=4, sign 1, order 3.
26. Transpositions (6 5)(5 2)(4 1)(2 1), inverse [4,5,3,2,6,1], cycles (1 6 5 2 4)(3), c=2, sign 1, order 5.
27. Transpositions (3 1), inverse [3,2,1,4,5,6], cycles (1 3)(2)(4)(5)(6), c=5, sign -1, order 2.
28. Transpositions (6 5)(5 2)(4 3)(3 1)(2 1), inverse [3,5,4,2,6,1], cycles (1 6 5 2 4 3), c=1, sign -1, order 6.
29. Transpositions (6 4)(5 3)(4 2), inverse [1,4,5,6,3,2], cycles (1)(2 6 4)(3 5), c=3, sign -1, order 6.
30. Transpositions (6 1)(5 3)(4 1)(2 1), inverse [6,1,5,2,3,4], cycles (1 2 4 6)(3 5), c=2, sign 1, order 4.
31. στ=[3,2,1], τσ=[1,3,2], no; sign -1.
32. στ=[3,2,1], τσ=[1,3,2], no; sign -1.
33. στ=[1,2,3], τσ=[1,2,3], yes; sign 1.
34. στ=[3,1,2], τσ=[3,1,2], yes; sign 1.
35. στ=[3,1,2], τσ=[3,1,2], yes; sign 1.
36. στ=[4,1,2,3], τσ=[2,3,4,1], no; sign -1.
37. στ=[2,1,4,3], τσ=[4,3,2,1], no; sign 1.
38. στ=[2,3,4,1], τσ=[2,3,4,1], yes; sign -1.
39. στ=[3,4,2,1], τσ=[2,3,4,1], no; sign -1.
40. στ=[4,2,1,3], τσ=[2,3,1,4], no; sign 1.
41. στ=[3,5,2,4,1], τσ=[2,4,3,5,1], no; sign -1.
42. στ=[5,2,3,1,4], τσ=[1,3,5,4,2], no; sign 1.
43. στ=[1,2,5,4,3], τσ=[4,2,3,1,5], no; sign -1.
44. στ=[3,1,5,2,4], τσ=[3,1,5,2,4], yes; sign 1.
45. στ=[4,5,3,2,1], τσ=[3,5,2,4,1], no; sign -1.
46. στ=[6,3,4,5,2,1], τσ=[4,1,6,5,2,3], no; sign 1.
47. στ=[2,5,6,1,4,3], τσ=[4,5,2,1,6,3], no; sign 1.
48. στ=[4,6,3,2,5,1], τσ=[3,2,6,4,1,5], no; sign -1.
49. στ=[2,4,5,1,6,3], τσ=[5,4,2,3,6,1], no; sign 1.
50. στ=[5,4,6,3,2,1], τσ=[5,4,2,6,3,1], no; sign -1.
51. Before (1 3)(2 4); after (1)(2 4)(3); count 2→3; split, sign flips.
52. Before (1 2)(3 4); after (1 4 3 2); count 2→1; merge, sign flips.
53. Before (1)(2 3)(4); after (1 3 2)(4); count 3→2; merge, sign flips.
54. Before (1 2 4)(3); after (1 4)(2)(3); count 2→3; split, sign flips.
55. Before (1)(2 4)(3); after (1 3)(2 4); count 3→2; merge, sign flips.
56. Before (1 3 5)(2 4); after (1)(2 4)(3 5); count 2→3; split, sign flips.
57. Before (1)(2 5 4)(3); after (1)(2 5)(3)(4); count 3→4; split, sign flips.
58. Before (1 3)(2 4 5); after (1 5 2 4 3); count 2→1; merge, sign flips.
59. Before (1)(2 3 5 4); after (1 4 2 3 5); count 2→1; merge, sign flips.
60. Before (1)(2 5 4)(3); after (1)(2)(3)(4 5); count 3→4; split, sign flips.
61. Before (1 2 4 5 6)(3); after (1 2 4 5 6 3); count 2→1; merge, sign flips.
62. Before (1 3 5)(2 6)(4); after (1 3 5)(2 6 4); count 3→2; merge, sign flips.
63. Before (1 2 4 3 6)(5); after (1 2 4 5 3 6); count 2→1; merge, sign flips.
64. Before (1)(2 5 3 4 6); after (1)(2 5 3 6)(4); count 2→3; split, sign flips.
65. Before (1 2 4)(3 5 6); after (1 2 4 5 6 3); count 2→1; merge, sign flips.
66. t0=√(6/1); x0=2√(6/1); y=6−(1/4)x², 0≤x≤x0.
67. t0=√(8/2); x0=3√(8/2); y=8−(2/9)x², 0≤x≤x0.
68. t0=√(10/3); x0=4√(10/3); y=10−(3/16)x², 0≤x≤x0.
69. t0=√(12/4); x0=2√(12/4); y=12−(4/4)x², 0≤x≤x0.
70. t0=√(14/1); x0=3√(14/1); y=14−(1/9)x², 0≤x≤x0.
71. t0=√(16/2); x0=4√(16/2); y=16−(2/16)x², 0≤x≤x0.
72. t0=√(18/3); x0=2√(18/3); y=18−(3/4)x², 0≤x≤x0.
73. t0=√(20/4); x0=3√(20/4); y=20−(4/9)x², 0≤x≤x0.
74. t0=√(22/1); x0=4√(22/1); y=22−(1/16)x², 0≤x≤x0.
75. t0=√(24/2); x0=2√(24/2); y=24−(2/4)x², 0≤x≤x0.
76. t0=∛(9/1), x0=1t0; t_{−5}=∛(14/1); y=9−(1/1)x³, x≥0.
77. t0=∛(10/2), x0=2t0; t_{−5}=∛(15/2); y=10−(2/8)x³, x≥0.
78. t0=∛(11/3), x0=3t0; t_{−5}=∛(16/3); y=11−(3/27)x³, x≥0.
79. t0=∛(12/4), x0=1t0; t_{−5}=∛(17/4); y=12−(4/1)x³, x≥0.
80. t0=∛(13/1), x0=2t0; t_{−5}=∛(18/1); y=13−(1/8)x³, x≥0.
81. t0=∛(14/2), x0=3t0; t_{−5}=∛(19/2); y=14−(2/27)x³, x≥0.
82. t0=∛(15/3), x0=1t0; t_{−5}=∛(20/3); y=15−(3/1)x³, x≥0.
83. t0=∛(16/4), x0=2t0; t_{−5}=∛(21/4); y=16−(4/8)x³, x≥0.
84. Ellipse x²/1+y²/1=1 (circle if a=b); normalize to unit and recover θ.
85. Ellipse x²/4+y²/4=1 (circle if a=b); normalize to unit and recover θ.
86. Ellipse x²/9+y²/9=1 (circle if a=b); normalize to unit and recover θ.
87. Ellipse x²/16+y²/16=1 (circle if a=b); normalize to unit and recover θ.
88. Ellipse x²/1+y²/25=1 (circle if a=b); normalize to unit and recover θ.
89. Ellipse x²/4+y²/1=1 (circle if a=b); normalize to unit and recover θ.
90. Ellipse x²/9+y²/4=1 (circle if a=b); normalize to unit and recover θ.
91. Ellipse x²/16+y²/9=1 (circle if a=b); normalize to unit and recover θ.
92. Ellipse x²/1+y²/16=1 (circle if a=b); normalize to unit and recover θ.
93. Ellipse x²/4+y²/25=1 (circle if a=b); normalize to unit and recover θ.
94. Annular sector with both radial boundaries, area (8)π/6 = 8π/6.
95. Annular sector with both radial boundaries, area (12)π/6 = 12π/6.
96. Annular sector with both radial boundaries, area (16)π/6 = 16π/6.
97. Annular sector with both radial boundaries, area (8)π/6 = 8π/6.
98. Annular sector with both radial boundaries, area (12)π/6 = 12π/6.
99. Annular sector with both radial boundaries, area (16)π/6 = 16π/6.
100. Annular sector with both radial boundaries, area (8)π/6 = 8π/6.
101. Annular sector with both radial boundaries, area (12)π/6 = 12π/6.
102. x+(-5),x−(-5), f^1(-2)=-7.
103. x+(-8),x−(-8), f^2(-1)=-9.
104. x+(-9),x−(-9), f^3(0)=-9.
105. x+(-8),x−(-8), f^4(1)=-7.
106. x+(-1),x−(-1), f^1(2)=1.
107. x+(0),x−(0), f^2(-2)=-2.
108. x+(3),x−(3), f^3(-1)=2.
109. x+(8),x−(8), f^4(0)=8.
110. x+(3),x−(3), f^1(1)=4.
111. x+(8),x−(8), f^2(2)=10.
112. D=6; (u,v)↦((3u−(0)v)/6,(−(-1)u+2v)/6).
113. D=12; (u,v)↦((4u−(1)v)/12,(−(0)u+3v)/12).
114. D=21; (u,v)↦((5u−(-1)v)/21,(−(1)u+4v)/21).
115. D=2; (u,v)↦((2u−(0)v)/2,(−(2)u+1v)/2).
116. D=8; (u,v)↦((3u−(1)v)/8,(−(-2)u+2v)/8).
117. D=11; (u,v)↦((4u−(-1)v)/11,(−(-1)u+3v)/11).
118. D=20; (u,v)↦((5u−(0)v)/20,(−(0)u+4v)/20).
119. D=1; (u,v)↦((2u−(1)v)/1,(−(1)u+1v)/1).
120. D=8; (u,v)↦((3u−(-1)v)/8,(−(2)u+2v)/8).
121. Each x∈S one output in T; f(A) set all f(x) x∈A.
122. {−2,2}; no inverse with domain R.
123. Unit circle; angle wraps, not injective.
124. Full sideways parabola x=1−y².
125. Right half y=x², x≥0.
126. Right half y=x², x≥0.
127. Right half y=−x², x≥0.
128. y²=x³, x≥0; if x>0 t=y/x, origin t0.
129. Circles radius8 and1/16.
130. Rays in direction45° and90°, origin excluded.
131. R² minus origin because radius always >0, every positive r=2^y.
132. Quarter disk radius3, area9π/4.
133. Full annulus area5π.
134. 5; preimage {5} circle center P radius5.
135. 3.
136. g∘f=sec(3x−2); x≠(2+π/2+kπ)/3.
137. sin²x and sin(x²), generally different.
138. At x both sides h(g(f(x))).
139. g=g(fh)=(gf)h=h with typed identities.
140. f(x)=f(y) apply inverse; any z=f(f^{-1}(z)).
141. (u/a,v/b) if a,b≠0.
142. Reverse list of inverse maps.
143. f³=I, not necessarily I.
144. Difference powers gives f²=I; then f=f³f^{-2}=I.
145. gcd(4,11)=1 via subtraction powers.
146. f^{n−1}, identity case n=1 handled.
147. f^6g^{-3}.
148. f.
149. f^{-3}g^5.
150. f=fm…f1.
151. In general false: (fg)²=I, cube fg; e.g f swap g identity.
152. f^k=x^{3^k}; inverse iterated odd 3^kth root.
153. n distinct images within n-element set exhaust it.
154. Fix labels descending by left multiplications, then invert product.
155. If common iterate, apply inverse powers, a in orbit b and conversely.
156. Finite orbit repeat, inverse yields return, least positive return has first k distinct.
157. (1 6)(1 2)(1 4).
158. Each left transposition alters orbit count ±1, parity m≡n−c.
159. Swap incoming arrows to a,b. Same cycle closes two separate; across cycles reconnect into one.
160. sgn σ^{-1}=sgn σ, product multiplicative by concatenating factors.
161. Left multiply fixed swap provides sign-flipping bijection.
162. Each image of n+1 selects unique transposition to fix it, then σ on Jn; (n+1)n!.
163. Orbit count often faster: compute n−c directly without constructing factors; both give same parity.
164. 6 singleton cycles, n−c=0, sign+1.
165. 5!=120, each60.

## 9. Evaluasi mandiri

Target20/25. Tuliskan domain dan output sets; komposisi right-first, invers typed; untuk permutation verify list and cycles contain each label exactly once. Proof parity must use split/merge or equivalent.

1. f:S→T definition.
2. Preimage f(x)=x² of {9}, domain R.
3. Parametric curve (t²,t³), equation and condition.
4. Parametric (t²,t⁴) full parabola?
5. Polar map r∈[1,3],θ∈[0,π/2], area?
6. H(x,y)=(2^y cos x,2^y sin x), y=−2 image.
7. Path x=3t,y=8−2t², hit ground/time/x.
8. Composition f=x+1,g=x²: g∘f and f∘g.
9. g=sec u,f=2x, composite domain.
10. Invert f:R→R,x↦x+5.
11. Square f:R→R inverse?
12. Inverse of F(x,y)=(2x,y/3).
13. Mapping f(x)=x+4, f^{-3}(x).
14. For f(x)=x³, f²(x).
15. f³=f^4=I implies?
16. f,g commuting involutions, (fg)^5?
17. σ=[2,3,1,4], inverse?
18. σ=[2,3,1,4], τ=[2,1,3,4], στ?
19. σ=[2,3,1,4], cycle decomposition and sign.
20. σ=(1 2 3)(4 5), order/sign J5.
21. σ=(1 2 3 4), τ=(1 3), τσ cycles?
22. σ=(1 2)(3 4), τ=(1 3), τσ cycle?
23. Proof parity of decomposition independent.
24. Permutations of J6, even count.
25. Why permutations of Jn can all expressed in swaps?

## 10. Pembahasan evaluasi dan audit

1. Each input x∈S maps to exactly one f(x)∈T.
2. {−3,3}.
3. y²=x³, x≥0.
4. Only part y=x²,x≥0.
5. (9−1)π/4=2π.
6. Circle r=1/4.
7. t=2,x=6.
8. (x+1)², x²+1.
9. x≠π/4+kπ/2.
10. f^{-1}(y)=y−5.
11. No, not injective and not onto negative outputs.
12. (u/2,3v).
13. x−12.
14. x^9.
15. f=I by composing f^{-3}.
16. fg.
17. [3,1,2,4].
18. [3,2,1,4].
19. (1 2 3)(4), even +1.
20. order6; sign−1 (5−2=3).
21. (1 2)(3 4), split.
22. (1 2 3 4), merge.
23. Each transposition changes number of cycles by ±1; m≡n−c modulo2.
24. 6!=720; 360 even.
25. Fix labels descending, then compose inverse of fixing sequence, each swap inverse itself.

**Audit:** R1 Bab14 §§1–3 pp345–374 full. General mappings and image/preimage, exact parametrization and region/trajectory families, exponential polar map, composition domain restriction, inverse and cancellation, iteration with signed powers and involution counterexample p359, permutation lists/products/inverses/transposition generation, cycles/orbit proof, split/merge parity, equal even/odd count and n! enumeration, all J4/J5/J6 exercises with independently validated transposition product, inverse, cycle, order and inversion parity. Original problems, not source copies. Next complex numbers.
