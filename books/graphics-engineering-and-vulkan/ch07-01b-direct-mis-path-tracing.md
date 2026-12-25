# Bab 7.1 B — Cahaya langsung, lintasan dan konvergensi

## GEV07.06 — Direct lighting dan visibilitas

Direct lighting adalah kontribusi radiansi yang datang langsung dari sumber cahaya ke permukaan yang sedang dievaluasi. Indirect lighting melibatkan refleksi atau transmisi melalui permukaan lain sebelum mencapai titik tersebut.

Untuk light area yang dipilih dengan probabilitas diskrit q_j, kita sampel y menurut density area p_A(y|j). Definisikan r sebagai jarak x ke y, $\omega_i=(y-x)/r$, cos_x=max(0,n_x·ω_i), dan cos_y sebagai cosine positif sisi emisi yang menghadap x. V(x,y) bernilai 1 jika segmen bebas blocker, 0 jika terhalang.

```math
\widehat L_d=
\frac{f_r L_e(y,-\omega_i)\cos_x\cos_y V(x,y)}
{r^2 q_j p_A(y\mid j)}
```

Formula menggabungkan Jacobian solid angle-area dari bab sebelumnya. Ini estimator untuk light area satu sisi dalam model opaque; untuk dua sisi gunakan ukuran yang sesuai dengan emisi. Jika memakai pω, bentuk equivalent adalah membagi $q_j p_\omega$ dan tidak memasukkan cos_y/r² lagi.

Contoh f_r=0.2 sr⁻¹, L_e=10, cos_x=0.5, cos_y=1, r=2, q=0.5, p_A=0.25, V=1. Pembilang 1, penyebut 4×0.5×0.25=0.5; estimator=2. Jika blocker menutup segmen, estimator=0.

Untuk ideal point light dengan radiant intensity I ke titik x, kontribusi direct adalah f_r I cos_x/r² dikalikan visibilitas (dan dibagi q jika hanya satu light dipilih). Point light memakai distribusi delta, bukan kasus area kecil dengan p_A=1. PDF strategi harus didefinisikan sesuai measure.

Next event estimation (NEE) secara eksplisit mencoba koneksi light dari suatu vertex lintasan. Shadow ray menguji blocker di antara x dan y, tidak seluruh garis tak terbatas; benda di belakang lampu tidak boleh menghalangi light itu. Origin dan endpoint offset harus konsisten dengan presisi hit. Emisi pada sisi belakang dari lampu satu sisi juga harus nol meski ray bebas penghalang.

## GEV07.07 — Multiple importance sampling dan bobot

Light sampling baik jika sumber kecil dan BRDF lebar. BSDF sampling baik jika lobe narrow dan sumber luas. Mengandalkan satu strategi saja dapat menghasilkan estimator yang sangat bervariasi pada kondisi tertentu.

MIS menggabungkan beberapa strategi dengan bobot. Untuk strategi i mengambil n_i sampel independen dari p_i, estimator (dengan density dalam measure yang sama):

```math
\widehat I=
\sum_i\frac1{n_i}\sum_{k=1}^{n_i}
\frac{w_i(X_{ik})f(X_{ik})}{p_i(X_{ik})}
```

Syarat: n_i>0 untuk strategi yang digunakan; gabungan support menutupi kontribusi integrand; setiap w_i=0 bila p_i=0; jumlah seluruh bobot satu di lokasi yang berkontribusi.

Ekspektasi strategi i adalah integral $w_i f$. Setelah jumlah terhadap i, nilai I diperoleh. Satu strategi boleh tidak mencakup seluruh support asal strategi lain mengisi kekurangan.

Balance heuristic:

```math
w_i(x)=\frac{n_i p_i(x)}{\sum_j n_j p_j(x)}
```

Power heuristic dengan eksponen positif b (sering 2):

```math
w_i(x)=\frac{(n_i p_i(x))^b}{\sum_j(n_j p_j(x))^b}
```

Contoh satu sampel tiap strategi, density p_L=.2, p_B=.8 pada arah yang sama. Balance w_L=.2, w_B=.8. Power b=2 memberi .04/(.04+.64)=1/17 dan 16/17. Bobot dari density strategi lain harus dievaluasi pada sampel yang sama, bukan membandingkan PDF dua arah yang berbeda.

Jika satu strategi benar-benar delta dan strategi lain continuous tidak dapat menghasilkan kejadian sama, jangan memaksa density terhadap solid angle continuous dimasukkan ke rumus delta. Dalam direct lighting PBRT, delta light diperlakukan khusus. Jika kedua strategi bisa menemukan kejadian emisi yang sama, berikan bobot MIS yang konsisten agar kontribusi tidak dihitung dua kali.

Strategi satu-sampel berbeda: pilih i dengan probabilitas c_i lalu draw dari p_i, estimator $f(X)/\sum_j c_jp_j(X)$ adalah bentuk balance untuk mixture. Jangan memakai rumus n_i tanpa memperhitungkan probabilitas pemilihan teknik.

## GEV07.08 — Path throughput dan bounce

Path tracing membentuk lintasan dengan ray kamera, perpotongan permukaan, sampling arah pantulan, kemudian perpotongan berikutnya. Bounce berarti kejadian scattering pada satu vertex. Throughput $\beta$ adalah bobot akumulatif dari faktor scattering dan sampling sepanjang lintasan, bukan radiansi sendiri.

Mulai $\beta_0=1$, $L=0$. Setelah menemukan vertex x_j:

1. Tambahkan emisi yang sah dari vertex atau lingkungan, dengan bobot lintasan dan MIS bila diperlukan.
2. Jika menggunakan NEE, tambahkan estimasi direct dari vertex tersebut dengan bobot lintasan.
3. Sampel arah berikutnya dari BRDF/BSDF dan PDF yang cocok.
4. Update bobot:

```math
\beta_{j+1}=\beta_j
\frac{f_r(x_j,\omega_i,\omega_o)
\lvert\mathbf n\cdot\omega_i\rvert}{p(\omega_i)}
```

5. Bangun ray berikutnya dengan penanganan self-intersection.

Untuk Lambertian dan cosine sampling, rasio di atas menjadi ρ. Jika ρ pertama .5, kedua .8, ketiga .6, throughput setelah tiga bounce =.24. Emisi 5 yang ditemukan endpoint memberi kontribusi 1.2 (jika tanpa faktor MIS/roulette lainnya).

Persamaan ini scalar untuk refleksi. Renderer spektral memakai bobot per wavelength; transmisi dapat menuntut faktor refractive index berdasarkan transport mode. Jangan menganggap throughput selalu ≤1 karena importance weights dapat melebihi 1, meskipun material conserving energy secara integral.

### Solusi analitik lintasan sederhana

Bayangkan ruang tertutup ideal dengan setiap permukaan interior emit L_e=1 dalam arah masuk ruang, Lambertian ρ=.5, semua ray mengenai permukaan lagi, tidak ada media. Simetri dan konstanta memberi $L=1+.5 L$ sehingga $L=2$.

Ekspansi bounces:

```math
L=1+\frac12+\frac14+\frac18+\cdots=2
```

Dengan hanya 0,1,2 bounce (tiga suku), hasil 1.75, bias -0.25 terhadap target tak terbatas. Ini pilihan truncation, bukan bug sampling acak.

## GEV07.09 — Russian roulette dan unbiasedness

Dalam rendering, Russian roulette adalah nama teknik probabilistik penghentian lintasan, bukan quantum process. Ia mengurangi kerja untuk lintasan yang diperkirakan kontribusinya kecil, sambil mengompensasi lintasan yang diteruskan.

Misalkan kontribusi masa depan Y yang hendak dihitung, peluang lanjut s dengan 0<s≤1, dipilih berdasarkan riwayat yang sudah diketahui. Ambil indikator B bernilai 1 jika lanjut, 0 jika berhenti. Jika B independen dari sampel masa depan bersyarat pada riwayat, estimator komponen:

```math
Y'=\frac{BY}{s}
```

```math
\mathbb E[Y'\mid H]=
\frac{s}{s}\mathbb E[Y\mid H]=\mathbb E[Y\mid H]
```

Pada implementasi, penghentian mengembalikan tidak ada kontribusi masa depan; kelanjutan membagi throughput dengan s. Kontribusi yang sudah diakumulasi tidak dibagi lagi. Bila s=0 untuk kontribusi yang mungkin bukan nol, bias terjadi. Jika kontribusi masa depan pasti nol, penghentian deterministik aman.

Contoh Y=4, s=.25. Dengan probabilitas .25 kontribusi menjadi 16; dengan .75 menjadi 0. Mean=4. Variance=0.25×256−16=48. Variance tumbuh dibanding estimator deterministik Y. Roulette dapat meningkatkan efisiensi karena waktu yang dihemat, bukan mengurangi variance per sampel.

Untuk lintasan tak terbatas, kondisi tambahan diperlukan: series target terintegrasi/konvergen dan probabilitas mencapai tiap suku yang relevan positif. Peluang penghentian harus membuat lintasan berhenti hampir pasti atau setidaknya biaya dapat dikontrol. Hard maximum depth menimbulkan bias truncation jika suku setelah batas bukan nol; roulette tidak menghapus bias tambahan tersebut.

## GEV07.10 — Varians, konvergensi dan bias denoise

Variance mengukur dispersi kuadrat di sekitar mean. Untuk estimator rerata N sampel IID dengan variance berhingga σ²:

```math
\operatorname{Var}(\widehat I_N)=\frac{\sigma^2}{N}
```

```math
\operatorname{RMSE}(\widehat I_N)=\frac{\sigma}{\sqrt N}
```

RMSE ini mengasumsikan estimator unbiased terhadap target. Untuk mengurangi noise RMS menjadi setengah, butuh sekitar empat kali sampel jika kondisi sama. Sampel semakin banyak tidak otomatis memperbaiki kesalahan model atau estimator bias. Korelasi sampel, quasi-Monte Carlo dan heavy tails juga dapat mengubah karakteristik rate.

MSE untuk estimator dengan bias:

```math
\operatorname{MSE}(\widehat I)=
\operatorname{Var}(\widehat I)+
(\mathbb E[\widehat I]-I)^2
```

Denoising adalah proses perkiraan mengurangi noise dari hasil estimasi, sering menggunakan auxiliary buffer seperti albedo dan normal. Dokumen resmi Intel Open Image Denoise menunjukkan filter RT yang menerima beauty dan auxiliary data. Ini proses terpisah dari membuktikan estimator transport unbiased; data auxiliary harus sesuai koordinat, normal, filtering, pencahayaan dan kontrak API. Tidak semua denoiser mengurangi error untuk setiap scene.

Sebagai kontra contoh, X=0 atau 2 dengan peluang sama sehingga mean=1. Clamping ke rentang [0,1] memberi nilai 0 atau 1; mean=.5. Walau output tampak kurang ekstrem, bias menjadi -.5. Filter spasial juga dapat memburamkan edge atau memindahkan energi dari pixel terang ke gelap. Denoise tidak otomatis berarti bias selalu negatif; contoh clamp merupakan model sederhana, bukan formula OIDN.

Bandingkan raw dan denoised, gunakan reference ber-Spp tinggi atau solusi analitik (Spp = samples per pixel). Uji beberapa seed, laporkan mean/error dan kualitas gambar, waktu dan batas hardware, bukan mengklaim photorealistic hanya dari resolusi atau satu render. Tone mapping setelah estimasi juga transformasi nonlinier; evaluasi MSE radiansi linear berbeda dari tampilan display.

### Praktikum CPU: MIS, direct visibility dan roulette

Fixture orisinal ini memisahkan oracle deterministik dan statistik. Tidak merender image; hanya menguji estimator scalar dan sebuah shadow segment sederhana.

<!-- python-test: gev07-mis-roulette -->
```python
from random import Random
from statistics import mean, pvariance
from math import sqrt, pi, isclose
rng=Random(284)
def weight(p,q,exponent=1):
    a,b=p**exponent,q**exponent
    if a+b==0:raise ValueError("unsupported sample")
    return a/(a+b)
# f(x)=x^2, p=1, q=2*x.
def mis_pair(u,v,exp):
    x=u; y=sqrt(v)
    p1,q1=1.,2*x
    p2,q2=1.,2*y
    first=weight(p1,q1,exp)*x*x/p1
    second=weight(q2,p2,exp)*y*y/q2 if q2>0 else 0.
    return first+second
assert isclose(weight(.2,.8),.2)
assert isclose(weight(.2,.8,2),1/17)
for i in range(1001):
    x=i/1000
    for exponent in (1,2):
        assert abs(weight(1,2*x,exponent)+weight(2*x,1,exponent)-1)<1e-14
for e in (1,2):
    estimates=[mis_pair(rng.random(),rng.random(),e) for _ in range(20000)]
    assert abs(mean(estimates)-1/3)<.012

def visible_z(light_z,blocker_z,r):
    # Segment x=y=0 from z=0 to light_z>0.
    return all(not (0<t<light_z) for t in (blocker_z-r,blocker_z+r)) \
        and not (blocker_z-r<=0 and blocker_z+r>=light_z)
assert not visible_z(3.,1.,.25)
assert visible_z(3.,4.,.25)
# Point-light direct: rho=.5, I=8, r=2, cos=1.
direct=.5/pi*8/4
assert isclose(direct,1/pi)
# Discrete selection of two light contributions, g1=2, g2=6.
assert 2/.25==6/.75==8

def room(rho=0.5, survive=0.75):
    total,beta=1.,1.
    while rng.random()<survive:
        beta*=rho/survive
        total+=beta
    return total
samples=[room() for _ in range(20000)]
assert abs(mean(samples)-2)<.025
# Exact truncated radiance, independent geometric series.
assert sum(.5**k for k in range(3))==1.75
assert isclose(sum(.5**k for k in range(40)),2,abs_tol=1e-10)
# One-step roulette satisfies expectation, increases variance.
a=[16 if rng.random()<.25 else 0 for _ in range(20000)]
assert abs(mean(a)-4)<.15
assert abs(pvariance(a)-48)<1.5
assert mean([0,2])==1
assert mean([min(1,x) for x in (0,2)])==.5
```

Shadow segment model only handles one axis and interval sphere; compare known examples with blocker inside or behind the light. Roulette room uses geometric continuation s=.75; it stops almost surely, and each sample ≤1/(1−ρ/s)=3. Statistics require finite sampling tolerances. These are reproducible CI checks, not performance results or independent proof of renderer output.

Sumber K53 PBRT4 §13.3 A Simple Path Tracer, §13.4 A Better Path Tracer (sampling direct, delta, MIS, throughput, etaScale, roulette), §13.2 Path Tracing, §2.2.3 Multiple Importance Sampling, §2.2.4 Russian Roulette, §2.1.4 Error in Monte Carlo Estimators. Denoising: dokumentasi resmi Intel Open Image Denoise, bagian Basic Denoising / RT filter, https://www.openimagedenoise.org/documentation.html ; bukan bukti hasil denoise di mesin tertentu. Semua contoh dan kode adalah orisinal.


## Latihan bertahap

**L1.** Direct light berasal dari mana?

**L2.** Indirect light?

**L3.** Apa q_j?

**L4.** Apa p_A?

**L5.** V=0 berarti kontribusi direct?

**L6.** Shadow ray harus menguji benda di belakang lampu?

**L7.** Contoh f=.2, Le=10, cx=.5, cy=1, r=2, q=.5, pA=.25?

**L8.** Jika contoh sama V=0?

**L9.** Point light memakai area PDF biasa?

**L10.** NEE melakukan apa?

**L11.** Mengapa MIS?

**L12.** Syarat jumlah bobot di lokasi f bukan nol?

**L13.** Jika p_i=0, w_i harus bagaimana?

**L14.** Apakah semua strategi individu harus punya support lengkap?

**L15.** Balance p=.2,q=.8, n sama: w_p?

**L16.** Power b=2 untuk .2/.8: w_p?

**L17.** Power w_q?

**L18.** PDF strategi lain dievaluasi pada arah lain?

**L19.** Mixed area dan solid angle PDF boleh dibandingkan langsung?

**L20.** Satu-sampel mixture memilih strategi dengan apa?

**L21.** Apa bounce?

**L22.** Apa beta awal?

**L23.** Update beta refleksi?

**L24.** Lambertian cosine sampling: faktor?

**L25.** ρ=.5,.8,.6: beta akhir?

**L26.** Beta .24, Le=5, tanpa tambahan?

**L27.** Apakah beta pasti ≤1?

**L28.** Room Le1 ρ.5, L tak terbatas?

**L29.** Room hanya 3 suku?

**L30.** Bias terhadap 2?

**L31.** Roulette s=.25, Y=4 jika lanjut?

**L32.** Nilai bila berhenti?

**L33.** Mean roulette?

**L34.** Variance contoh roulette?

**L35.** Bolehkah s=0 pada kontribusi mungkin positif?

**L36.** Apakah roulette menghapus hard max depth bias?

**L37.** IID variance sample mean?

**L38.** Untuk separuh RMSE, N menjadi?

**L39.** Apa MSE dengan bias?

**L40.** Denoiser menghasilkan estimator transport unbiased pasti?

## Evaluasi mandiri

**E1.** Light area f=.25, Le=8, cos_x=.8, cos_y=.5, r=2,q=.5,pA=.25,V=1. Hitung.

**E2.** Dengan data sama gunakan pω. Hitung dan bandingkan.

**E3.** MIS balance n1=2,p1=.3,n2=1,p2=.4. Bobot?

**E4.** MIS power b2 untuk skor .6 dan .4?

**E5.** Mengapa MIS tidak bias bila satu PDF nol pada salah satu daerah?

**E6.** Room Le=3 dan ρ=.25. Target dan truncation 2 suku?

**E7.** Roulette Y=6, s=.5. Hitung mean dan variance.

**E8.** Jika RMSE pada 64 Spp adalah .12 dengan IID dan unbiased, prediksi 1024 Spp?

**E9.** Estimator bias .1, variance .04. MSE dan RMSE?

**E10.** Jelaskan mengapa clamp sample 0,2 dengan peluang .5 pada cap1 menurunkan variance tapi bias.

## Solusi latihan

**L1.** Sumber yang terhubung langsung ke vertex.

**L2.** Melalui scattering sebelumnya.

**L3.** Probabilitas diskrit memilih light j.

**L4.** Density titik area bersyarat light terpilih.

**L5.** 0.

**L6.** Tidak.

**L7.** 2.

**L8.** 0.

**L9.** Tidak, delta.

**L10.** Mencoba koneksi eksplisit ke light dari vertex.

**L11.** Menggabungkan strategi dengan sifat variance berbeda.

**L12.** 1.

**L13.** 0.

**L14.** Tidak dalam MIS bila gabungan support cukup.

**L15.** 0.2.

**L16.** 1/17.

**L17.** 16/17.

**L18.** Tidak, arah sampel yang sama.

**L19.** Tidak; konversi measure.

**L20.** Probabilitas c_i.

**L21.** Satu kejadian scattering pada vertex.

**L22.** 1.

**L23.** Kalikan f_r cosθ / p.

**L24.** ρ.

**L25.** 0.24.

**L26.** 1.2.

**L27.** Tidak.

**L28.** 2.

**L29.** 1.75.

**L30.** -0.25.

**L31.** 16.

**L32.** 0 untuk masa depan.

**L33.** 4.

**L34.** 48.

**L35.** Tidak jika menginginkan unbiased.

**L36.** Tidak.

**L37.** σ²/N.

**L38.** 4 kali.

**L39.** Variance + bias².

**L40.** Tidak.

## Solusi evaluasi

**E1.** Pembilang .25×8×.8×.5=.8; penyebut .5; hasil 1.6.

**E2.** pω=.25×4/.5=2. Numerator .25×8×.8=1.6; denominator .5×2=1; hasil 1.6.

**E3.** Skor .6 dan .4; bobot .6 dan .4.

**E4.** w1=.36/.52=9/13, w2=4/13.

**E5.** Bobot strategi itu nol, strategi lain menutupi kontribusi dengan jumlah bobot 1; ekspektasi total tetap ∫f.

**E6.** Target 3/(1-.25)=4; 3+.75=3.75; bias -.25.

**E7.** Lanjut 12, berhenti0, mean6, E[Y'^2]=72, variance36.

**E8.** N menjadi 16 kali, RMSE dibagi4=.03.

**E9.** MSE=.04+.01=.05; RMSE=sqrt(.05)≈.2236.

**E10.** Mean asli1 variance1, clamp mean.5 variance.25, bias-.5; MSE terhadap target1=.5. Noise turun tidak berarti target tetap eksak.

