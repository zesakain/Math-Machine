# Bab 5.1 A — Radiometri dan representasi material fisik

Apa yang sebenarnya diwakili hasil shading? Tanpa definisi besaran cahaya, kita mudah mencampur daya lampu, cahaya yang diterima permukaan, dan warna display.

Kita mulai dari energi dan geometri. Setelah itu, kita turunkan model Lambert, Fresnel, dan microfacet. Model yang dipakai adalah optika geometris, tanpa polarisasi eksplisit, fluoresensi, atau media yang mengubah cahaya di sepanjang lintasan kecuali disebut.

## GEV05.01 — Flux, intensity, irradiance dan radiance

Radiometri mempelajari besaran energi radiasi elektromagnetik. Kata *radius* dalam Latin merujuk pada sinar; kita menggunakan besaran yang menyatakan bagaimana energi mengalir.

Energi Q diukur dalam joule. Flux radiasi $\Phi$ adalah energi yang dipindahkan per satuan waktu:

```math
\Phi=\frac{dQ}{dt}.
```

Satuannya watt (joule/detik).

Radiant intensity I adalah flux per sudut ruang. Ini berguna terutama untuk model sumber titik.

```math
I=\frac{d\Phi}{d\omega}.
```

Satuannya W/sr. Jika sumber titik isotropik memancarkan 20 W ke seluruh sphere, intensitasnya $20/(4\pi)$ W/sr.

Irradiance E mengukur flux yang tiba per satuan luas permukaan:

```math
E=\frac{d\Phi_i}{dA}.
```

Satuannya W/m². Flux yang meninggalkan permukaan per satuan area disebut radiant exitance.

Radiance L mengukur flux per luas **proyeksi tegak lurus arah** dan per sudut ruang:

```math
L=\frac{d^2\Phi}{dA\,|\cos\theta|\,d\omega}.
```

Satuannya W/(m² sr). Radiance incoming $L_i$ dan outgoing $L_o$ dapat berbeda pada permukaan karena scattering.

Dalam medium vakum tanpa atenuasi, radiance sepanjang sinar tetap. Ini tidak bertentangan dengan penurunan irradiance dari point light terhadap jarak: area dan sudut ruang yang ditempati distribusi cahaya berubah.

| Besaran | Satuan |
|---|---|
| energi | J |
| flux | W |
| intensity | W/sr |
| irradiance | W/m² |
| radiance | W/(m² sr) |

Photometry berbeda dari radiometri. Photometry membobot spektrum menurut sensitivitas visual standar manusia. Luminance diukur cd/m²; ia bukan nama lain yang selalu dapat ditukar dengan radiance dalam W/(m² sr).

## GEV05.02 — Sudut ruang, proyeksi dan hukum kosinus

Sudut ruang (*solid angle*) menakar bagian arah, bukan sekadar luas permukaan sumber.

Untuk bagian selubung sphere radius r dengan luas A, sudut ruang:

```math
\Omega=\frac{A}{r^2}.
```

Seluruh sphere memiliki $4\pi$ steradian dan hemisphere $2\pi$ steradian.

Dalam koordinat bola dengan sudut polar $\theta$ dari sumbu z dan azimut $\phi$, elemen sudut ruang:

```math
d\omega=\sin\theta\,d\theta\,d\phi.
```

Faktor sinus berasal dari panjang lingkaran paralel, yaitu $\sin\theta$ pada sphere satuan. Mengintegrasikan $\theta$ dari 0 sampai $\pi$ dan $\phi$ dari 0 sampai $2\pi$ menghasilkan $4\pi$.

Untuk permukaan kecil dA, normal n, arah menuju sumber $\omega_i$, dan keduanya berupa vektor satuan, luas yang terlihat dari arah tersebut adalah $dA\max(0,n\cdot\omega_i)$ untuk sisi depan.

Karena dot product vektor satuan sama dengan kosinus sudut, irradiance dari incoming radiance pada kerucut kecil adalah:

```math
dE=L_i(\omega_i)\max(0,n\cdot\omega_i)\,d\omega_i.
```

Untuk irradiance dari semua arah di sisi depan:

```math
E=\int_{\Omega^+}L_i(\omega_i)(n\cdot\omega_i)\,d\omega_i.
```

Jika $L_i=L_0$ konstan pada hemisphere, hasilnya $\pi L_0$, sebab:

```math
\int_0^{2\pi}\int_0^{\pi/2}
\cos\theta\sin\theta\,d\theta\,d\phi=\pi.
```

Inilah faktor geometri penting dalam model Lambert.

### Inverse square

Untuk sumber titik isotropik, flux $\Phi$ menyebar pada luas sphere $4\pi r^2$. Irradiance sebuah penerima kecil yang tegak lurus sinar menjadi $\Phi/(4\pi r^2)=I/r^2$.

Jika penerima miring, kalikan dengan kosinus positif. Tidak boleh menggunakan model point light tepat di r=0. Sumber fisik mempunyai ukuran dan model kedekatan berbeda.

## GEV05.03 — Spektrum, representasi RGB dan keterbatasan

Spektrum adalah distribusi menurut panjang gelombang. Spectral radiance $L_\lambda$ menyatakan radiance per interval panjang gelombang. Satuan bisa W/(m² sr nm) bila integrasi diukur dalam nm.

```math
L=\int_{\lambda_a}^{\lambda_b}L_\lambda\,d\lambda.
```

Jangan mencampur nm dengan meter tanpa konversi besaran.

Sebuah sistem warna tristimulus memetakan spektrum melalui tiga fungsi respons. Secara umum:

```math
C_k=\int S(\lambda)m_k(\lambda)\,d\lambda,\quad k=1,2,3.
```

Pemetaan ini linear terhadap penjumlahan spektrum, tetapi tidak satu-ke-satu. Spektrum yang berbeda dapat menghasilkan tiga nilai sama bagi pengamat standar. Pasangan semacam ini disebut metamer.

### Mengapa operasi RGB tidak selalu setara spektral?

Cahaya yang tiba dengan spektrum L dan reflektansi spektral R menghasilkan produk spektrum $L(\lambda)R(\lambda)$ dalam model refleksi lokal tanpa perubahan panjang gelombang. Mengonversi L dan R ke tiga angka terpisah lalu mengalikannya komponen demi komponen tidak umum setara dengan mengintegrasikan produk spektrum.

Contoh diskret orisinal: model satu channel sensor menjumlahkan dua pita gelombang. Spektrum A=(1,0) dan B=(0,1) sama-sama memberi respons 1. Material dengan reflektansi R=(1,0) memantulkan A menjadi (1,0) dan B menjadi (0,0). Respons setelah refleksi berbeda, 1 lawan 0.

Bukti ini memakai sensor sederhana, bukan data CIE. Ia menunjukkan hilangnya informasi saat proyeksi spektrum. RGB rendering tetap berguna dan efisien dalam banyak keadaan, tetapi tidak menjamin hasil identik spektral pada pencahayaan atau material tertentu.

Pada pembentukan warna display, pemilihan primaries dan transfer function menjadi langkah terpisah dari transport cahaya.

## GEV05.04 — BSDF, BRDF dan satuan

BRDF (*bidirectional reflectance distribution function*) menggambarkan seberapa banyak irradiance datang dari arah tertentu menjadi radiance keluar pada arah lain.

Pakai konvensi kedua arah vektor satuan menunjuk menjauh dari titik p: $\omega_i$ menunjuk ke arah asal cahaya, $\omega_o$ menuju pengamat.

```math
f_r(p,\omega_i,\omega_o)
=\frac{dL_o(\omega_o)}{dE_i(\omega_i)}.
```

Satuan BRDF sr⁻¹, diperoleh dari pembagian W/(m² sr) dengan W/m².

Persamaan refleksi pada sisi depan:

```math
L_o(p,\omega_o)=
L_e(p,\omega_o)+
\int_{\Omega^+}f_r(p,\omega_i,\omega_o)L_i(p,\omega_i)
(n\cdot\omega_i)\,d\omega_i.
```

$L_e$ adalah emission yang ditambahkan bila permukaan memancarkan cahaya. Untuk permukaan non-emissive, nilai ini nol.

BTDF menggambarkan distribusi transmisi ke sisi berlawanan. BSDF menggabungkan refleksi dan transmisi dalam model scattering permukaan. BSDF dengan transmisi menuntut konvensi orientasi, bobot kosinus absolut dan transport mode yang cocok; jangan menyalin asumsi reciprocity refleksi secara naif untuk transmisi dengan perubahan indeks medium.

Untuk BRDF pasif, nonnegative, dan reciprocal dalam model optik yang sesuai, kendala energi pada satu arah datang adalah:

```math
\int_{\Omega^+} f_r(\omega_i,\omega_o)
(n\cdot\omega_o)\,d\omega_o\le1.
```

Batas tersebut berlaku pada integral, bukan menuntut nilai BRDF di setiap titik kurang dari satu. Refleksi yang sangat terpusat dapat memiliki nilai BRDF besar dalam rentang arah sempit.

Cermin sempurna merupakan distribusi delta, tidak dapat direpresentasikan sebagai fungsi biasa dengan nilai terbatas pada semua arah. Menambahkan epsilon sembarang ke rumus BRDF bukan representasi umum delta.

Untuk lapisan kulit, wax atau daun, cahaya dapat masuk pada satu titik dan keluar di titik lain. BRDF lokal mungkin tidak cukup; pendekatan BSSRDF atau transport media diperlukan sesuai material.

## GEV05.05 — Penyusunan model diffuse Lambert

Lambertian ideal mempunyai BRDF konstan k terhadap arah dalam hemisphere. Kita ingin reflektansi hemisferis material sebesar $\rho$, dengan $0\le\rho\le1$.

Mulai dari kendala energi dengan kesetaraan yang menyatakan fraksi yang dipantulkan:

```math
\rho=\int_{\Omega^+} k\cos\theta_o\,d\omega_o
=k\pi.
```

Maka:

```math
f_r=\frac{\rho}{\pi}.
```

Dengan irradiance E yang sudah diintegrasikan dari semua arah datang, radiance keluar ialah:

```math
L_o=\frac{\rho E}{\pi}.
```

Untuk material dengan reflektansi 0.6 dan irradiance 10 W/m², radiance keluar $6/\pi$ W/(m² sr).

Mengapa ada pembagian pi? Supaya integral energi kembali sama dengan fraksi reflektansi yang kita inginkan. Menggunakan BRDF $\rho$ tanpa pembagian pi memberi reflektansi hemisferis $\pi\rho$, yang bisa melampaui satu.

Lambertian tidak berarti flux per sudut ruang dari patch sama dalam semua arah. Radiance keluar konstan, tetapi flux dari patch tetap dipengaruhi projected area pada arah pengamatan.

Model ini sesuai sebagai pendekatan bahan matte tertentu, bukan semua kain, kulit, cat, atau material kasar. Pada sudut grazing, efek specular nyata dapat penting.

## GEV05.06 — Fresnel, dielectric dan conductor

Fresnel merujuk pada Augustin-Jean Fresnel. Indeks bias $\eta$ menyatakan rasio kecepatan cahaya vakum terhadap kecepatan fase dalam medium sederhana.

Ketika cahaya mendatangi antarmuka dua dielectric lossless, Snell menentukan sudut transmisi:

```math
\eta_i\sin\theta_i=\eta_t\sin\theta_t.
```

Dua koefisien refleksi amplitudo untuk polarisasi berbeda adalah:

```math
r_s=\frac{\eta_i\cos\theta_i-\eta_t\cos\theta_t}
{\eta_i\cos\theta_i+\eta_t\cos\theta_t},
\qquad
r_p=\frac{\eta_t\cos\theta_i-\eta_i\cos\theta_t}
{\eta_t\cos\theta_i+\eta_i\cos\theta_t}.
```

Untuk cahaya tak terpolarisasi, fraksi daya refleksi:

```math
F=\frac{r_s^2+r_p^2}{2}.
```

Kasus dielectric lossless dengan total internal reflection menghasilkan F=1. Kondisinya muncul ketika $\eta_i>\eta_t$ dan $\sin\theta_i>\eta_t/\eta_i$. Pada sudut kritis, cahaya transmisi propagating normal tidak membawa daya menembus antarmuka; reflektansi mencapai 1 dalam limit.

Untuk medium sama, tidak ada kontras antarmuka dalam model; gunakan F=0 dan jangan mengevaluasi formula 0/0 pada batas grazing yang degenerat.

Pada sudut 0, cosinus sama dengan 1 dan dua kuadrat koefisien sama. Maka:

```math
F_0=\left(\frac{\eta_t-\eta_i}{\eta_t+\eta_i}\right)^2.
```

Udara ideal $\eta_i=1$, dielectric $\eta_t=1.5$, memberi $F_0=0.04$. Ini penjelasan asal nilai umum 4 persen, bukan nilai universal semua nonmetal.

### Conductor

Conductor menggunakan indeks bias kompleks, dengan bagian absorptif yang mengikuti konvensi tanda gelombang. Jika medium datang udara ideal, indeks relatif kompleks $\eta+ik$, dengan $\eta,k\ge0$, reflektansi normal:

```math
F_0=\left|\frac{\eta+ik-1}{\eta+ik+1}\right|^2
=\frac{(\eta-1)^2+k^2}{(\eta+1)^2+k^2}.
```

Ketika $\eta>0$, penyebut lebih besar daripada pembilang sebesar $4\eta$, sehingga F0 berada di bawah satu. Gain energi tidak muncul pada antarmuka pasif model ini.

Contoh $\eta=2$, k=3 menghasilkan $F_0=10/18=5/9$. Pada logam nyata, parameter ini berubah menurut panjang gelombang. Karena itu refleksi specular logam dapat berwarna.

Untuk menghitung Fresnel conductor pada sudut lain, persamaan amplitudo digunakan dengan indeks kompleks, cosinus transmisi kompleks dari relasi Snell dan cabang akar fisik yang sesuai; gunakan modulus kuadrat amplitudo. Jangan menerapkan uji total internal reflection dielectric real secara langsung ke indeks kompleks.

Energi transmisi dielectric lossless harus dihitung sebagai daya (dengan faktor geometri/impedansi yang sesuai), bukan sekadar kuadrat amplitudo transmisi. Untuk antarmuka lossless dengan dua arah propagasi yang sah, fraksi daya refleksi dan transmisi menjumlah menjadi satu.

Schlick memberikan pendekatan murah untuk beberapa model refleksi:

```math
F(c)\approx F_0+(1-F_0)(1-c)^5.
```

Di sini c adalah kosinus sudut terhadap normal antarmuka atau microfacet yang relevan. Ia tepat pada c=1 terhadap F0 yang dipakai, dan menuju 1 pada c=0. Ia bukan persamaan Fresnel eksak untuk semua dielectric, conductor, atau total internal reflection.

## GEV05.07 — Microfacet, distribusi, masking dan shadowing

*Facet* adalah permukaan kecil. Microfacet theory memodelkan permukaan kasar sebagai kumpulan patch mikroskopik yang tidak terselesaikan oleh pixel.

N adalah normal makro. Vektor h menunjukkan normal microfacet yang bisa memantulkan arah datang ke arah keluar secara specular. Untuk refleksi dengan kedua arah pada hemisphere depan:

```math
h=\frac{\omega_i+\omega_o}{\|\omega_i+\omega_o\|}.
```

Rumus memerlukan jumlah vektor bukan nol. Pada kasus valid normal depan, kosinus kedua arah positif.

Model isotropik GGX (Trowbridge-Reitz) menggunakan parameter distribusi roughness $\alpha>0$:

```math
D(h)=\frac{\alpha^2}
{\pi((n\cdot h)^2(\alpha^2-1)+1)^2}.
```

D didefinisikan untuk normal microfacet pada hemisphere yang dipilih. Normalisasi yang diperlukan bukan integral D biasa:

```math
\int_{\Omega^+}D(h)(n\cdot h)\,d\omega_h=1.
```

### Bukti normalisasi

Karena isotropik, integrasikan azimut menjadi $2\pi$, lalu gunakan $t=\cos^2\theta$, sehingga $dt=-2\cos\theta\sin\theta\,d\theta$.

```math
\int_{\Omega^+}D(h)\cos\theta\,d\omega_h
=\int_0^1\frac{\alpha^2}{(1+(\alpha^2-1)t)^2}\,dt.
```

Untuk $\alpha^2=1$, integrand adalah 1. Jika tidak, substitusi q=1+($\alpha^2-1$)t memberi:

```math
\frac{\alpha^2}{\alpha^2-1}
\left(1-\frac{1}{\alpha^2}\right)=1.
```

D menyatakan densitas area normal microfacet, bukan probability density arah h biasa tanpa faktor projected area.

Masking berarti patch tidak terlihat dari arah keluar karena terhalang patch lain. Shadowing berarti patch tidak menerima cahaya dari arah masuk. Keduanya merupakan geometri mikro, berbeda dari macro visibility akibat objek lain menutupi sumber.

Model Smith GGX isotropik dengan arah w di hemisphere depan:

```math
\Lambda(w)=\frac{\sqrt{1+\alpha^2\tan^2\theta_w}-1}{2},
\qquad
G_1(w)=\frac{1}{1+\Lambda(w)}.
```

Salah satu model masking-shadowing berkorelasi:

```math
G(\omega_i,\omega_o)=
\frac{1}{1+\Lambda(\omega_i)+\Lambda(\omega_o)}.
```

Ini asumsi statistik tertentu. Model separable yang mengalikan dua G1 berbeda dan dapat memberikan nilai konservatif yang lebih kecil. Perhatikan batas grazing dan jangan menghitung tan pada $\theta=\pi/2$ tanpa menangani limit.

BRDF specular single-scattering yang umum:

```math
f_s=\frac{D(h)F(\omega_i\cdot h)G(\omega_i,\omega_o)}
{4(n\cdot\omega_i)(n\cdot\omega_o)}.
```

F berasal dari Fresnel. D menggambarkan orientasi microfacet. G mewakili occlusion statistik mikro. Denominator berasal dari transformasi distribusi normal ke arah refleksi serta faktor geometri masuk/keluar. Kita belum menurunkan Jacobian sampling separuh vektor secara lengkap.

Gunakan formula hanya ketika kedua dot normal positif, h valid dan alpha positif. Smooth ideal $\alpha=0$ merupakan kasus delta tersendiri. Model single-scattering mengabaikan interreflection mikro, sehingga dapat terlihat kekurangan energi pada roughness tinggi. Kompensasi multiple scattering memerlukan model tambahan, bukan menaikkan brightness tanpa batas.

## GEV05.08 — PBR metallic–roughness

PBR (*physically based rendering*) berupaya mengaitkan parameter material dengan model fisik dan konservasi energi. Label PBR sendiri tidak membuktikan visual realistis.

Dalam workflow metallic–roughness, base color C adalah warna linear, m adalah metalness antara 0 dan 1, r adalah roughness antara 0 dan 1.

Pada konvensi glTF core, dielectric menggunakan F0 tetap 0.04, sedangkan base color metal mewakili F0. Salah satu pemetaan praktis:

```math
F_0=(1-m)0.04+mC.
```

Perkalian ini berlaku per channel. Sebagai ilustrasi, jika satu komponen C=0.7 dan m=1, F0=0.7; jika m=0, F0=0.04.

Roughness yang mudah diatur artis sering dipetakan ke parameter distribusi GGX $\alpha=r^2$ pada workflow tertentu. Ini konvensi pemetaan, bukan kesetaraan roughness universal semua library.

Gagasan alokasi energi diffuse/specular:

```math
k_d=(1-m)(1-F),\qquad f_d=\frac{k_dC}{\pi}.
```

Ini pendekatan PBR untuk mengurangi diffuse ketika permukaan memantulkan lebih specular dan meniadakannya saat m=1. Ia bukan bukti semua gabungan diffuse+microfacet yang diinterpolasi selalu mempertahankan integral energi dengan tepat untuk semua konfigurasi. glTF mendefinisikan interpolasi material dielectric dan metal lebih rinci; implementasi renderer harus mengikuti kontrak model yang dipilih.

Base color harus berupa reflektansi material, bukan tekstur yang telah memanggang pencahayaan scene jika hendak dilakukan lighting fisik kedua kali. Normal map mengubah shading normal, bukan otomatis mengubah siluet atau membuat occlusion geometri baru.

Material map metallic–roughness glTF menyimpan roughness di channel G dan metallic di B dalam data linear; baseColor RGB disimpan sRGB dan alpha linear. Texture factor mengalikan nilai yang telah diinterpretasi sesuai encoding.

Cat di atas logam dapat bersifat dielectric pada lapisan luar, sedangkan logam terbuka conductor. Nilai metalness antara 0 dan 1 dapat menjadi pendekatan campuran di batas texel. Ia bukan deskripsi lengkap fisika oksida, lapisan clearcoat, rambut anisotropik, atau subsurface kulit.

## GEV05.09 — Direct illumination dan visibility

Direct illumination adalah kontribusi cahaya yang tiba langsung dari sumber pada permukaan, tanpa pantulan tambahan di antara sumber dan permukaan. Visibility V menyatakan apakah lintasan langsung terbuka dalam model opaque biner.

Untuk point light dengan intensitas I dalam arah yang tepat, jarak r positif, dan normal serta arah satuan:

```math
L_{o,\mathrm{direct}}=
V\,f_r(\omega_i,\omega_o)\frac{I}{r^2}
\max(0,n\cdot\omega_i).
```

I/r² adalah irradiance terhadap permukaan tegak lurus sinar, bukan radiance biasa finite dari sumber delta. Jangan memasukkan satuan yang salah hanya karena antarmuka renderer menyebut hasil sample light "Li".

Untuk Lambert rho=0.5, I=20 W/sr, r=2 m, cosinus datang 0.6 dan V=1, hasil radiance $0.5(20/4)(0.6)/\pi=1.5/\pi$ W/(m² sr).

Jika V=0, direct contribution sumber itu nol. Indirect illumination, emission material atau sumber lain masih mungkin ada. Bayangan bukan jaminan warna pixel hitam.

### Sumber area

Untuk titik y pada permukaan emitter, tulis arah menuju y dari x sebagai $\omega_i$ dan jarak r. Elemen dA_y dengan normal emitter n_y menempati:

```math
d\omega_i=\frac{\max(0,n_y\cdot(-\omega_i))}{r^2}\,dA_y.
```

Ini berasal dari projected area emitter dibagi jarak kuadrat. Untuk emitter satu sisi dan receiver opaque, integrasikan $L_e(y,-\omega_i)f_r$ dikalikan kosinus receiver, faktor konversi dω, dan visibility. Anggap medium di antaranya tidak mengattenuasi.

Setiap titik area light menghasilkan jalur berbeda. Ketika hanya sebagian wilayah emitter dapat terlihat, muncul penumbra. Menggunakan satu sampel di pusat emitter bukan evaluasi integral lengkap dan dapat memberi bayangan yang salah.

Untuk estimator satu sampel area y dengan PDF $p_A(y)>0$ pada wilayah kontribusi:

```math
\widehat L_o =
\frac{V\,L_e\,f_r\,
\max(0,n_x\cdot\omega_i)\max(0,n_y\cdot(-\omega_i))}
{r^2p_A(y)}.
```

Ekspektasinya sesuai integral area apabila sampling dan domain valid. Pembagian PDF area penting karena mengoreksi kepadatan sampling. Tidak boleh sekaligus membagi PDF solid-angle dan memasukkan konversi area yang sama dua kali.

Visibility dapat dihitung melalui uji intersection di sepanjang segmen x-y atau pendekatan raster shadow map. Shadow bias perlu menangani presisi tanpa melepas bayangan terlalu jauh dari kontak. Tidak ada satu nilai bias universal, dan bab ini belum mengimplementasikan shadow map GPU.

### Fixture CPU numerik

<!-- python-test: gev05-radiometry-brdf -->
```python
import math

def close(a, b, tol=1e-9):
    return math.isclose(a, b, rel_tol=tol, abs_tol=tol)

def normal_fresnel(ni, nt):
    assert ni > 0 and nt > 0
    return ((nt-ni)/(nt+ni))**2

def fresnel(ni, nt, cosi):
    assert ni > 0 and nt > 0 and 0 <= cosi <= 1
    if ni == nt:
        return 0.0
    sint2 = (ni/nt)**2 * (1-cosi*cosi)
    if sint2 >= 1:
        return 1.0
    cost = math.sqrt(1-sint2)
    rs = (ni*cosi-nt*cost)/(ni*cosi+nt*cost)
    rp = (nt*cosi-ni*cost)/(nt*cosi+ni*cost)
    return (rs*rs+rp*rp)/2

def ggx(alpha, c):
    assert alpha > 0 and 0 <= c <= 1
    return alpha*alpha/(math.pi*(1+(alpha*alpha-1)*c*c)**2)

def direct(rho, intensity, distance, cosi, visible):
    assert 0 <= rho <= 1 and distance > 0
    return (rho/math.pi)*intensity/(distance*distance)*max(0,cosi)*visible

assert close(normal_fresnel(1,1.5), .04)
assert close(fresnel(1,1.5,1), .04)
assert close(fresnel(1.5,1,.5), 1)
assert close(fresnel(1,1,0), 0)
assert close((1+9)/(9+9), 5/9) # conductor eta=2, k=3
N = 20000
# Hemisphere integral via mu = cos(theta), dOmega = 2*pi*dmu
lambert = sum((.6/math.pi)*(i+.5)/N*2*math.pi/N for i in range(N))
assert close(lambert, .6)
for alpha in [.25, .5, 1, 2]:
    integral = sum(ggx(alpha,(i+.5)/N)*(i+.5)/N*2*math.pi/N
                   for i in range(N))
    assert close(integral, 1, 1e-6)
assert close(direct(.5,20,2,.6,1), 1.5/math.pi)
assert direct(.5,20,2,.6,0) == 0
assert direct(.5,20,2,-.6,1) == 0
assert close(direct(.5,20,4,.6,1), .25*direct(.5,20,2,.6,1))
```

Integrasi numerik GGX hanya menguji parameter alpha yang dinyatakan. Rumus analitik membuktikan normalisasi untuk alpha positif; uji numerik adalah pemeriksaan tambahan, bukan pengganti pembuktian. Fixture tidak mengklaim keseluruhan BRDF gabungan telah lulus audit konservasi energi.

## Latihan bertahap

1. Apa satuan energi?
2. Flux 12 J dalam 3 detik rata-rata berapa?
3. Apa satuan intensity?
4. Apa satuan irradiance?
5. Apa satuan radiance?
6. Flux 8 W mengenai area 2 m² seragam; irradiance?
7. Apa beda luminance dan radiance?
8. Berapa sudut ruang seluruh sphere?
9. Berapa sudut ruang hemisphere?
10. Sphere berjari-jari 3, patch sphere luas 9; sudut ruang?
11. Normal dan arah unit memiliki dot 0.5. Berapa faktor luas proyeksi sisi depan?
12. Jika dot=-0.2, berapa faktor sisi depan?
13. Point light jarak bertambah dari 2 menjadi 4; irradiance tegak lurus menjadi fraksi berapa?
14. L_i=2 konstan pada hemisphere; irradiance?
15. Apa arti spectral radiance per nm?
16. Apakah dua spektrum berbeda bisa terlihat sama?
17. Apakah produk dua spektrum dapat digantikan selalu dengan produk tiga channel tristimulus?
18. Apa satuan BRDF?
19. Apa perbedaan BRDF dan BTDF?
20. Apakah BRDF bernilai 2 pada arah tertentu langsung melanggar konservasi energi?
21. BRDF Lambert rho=0.8; nilai konstanta?
22. Jika E=4 dan rho=0.5, diffuse outgoing?
23. Mengapa Lambert membagi rho dengan pi?
24. Dielectric eta_i=1, eta_t=2, F0 berapa?
25. Mengapa F0 0.04 bukan konstanta semua material?
26. Jika cahaya dari eta_i=1.5 ke eta_t=1 dengan sudut 60°, terjadi TIR atau tidak?
27. Conductor eta=1,k=2 dari udara; F0?
28. Fresnel Schlick c=1, F0=0.2, nilai pendekatan?
29. Schlick c=0, F0=0.2, nilai pendekatan?
30. Apa makna microfacet?
31. Apa perbedaan masking dan shadowing mikro?
32. Pada GGX alpha=1, berapa nilai D?
33. Apakah D sendiri harus berintegral biasa 1 tanpa faktor projected area?
34. Apa masalah menerapkan rumus GGX kasar tepat alpha=0?
35. Pada metallic m=1, apa kontribusi diffuse model sederhana?
36. Pada metallic m=0, berapa F0 default glTF core?
37. Jika r=0.5 dan workflow menggunakan alpha=r², berapa alpha?
38. Point light pada r=2, I=8, cosinus=0.5, V=1; irradiance receiver?
39. Jika V=0, apakah seluruh pixel pasti hitam?
40. Mengapa area light dapat menghasilkan bayangan lembut?

## Pembahasan latihan

1. Joule.
2. 4 W.
3. W/sr.
4. W/m².
5. W/(m² sr).
6. 4 W/m².
7. Luminance adalah besaran photometric yang dibobot sensitivitas visual manusia; radiance radiometrik.
8. $4\pi$ sr.
9. $2\pi$ sr.
10. $9/3^2=1$ sr.
11. 0.5.
12. 0.
13. 1/4.
14. $2\pi$.
15. Besaran per unit panjang gelombang dalam nm; integrasikan terhadap nm yang konsisten.
16. Ya, metamer bagi pengamat tertentu.
17. Tidak, proyeksi spektral menghilangkan informasi.
18. sr⁻¹.
19. BRDF memodelkan refleksi; BTDF transmisi.
20. Belum tentu; batas energi berlaku pada integral dengan bobot kosinus.
21. $0.8/\pi$.
22. $2/\pi$.
23. Karena integral kosinus pada hemisphere adalah pi, sehingga reflektansi total tepat rho.
24. $((2-1)/(2+1))^2=1/9$.
25. Bergantung pada rasio indeks bias.
26. Ya; $\sin60^\circ\approx0.866>1/1.5$.
27. $((1-1)^2+4)/((1+1)^2+4)=1/2$.
28. 0.2.
29. 1.
30. Patch permukaan mikroskopik yang dimodelkan secara statistik.
31. Masking menutup jalur menuju pengamat; shadowing menutup penerimaan cahaya.
32. $1/\pi$.
33. Tidak; normalisasi yang diturunkan memakai faktor cosinus.
34. Limit menjadi permukaan smooth dengan distribusi delta; formula biasa dapat singular.
35. Nol.
36. 0.04.
37. 0.25.
38. $(8/4)(0.5)=1$ W/m².
39. Tidak. Sumber lain, emission, dan indirect masih dapat berkontribusi.
40. Sebagian titik emitter mungkin terlihat sementara bagian lain terhalang.

## Evaluasi mandiri

1. Sumber titik isotropik memancarkan 48π W. Penerima kecil berjarak 3 m dengan cosinus datang 0.5. Hitung intensity dan irradiance.
2. Turunkan integral cosinus pada hemisphere satuan dan jelaskan mengapa radiance konstan L0 menghasilkan irradiance πL0, bukan 2πL0.
3. Dengan dua pita gelombang A=(2,1), B=(1,2), sensor yang menjumlahkan keduanya dan reflektansi R=(0.25,0.75), tunjukkan respons sebelum dan sesudah refleksi. Apa keterbatasan operasi channel?
4. Sebuah BRDF diffuse konstan 0.5 sr⁻¹. Hitung reflektansi hemisferis, tentukan apakah pasif, dan tentukan konstanta yang benar untuk rho=0.5.
5. Udara ke dielectric eta=1.6 pada normal. Hitung F0 serta fraksi daya transmisi lossless. Jika arah dibalik dan sudut 60°, analisis TIR.
6. Conductor dengan eta=3,k=4 dari udara. Hitung F0. Jelaskan mengapa satu angka ini tidak mencukupi untuk merepresentasikan logam berwarna pada semua arah.
7. Hitung D GGX alpha=0.5 pada n·h=1 dan pada n·h=0. Bandingkan dan jelaskan mengapa nilai lebih besar dari 1 pada arah puncak tidak otomatis salah.
8. Pada workflow sederhana, C komponen linear 0.8, m=0.25, r=0.6, alpha=r². Hitung F0, alpha, dan kd jika F pada arah yang digunakan adalah 0.4. Nyatakan batas model.
9. Lambert rho=0.8 disinari point light I=50 W/sr pada r=5 dan cosinus receiver 0.75. Hitung irradiance dan radiance direct jika terlihat, lalu jika terhalang.
10. Emitter area memiliki L_e=4 W/(m² sr), BRDF Lambert rho=0.5, cosinus receiver 0.5 dan emitter 1, jarak 2 m, PDF uniform area 0.5 m⁻²; V=1. Hitung estimator satu sampel dan jelaskan mengapa nilai tersebut bukan jaminan hasil integral tepat.

## Pembahasan evaluasi

**1.** Intensity isotropik $48\pi/(4\pi)=12$ W/sr. Irradiance adalah

```math
E=\frac{12}{3^2}\cdot0.5=\frac23\ \mathrm{W/m^2}.
```

**2.** Elemen sudut ruang adalah $\sin\theta\,d\theta\,d\phi$. Jadi:

```math
\int_{\Omega^+}\cos\theta\,d\omega
=2\pi\left[\tfrac12\sin^2\theta\right]_0^{\pi/2}=\pi.
```

Tanpa cosinus, integral menjadi $2\pi$, tetapi itu mengukur sudut ruang hemisphere, bukan irradiance yang memperhitungkan projected area.

**3.** Kedua respons awal sama, 3. A setelah refleksi menjadi (0.5,0.75) dengan respons 1.25; B setelah refleksi menjadi (0.25,1.5), respons 1.75. Sensor awal kehilangan informasi distribusi, sehingga operasi berbasis satu respons awal saja tidak dapat membedakan hasil. Analogi ini berlaku pada proyeksi spektral lebih umum.

**4.** Reflektansi = $0.5\pi\approx1.571$, yang melanggar sifat pasif. Agar rho=0.5, BRDF yang benar $0.5/\pi\approx0.159$ sr⁻¹.

**5.** F0 = $(0.6/2.6)^2=9/169\approx0.05325$. Pada antarmuka lossless normal, fraksi daya transmisi = $160/169\approx0.94675$. Balik arah dari 1.6 menuju 1: $\sin60^\circ\approx0.866>1/1.6=0.625$, sehingga TIR dan F=1.

**6.** $F_0=((3-1)^2+16)/((3+1)^2+16)=20/32=0.625$. Nilai ini hanya pada sudut normal dan satu pasangan parameter. Logam berwarna membutuhkan respons yang bervariasi terhadap panjang gelombang dan sudut.

**7.** $\alpha^2=0.25$. Pada c=1, penyebut $\pi(0.25)^2$, sehingga D=4/π. Pada c=0, D=0.25/π. Puncaknya 16 kali nilai pada c=0. D adalah densitas area normal, bukan probabilitas per arah; integrasi dengan faktor projected area menghasilkan satu.

**8.** $F_0=0.75(0.04)+0.25(0.8)=0.23$. Alpha=0.36, kd=$0.75(1-0.4)=0.45$. Angka ini berasal dari konvensi art workflow dan alokasi energi sederhana; bukan jaminan BRDF campuran lengkap konservatif tanpa audit integral dan model yang sesuai.

**9.** E=$50(0.75)/25=1.5$ W/m². Dengan V=1, radiance $0.8(1.5)/\pi=1.2/\pi$ W/(m² sr). Dengan V=0, kontribusi direct point light adalah nol pada kedua besaran receiver; indirect dan sumber lain tidak dihitung.

**10.** BRDF $0.5/\pi$. Estimator:

```math
\frac{4(0.5/\pi)(0.5)(1)}{2^2(0.5)}
=\frac{0.5}{\pi}\ \mathrm{W/(m^2\,sr)}.
```

Nilai itu satu sampel pada y tertentu. Geometri, visibility dan BRDF dapat berubah terhadap y, sehingga estimator memiliki varians. Dengan PDF area yang sah, ekspektasi estimator sama dengan integral model.

## Jejak sumber dan batas

- **K53** Pharr, Jakob, Humphreys, *Physically Based Rendering*, edisi 4. [§4.1 Radiometry](https://pbr-book.org/4ed/Radiometry,_Spectra,_and_Color/Radiometry), §4.1.1–4.1.4 tentang besaran, proyeksi, arah, distribusi spektral dan photometry; [§4.3 Surface Reflection](https://pbr-book.org/4ed/Radiometry,_Spectra,_and_Color/Surface_Reflection), §4.3.1 BRDF/BTDF dan batas konservasi/reciprocity; [§4.6 Color](https://pbr-book.org/4ed/Radiometry,_Spectra,_and_Color/Color) pengantar dan XYZ tentang projection dan metamer; [§9.1 BSDF Representation](https://pbr-book.org/4ed/Reflection_Models/BSDF_Representation), §9.1.1 konvensi orientasi; [§9.2 Diffuse Reflection](https://pbr-book.org/4ed/Reflection_Models/Diffuse_Reflection) normalisasi Lambert; [§9.3 Specular Reflection and Transmission](https://pbr-book.org/4ed/Reflection_Models/Specular_Reflection_and_Transmission), §9.3.1–2, §9.3.4–6 tentang dielectric/conductor, Snell dan Fresnel; [§9.6 Roughness Using Microfacet Theory](https://pbr-book.org/4ed/Reflection_Models/Roughness_Using_Microfacet_Theory), §9.6.1–3 distribusi dan masking-shadowing, bagian awal §9.6.4 visible normals; [§9.4 Conductor BRDF](https://pbr-book.org/4ed/Reflection_Models/Conductor_BRDF), evaluasi rough conductor dan PDF refleksi; [§9.7 Rough Dielectric BSDF](https://pbr-book.org/4ed/Reflection_Models/Rough_Dielectric_BSDF), bagian rough dielectric PDF dan evaluasi komponen refleksi/transmisi (sebagai pembatas ruang lingkup); [§12.2 Point Lights](https://pbr-book.org/4ed/Light_Sources/Point_Lights) unit intensity dan inverse-square/delta, [§12.4 Area Lights](https://pbr-book.org/4ed/Light_Sources/Area_Lights) emission/area visibility. Bagian-bagian ini diperiksa dari isi aktual referensi.
- Sumber resmi tambahan: [Khronos glTF 2.0 §3.9.2 Metallic-Roughness Material dan §5.22](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#metallic-roughness-material), kontrak base color dan metalness, roughness, texture factors. Pemetaan parameter dan alokasi energi dalam bab ini adalah model pedagogis, bukan klaim reproduksi persis seluruh appendix model atau renderer tertentu.
- **K54** Vulkan v1.4.372 snapshot 52a587d618bb7be59f3ed023843ac813c65c2247, [formats.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/formats.adoc) blob 4bebbb231459256b13801bb7f86c5fc376167464 dan [images.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/images.adoc) blob 5a31724b3c8bb1d56d9953fd85c525c3ed4a213d untuk representasi data texture yang dirujuk melalui bab sebelumnya. Vulkan menyediakan mekanisme eksekusi graphics; ia tidak menentukan model material PBR tertentu.

Naskah berisi formulasi, derivasi dan latihan orisinal untuk kondisi yang dinyatakan. Belum mencakup implementasi full light transport, semua bentuk BTDF, multiple scattering microfacet, pengukuran optical constants, normal-map energy correction, maupun validasi shader/device. Tidak menggunakan angka material fiktif sebagai klaim sifat material terukur.
