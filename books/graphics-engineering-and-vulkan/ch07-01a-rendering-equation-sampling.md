# Bab 7.1 A — Rendering equation dan sampling

Ray intersection memberitahu kita permukaan mana terlihat. Tetapi warna permukaan tidak hanya ditentukan oleh jarak, normal atau warna material. Kita harus mengetahui cahaya masuk dari berbagai arah dan bagaimana permukaan memantulkannya menuju kamera.

## GEV07.01 — Rendering equation, BRDF dan faktor cosine

Radiance (radiansi) menyatakan aliran energi cahaya per waktu, luas proyeksi dan solid angle, dalam model radiometrik. Untuk perhitungan scalar satu kanal tanpa media, kita gunakan satuan W m⁻² sr⁻¹. Arah masuk dan keluar ditulis sebagai unit vector yang menunjuk menjauh dari titik permukaan. BRDF (bidirectional reflectance distribution function) menjelaskan distribusi pantulan dari arah masuk menuju arah keluar.

Untuk permukaan opaque, refleksi hemisfer di sekitar normal n:

```math
L_o(x,\omega_o)=L_e(x,\omega_o)
+\int_{\Omega^+} f_r(x,\omega_i,\omega_o)
L_i(x,\omega_i)(\mathbf n\cdot\omega_i)\,d\omega_i
```

Definisi komponen:

- L_o: radiansi keluar yang ingin dihitung.
- L_e: radiansi emisi permukaan itu sendiri.
- L_i: radiansi masuk dari arah tertentu.
- f_r: BRDF, satuan sr⁻¹, bukan sekadar warna RGB.
- n·ω_i: cosine proyeksi luas yang mengurangi kontribusi arah grazing.
- dω: elemen solid angle.

Dalam hemisfer depan, dot product nonnegatif. Untuk permukaan transmitansi, BSDF dan integral arah yang relevan menggantikan model refleksi ini; jangan memakai persamaan opaque untuk transmisi tanpa perubahan.

Radiansi sepanjang ray dalam ruang hampa tanpa media tidak berkurang hanya karena jarak. Inverse-square law muncul ketika sumber terbatas dilihat di bawah solid angle lebih kecil, atau untuk model radiant intensity titik. Menerapkan lagi 1/r² pada L_i yang sudah tepat dalam integral arah dapat menghitung faktor geometri dua kali.

### Lambertian

Model Lambertian bernilai tetap terhadap arah dalam hemisfer; reflectance $\rho$ adalah fraksi energi terpantul pada model ideal. Untuk menjaga energi:

```math
f_r=\frac{\rho}{\pi}
```

Buktikan faktor pi dari koordinat spherical. Dengan sudut polar θ terhadap n, azimuth φ:

```math
\int_{\Omega^+}\cos\theta\,d\omega
=\int_0^{2\pi}\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta\,d\phi
=\pi
```

Maka jika L_i=L konstan, tidak ada emisi, L_o=ρL. Contoh ρ=0.6, L=4, hasil 2.4 (satuan radiansi).

Dasar epistemologis: persamaan transport didasarkan pada keseimbangan energi dalam geometric optics steady state, bukan solusi Maxwell lengkap. Model Lambertian hanya perkiraan bahan diffuse. Conserving energy membatasi integral BRDF terproyeksi, bukan menyatakan nilai BRDF di setiap arah harus ≤1.

Sumber K53 PBRT4 §4.1 Radiometry (asumsi, satuan dan solid angle), §9.2 Diffuse Reflection, §13.1 Light Transport Equation, khususnya 13.1.1–13.1.3.

## GEV07.02 — Estimator Monte Carlo dan support PDF

Monte Carlo adalah metode estimasi menggunakan pengambilan sampel probabilistik, dinamai dari lokasi yang diasosiasikan dengan permainan kesempatan. Probabilitas berasal dari Latin probabilitas, keterdugaan; dalam model ini distribusi menentukan ukuran peluang secara matematis.

Untuk variabel acak kontinu X dengan probability density function p(x), berlaku p≥0 dan integral p=1. Nilai density pada titik bukan peluang titik; density dapat melebihi 1. Probabilitas suatu interval adalah integral density pada interval.

Kita ingin menghitung integral I pada domain D:

```math
I=\int_D f(x)\,dx
```

Ambil sampel X_j berdistribusi p. Estimator:

```math
\widehat I_N=\frac1N\sum_{j=1}^N\frac{f(X_j)}{p(X_j)}
```

Diperoleh karena linearitas ekspektasi:

```math
\mathbb E\left[\frac{f(X)}{p(X)}\right]
=\int_{\{p>0\}}\frac{f(x)}{p(x)}p(x)\,dx
=\int_D f(x)\,dx
```

Kesetaraan terakhir membutuhkan p positif hampir di semua titik dengan kontribusi f bukan nol, serta integrabilitas. Inilah syarat support. Bila bagian kontribusi positif memiliki PDF nol, metode tunggal tidak dapat mempelajarinya dengan menambah sampel.

Contoh integral f(x)=x² pada [0,1]. Dengan uniform p=1, I=1/3; jika sampel 0.2 dan 0.8, estimasi (0.04+0.64)/2=0.34. Ini estimasi satu realisasi, bukan nilai eksak. Unbiased berarti ekspektasi tepat, tidak menjamin hasil satu sampel tepat.

Sumber §2.1.1–2.1.3 PBRT4, Monte Carlo: Basics.

## GEV07.03 — PDF solid angle dan area

Solid angle (sudut ruang) mengukur area pada bola unit yang ditutupi arah dari titik. Satu bola memiliki 4π steradian. Sebuah area kecil dA di titik y dilihat dari x pada jarak r dengan sudut θ_y antara normal y dan arah menuju x. Area proyeksi pada bidang tegak lurus ray adalah abs(cos θ_y) dA.

```math
d\omega=\frac{\lvert\cos\theta_y\rvert}{r^2}\,dA
```

Karena probability mass harus tetap sama saat mengganti koordinat:

```math
p_\omega(\omega)\,d\omega=p_A(y)\,dA
```

```math
p_\omega(\omega)=p_A(y)
\frac{r^2}{\lvert\cos\theta_y\rvert}
```

Contoh area PDF 0.25 m⁻², jarak 2 m, cosine 0.5: directional PDF=0.25×4/0.5=2 sr⁻¹. Angka 2 bukan probabilitas 200 persen.

Syarat: konversi lokal untuk pemetaan regular nondegenerat; cos=0 atau r=0 tidak boleh dibagi. Bila beberapa titik area memetakan ke arah sama, marginal directional PDF dapat memerlukan penjumlahan kontribusi preimage. Di light sampling dengan point y tertentu, visibilitas dan definisi strategi menentukan titik yang relevan; jangan menjumlahkan atau menghapus tanpa memeriksa densitas strategi. Untuk point light atau perfect mirror, distribusi delta memerlukan perlakuan yang konsisten, bukan density Lebesgue ordinary.

Sumber §4.1.1 Radiometry, §13.1.3 Surface Form of the LTE; §6.1 Shape Sample berkaitan dengan area/directional interface.

## GEV07.04 — Importance sampling

Importance sampling memilih distribusi p agar sampel sering muncul ketika kontribusi integrand besar. Bobot f/p mengoreksi ketidakseragaman tersebut.

Jika f≥0 dan I>0 diketahui, distribusi ideal $p=f/I$ membuat setiap sampel berbobot I sehingga variance nol. Justru I biasanya belum diketahui. Kita mencari distribusi yang mendekati bentuk f dan bisa dievaluasi serta disampling dengan benar.

Contoh f=x² pada [0,1], pilih p=2x. CDF F(x)=x², jadi sampel dari U uniform [0,1] adalah X=sqrt(U). Bobot:

```math
\frac{f(X)}{p(X)}=\frac X2
```

Ekspektasi =1/3. Varians per sampel:

```math
\mathbb E[(X/2)^2]-\frac19
=\int_0^1\frac{x^2}{4}(2x)\,dx-\frac19
=\frac18-\frac19=\frac1{72}
```

Uniform p=1 memberi variance 1/5-1/9=4/45, lebih tinggi. Jika memilih p yang sangat kecil pada bagian f besar, variance bisa meningkat. Tidak ada jaminan importance sampling selalu lebih baik; strategi harus memiliki support dan integrabilitas momen kedua yang dibutuhkan.

## GEV07.05 — Sampling cosine hemisphere

Normal lokal n=(0,0,1). Unit vector arah adalah (sin θ cos φ, sin θ sin φ, cos θ).

Pilih density terhadap solid angle:

```math
p_\omega(\omega)=\frac{\cos\theta}{\pi},
\quad 0\leq\theta\leq\frac\pi2
```

Telah dibuktikan integral cos=π, sehingga PDF ternormalisasi. Variabel z=cos θ mempunyai PDF 2z pada [0,1] karena dω=dφ dz (memperhatikan orientasi integral). CDF z², jadi z=sqrt(U). Azimuth φ=2πV dengan U,V uniform independen.

```math
\mathbf w=(\sqrt{1-z^2}\cos\phi,
\sqrt{1-z^2}\sin\phi,z)
```

Untuk Lambertian, f_r cosθ / pω = ρ. Jika L_i konstan, bobot seluruh estimator sama dengan ρL. Jika radiansi masuk bervariasi, masih terdapat variance dari variasi tersebut.

Untuk normal world sembarang, gunakan basis ortonormal tangent t, bitangent b, normal n dan bentuk $\omega=w_x\mathbf t+w_y\mathbf b+w_z\mathbf n$. Basis degenerat harus dihindari, misalnya dengan pemilihan helper axis yang tidak sejajar. Perputaran ortonormal menjaga solid angle; nonuniform scaling tidak.

Endpoint p=0 pada horizon punya measure nol dalam distribusi kontinu, tetapi runtime floating dapat membentuk sampel tersebut. Tangani dengan menjaga estimator tidak membagi nol. Sampler dan PDF harus merepresentasikan distribusi yang sama.

### Praktikum: estimator dengan oracle analitik

Python berikut memakai RNG seed tetap. Toleransi statistik ditetapkan terhadap nilai analitik; ini bukan klaim pembuktian RNG atau akurasi universal. Variance sampel diperiksa pada distribusi tertentu.

<!-- python-test: gev07-mc-hemisphere -->
```python
import math
from random import Random
from statistics import mean, pvariance
rng=Random(7721)
N=20000
u=[rng.random() for _ in range(N)]
plain=[x*x for x in u]
improved=[math.sqrt(x)/2 for x in u]
assert abs(mean(plain)-1/3)<0.012
assert abs(mean(improved)-1/3)<0.012
assert abs(pvariance(plain)-4/45)<0.01
assert abs(pvariance(improved)-1/72)<0.004
assert pvariance(improved)<pvariance(plain)
def cosine_sample(u,v):
    z=math.sqrt(u); r=math.sqrt(max(0.,1-z*z))
    return r*math.cos(2*math.pi*v),r*math.sin(2*math.pi*v),z
rho,L=.6,4.
constant=[]
zs=[]
for _ in range(N):
    w=cosine_sample(rng.random(),rng.random())
    assert abs(sum(x*x for x in w)-1)<1e-12
    z=w[2]; assert 0<=z<=1
    zs.append(z)
    p=z/math.pi
    if p>0:
        constant.append((rho/math.pi)*L*z/p)
assert constant
assert max(abs(x-rho*L) for x in constant)<1e-12
assert abs(mean(zs)-2/3)<.012
assert abs(mean([z*z for z in zs])-1/2)<.012
# Independent deterministic integration of the normalized z density.
m=1000
assert abs(sum(2*(i+.5)/m/m for i in range(m))-1)<1e-12
p_area,r,cos_y=.25,2.,.5
p_solid=p_area*r*r/cos_y
assert p_solid==2.
assert p_solid*cos_y/(r*r)==p_area
```

K53 PBRT4 §2.2.2 Importance Sampling, §2.3 Sampling Using the Inversion Method, Appendix A §A.5.1–A.5.3 sampling disk dan hemisphere, §9.2 Diffuse Reflection. Derivasi memakai inverse CDF z, bukan menyalin concentric disk mapping library PBRT.


## Latihan bertahap

**L1.** Apa radiance?

**L2.** Satuan radiance non-spektral?

**L3.** Apa BRDF?

**L4.** Apa L_e?

**L5.** Mengapa faktor cosine?

**L6.** Cos θ untuk θ=60°?

**L7.** BRDF Lambertian ρ=0.5?

**L8.** Integral cos pada hemisfer?

**L9.** ρ=.4, L_i=5 konstan, tanpa emisi?

**L10.** ρ=.4, L_i=5, emisi 1?

**L11.** Apakah radiance bebas-media mengikuti 1/r² sepanjang ray?

**L12.** Apakah BRDF value selalu ≤1?

**L13.** Apa PDF?

**L14.** PDF boleh >1?

**L15.** Peluang interval dihitung bagaimana?

**L16.** Estimator MC untuk uniform [0,1]?

**L17.** Estimator umum?

**L18.** Syarat support?

**L19.** Apa unbiased?

**L20.** Unbiased menjamin setiap estimasi tepat?

**L21.** Integral x² dari 0 ke1?

**L22.** Sampel .2,.8 untuk x² uniform?

**L23.** Solid angle bola penuh?

**L24.** Solid angle hemisfer?

**L25.** dω bagi area dA pada jarak r?

**L26.** pA=.25, r=2, cos=.5; pω?

**L27.** pA=1, r=3, cos=1?

**L28.** Jika cos pada light=0, boleh bagi dengan nol?

**L29.** Jika banyak titik memetakan satu arah?

**L30.** Apa importance sampling?

**L31.** p=2x di [0,1], integral?

**L32.** CDF p=2x?

**L33.** Untuk U=.25, X=sqrt(U)?

**L34.** f=x², p=2x, X=.5; estimator?

**L35.** Variance estimator p=2x?

**L36.** Variance estimator uniform x²?

**L37.** PDF directional cosine?

**L38.** Marginal density z?

**L39.** E[z] cosine sampling?

**L40.** E[z²]?

## Evaluasi mandiri

**E1.** Turunkan integral cos pada hemisphere.

**E2.** Lambertian ρ=.75, L_i=8 konstan, L_e=2. L_o?

**E3.** Buktikan estimator MC umum unbiased.

**E4.** f=1 pada [0,1], p=2 pada [0,.5] dan nol sisanya. Estimator biasa?

**E5.** p_A=.1 m⁻², r=4, cosine=.8. pω?

**E6.** Kenapa PDF dari area tidak dapat langsung dipakai pada estimator integral arah?

**E7.** Hitung variance x² under uniform.

**E8.** Turunkan variance dengan p=2x.

**E9.** Untuk U=.36, V=0, cosine direction?

**E10.** Mengapa Lambertian cosine sample bobot ρ pada radiance angular?

## Solusi latihan

**L1.** Densitas daya per luas proyeksi dan solid angle.

**L2.** W m⁻² sr⁻¹.

**L3.** Distribusi refleksi dua arah.

**L4.** Radiansi yang dipancarkan permukaan.

**L5.** Luas proyeksi efektif berkurang saat sudut grazing.

**L6.** 0,5.

**L7.** 0.5/π.

**L8.** π.

**L9.** 2.

**L10.** 3.

**L11.** Tidak, tetap; faktor geometri sumber muncul lewat solid angle.

**L12.** Tidak, syarat konservasi terkait integral terproyeksi.

**L13.** Density yang integralnya 1; bukan peluang titik.

**L14.** Ya.

**L15.** Integral PDF di interval.

**L16.** Rerata f(X).

**L17.** Rerata f(X)/p(X).

**L18.** PDF positif hampir di seluruh lokasi dengan kontribusi bukan nol.

**L19.** Ekspektasi estimator sama dengan target.

**L20.** Tidak.

**L21.** 1/3.

**L22.** 0.34.

**L23.** 4π sr.

**L24.** 2π sr.

**L25.** abs(cosθ_y) dA/r².

**L26.** 2 sr⁻¹.

**L27.** 9 sr⁻¹.

**L28.** Tidak; pemetaan degenerat.

**L29.** Periksa density strategi dan penjumlahan preimage yang relevan.

**L30.** Pilih density yang lebih serasi dengan kontribusi, koreksi f/p.

**L31.** 1.

**L32.** x².

**L33.** 0.5.

**L34.** 0.25.

**L35.** 1/72.

**L36.** 4/45.

**L37.** cosθ/π.

**L38.** 2z.

**L39.** 2/3.

**L40.** 1/2.

## Solusi evaluasi

**E1.** Integrasi φ memberi 2π; ∫₀^{π/2}cosθ sinθ dθ=1/2; hasil π.

**E2.** 2+.75×8=8.

**E3.** Ekspektasi f(X)/p(X)=∫_{p>0}f, sama I bila support mencakup kontribusi hampir di mana-mana; linearitas untuk rata-rata.

**E4.** Semua sampel memberi 1/2, bias terhadap I=1 karena support gagal.

**E5.** 0.1×16/.8=2 sr⁻¹.

**E6.** Measure dan Jacobian berbeda; pembagian salah densitas memberi estimasi berbobot keliru.

**E7.** E[x^4]−E[x²]^2=1/5−1/9=4/45.

**E8.** Bobot X/2; E[(X/2)^2]=1/8, mean 1/3; variance 1/72.

**E9.** z=.6, radius=.8, φ=0; (0.8,0,0.6), PDF=.6/π.

**E10.** (ρ/π)cosθ dibagi cosθ/π =ρ untuk z>0; radiance masuk masih bervariasi.

