# Bab 4.1 A — Tekstur, sampling dan pengolahan warna

Gambar yang meyakinkan membutuhkan lebih dari model geometri. Kita perlu mengetahui nilai permukaan pada posisi tertentu, bagaimana mengambil nilai itu dari data diskret, serta bagaimana mengubah besaran cahaya menjadi sinyal untuk layar.

Bab ini menggunakan model numerik sederhana di CPU. Ia bukan pengujian implementasi sampler GPU.

## GEV04.01 — Image texture, koordinat UV dan addressing

*Texture* berasal dari Latin *texere*, menenun. Tekstur adalah fungsi yang memberikan parameter permukaan berdasarkan lokasi. Image texture menyimpan sampel diskret fungsi tersebut dalam array.

Texel (*texture element*) berbeda dari pixel framebuffer. Sebuah pixel dapat mengambil informasi dari beberapa texel, dan satu texel dapat terlihat pada banyak pixel.

UV adalah koordinat parameter dua dimensi, biasanya ditulis $(u,v)$. Pada image berukuran $W\times H$ dalam model koordinat ternormalisasi, titik tengah texel dengan indeks $i,j$ berada pada:

```math
u_i=\frac{i+\tfrac12}{W},\qquad
v_j=\frac{j+\tfrac12}{H}.
```

Dengan W=4, pusat texel pertama pada u=0.125. Ujung u=0 dan u=1 adalah batas, bukan dua pusat texel.

Kita memilih konvensi baris j=0 sebagai awal v untuk contoh ini. Orientasi foto, UV mesh dan transformasi yang diterapkan loader harus konsisten; membalik v sembarangan dapat memperbaiki satu model dan merusak model lain.

### Addressing

Bagaimana sampler menangani indeks di luar image? Pada koordinat texel integer, model repeat memakai modulus positif W. Clamp-to-edge memilih elemen batas terdekat. Clamp-to-border memberi nilai border pada lokasi yang berada di luar menurut kontrak sampler.

Untuk W=4 dan i=-1, repeat memilih 3; clamp-to-edge memilih 0. Mirrored repeat mengulang dengan orientasi bergantian. Misalnya pola indeks valid untuk i=0 hingga 7 adalah 0,1,2,3,3,2,1,0.

Dalam filter yang mengambil beberapa tetangga, aturan address diterapkan pada indeks sampel yang diperlukan, bukan hanya mengubah satu koordinat lalu membuang tetangga di luar.

Pada Vulkan, normalisasi serta mode U/V/W merupakan state sampler, dengan aturan tambahan untuk image cube, koordinat tidak ternormalisasi, dan tipe operasi tertentu. Tidak semua mode tersedia untuk semua kombinasi konfigurasi.

## GEV04.02 — Nearest dan interpolasi bilinear

Nearest dalam model 2D memilih satu texel. Untuk sampel yang tidak tepat di batas antartexel, indeks awalnya adalah $\lfloor uW\rfloor,\lfloor vH\rfloor$, kemudian aturan address diterapkan.

Linear filtering pada 2D menggabungkan empat tetangga. Ubahlah posisi ternormalisasi menjadi posisi dalam kisi pusat texel:

```math
x=uW-\tfrac12,\qquad y=vH-\tfrac12.
```

Tuliskan $i=\lfloor x\rfloor$, $j=\lfloor y\rfloor$, $a=x-i$, dan $b=y-j$. Nilai pada empat texel adalah $C_{00},C_{10},C_{01},C_{11}$.

```math
C=(1-a)(1-b)C_{00}+a(1-b)C_{10}
+(1-a)bC_{01}+abC_{11}.
```

Ini interpolasi bilinear: dua interpolasi sepanjang u, lalu satu interpolasi hasil sepanjang v.

Bobot selalu tidak negatif karena a dan b berada pada interval [0,1). Jumlahnya:

```math
(1-b)((1-a)+a)+b((1-a)+a)=1.
```

Maka hasil skalar terletak antara nilai tetangga minimum dan maksimum.

Ambil empat nilai 0, 4, 8, 12. Pada a=0.25, b=0.5, baris pertama memberi 1, baris kedua 9, dan rata-rata keduanya 5.

Filter bilinear mengurangi batas blok yang tajam saat magnification; ia tidak dapat menciptakan detail yang tak tersimpan. Saat minification berat, empat texel juga belum cukup mewakili wilayah yang sangat luas.

## GEV04.03 — Mipmapping, footprint dan turunan

Mipmap menyimpan beberapa versi tekstur yang telah diperkecil dan diprefilter. Nama historis MIP berasal dari ungkapan Latin *multum in parvo*, banyak dalam sedikit ruang.

Pada chain 8x8, ukuran ideal berturut-turut 8x8, 4x4, 2x2, 1x1. Dengan format 4 byte/texel, seluruh chain memerlukan 4(64+16+4+1)=340 byte secara nominal.

Mip yang baik tidak sekadar membuang sampel. Ia mengurangi kandungan frekuensi yang tidak dapat diwakili oleh resolusi baru.

### Footprint pada texture space

Satu langkah pixel layar dapat mengubah koordinat UV. Gunakan turunan parsial terhadap posisi layar x dan y.

```math
\mathbf d_x=
\left(W\frac{\partial u}{\partial x},H\frac{\partial v}{\partial x}\right),\quad
\mathbf d_y=
\left(W\frac{\partial u}{\partial y},H\frac{\partial v}{\partial y}\right).
```

Satuan kedua vektor adalah texel per pixel pada level dasar. Perkiraan sederhana untuk diameter footprint isotropik:

```math
r=\max(\|\mathbf d_x\|,\|\mathbf d_y\|),\qquad
\lambda=\log_2(\max(r,\varepsilon)).
```

Ambil epsilon positif kecil untuk menghindari log nol dalam model. Jika r=4, LOD (level of detail) kira-kira 2. Jika r=0.5, LOD mentah -1 menunjukkan magnification.

Ini pendekatan pendidikan, bukan rumus lengkap Vulkan. Vulkan mempunyai aturan pemilihan LOD, bias, clamp, mip yang tersedia, anisotropy dan implementasi terkait. Derivative implisit memakai koordinat invocation tetangga yang memenuhi aturan operasi derivative; dapat tidak tepat atau undefined ketika syarat tidak dipenuhi, misalnya kontrol nonuniform tertentu.

Untuk tekstur 512x256, jika perubahan u per pixel x adalah 1/128 dan v tidak berubah, komponen x adalah 4 texel/pixel. Tanpa perubahan yang lebih besar pada arah y, pilih kira-kira mip 2.

## GEV04.04 — Trilinear dan anisotropic filtering

Trilinear pada tekstur 2D bermip berarti bilinear dalam dua level mip tetangga dan interpolasi linear antara hasilnya. Ini bukan sampling volume 3D, walaupun istilah sama juga dapat digunakan dalam konteks lain.

Jika LOD 2.25 dan hasil bilinear mip 2 sebesar 0.8 serta mip 3 sebesar 0.4, hasil campuran adalah:

```math
(1-0.25)(0.8)+0.25(0.4)=0.7.
```

Pilih dua level dalam chain yang valid. Jika hanya tersedia satu level, tidak ada level tambahan yang bisa dimunculkan filter.

Anisotropi berarti ukuran atau sifat berbeda menurut arah. Ketika permukaan dilihat miring, footprint texture space dapat sangat panjang pada satu arah dan sempit pada arah lain. Memakai satu mip isotropik yang cukup kasar untuk arah panjang dapat mengaburkan detail pada arah sempit.

Sebagai model, anggap footprint 12 texel sepanjang satu sumbu dan 2 texel pada sumbu lain. Rasionya 6:1. Filter anisotropik mencoba mengikuti bentuk footprint ini, misalnya melalui sejumlah sampel dengan filter yang memperhatikan arah.

Model implementasi anisotropik GPU bersifat implementation-dependent di Vulkan. maxAnisotropy bukan janji jumlah tap tepat maupun biaya tetap. Aplikasi harus memeriksa dukungan samplerAnisotropy, mengaktifkan fitur bila diperlukan, dan memilih nilai sah sesuai batas perangkat maxSamplerAnisotropy.

## GEV04.05 — Ruang warna, linear light dan sRGB

Warna RGB membutuhkan ruang warna: definisi primaries, white point dan transfer function, bukan tiga angka tanpa konteks.

Dalam ruang RGB linear-light yang sama, menggandakan nilai menggandakan kontribusi cahaya model. Dalam encoding sRGB nonlinear, hubungan itu tidak linear.

Untuk nilai sRGB standar c pada [0,1], konversi ke nilai linear l:

```math
l(c)=
\begin{cases}
c/12.92,&c\le0.04045,\\
((c+0.055)/1.055)^{2.4},&c>0.04045.
\end{cases}
```

Konversi balik untuk l pada [0,1]:

```math
c(l)=
\begin{cases}
12.92l,&l\le0.0031308,\\
1.055l^{1/2.4}-0.055,&l>0.0031308.
\end{cases}
```

Berikut konsekuensi yang sering terlihat pada hasil karakter 3D. Nilai sRGB 0.5 setara linear sekitar 0.214. Jika kita rata-ratakan hitam dan putih secara linear, hasilnya 0.5 dalam ruang linear, yang perlu di-encode menjadi sekitar 0.735 sRGB agar ditampilkan sesuai.

Merata-ratakan dua kode sRGB menjadi 0.5 terlebih dahulu menghasilkan rata-rata energi yang berbeda.

### Warna dan data material

Base color dan emissive yang memang disimpan dalam encoding sRGB perlu didecode sekali. Peta roughness, metallic, normal atau data mask umumnya bukan sinyal intensitas sRGB; patuhi kontrak aset. Jangan men-decode alpha sebagai sRGB.

Pada Vulkan, format seperti VK_FORMAT_R8G8B8A8_SRGB menyatakan komponen RGB tersimpan nonlinear; operasi sampling biasa mengonversinya ke linear untuk penggunaan filter yang sesuai. Format UNORM biasa tidak melakukan decode warna itu. Jika sudah memakai image view sRGB, jangan kembali menerapkan decode manual tanpa alasan.

Konversi sRGB menangani transfer function. Mengubah primaries atau white point membutuhkan transform warna tersendiri. Ia tidak menyesuaikan pencahayaan model secara otomatis.

## GEV04.06 — Alpha straight dan premultiplied blending

Alpha dapat memodelkan coverage atau opacity sesuai kontrak. Alpha tidak otomatis merupakan koefisien transmisi fisik kaca.

Straight color C disimpan tanpa perkalian alpha. Premultiplied color $P=\alpha C$ menyimpan kontribusi warna yang sudah tertimbang.

Untuk komposisi *source over* dengan premultiplied color:

```math
P_o=P_s+(1-\alpha_s)P_d,\qquad
\alpha_o=\alpha_s+(1-\alpha_s)\alpha_d.
```

Jika hasil ingin direpresentasikan sebagai straight color dan alpha output positif, gunakan $C_o=P_o/\alpha_o$. Bila alpha output nol, straight color tidak dapat dipulihkan secara unik; gunakan konvensi nol.

Ambil satu komponen warna: source C=0.8, alpha=0.25, destination C=0.4, alpha=1. Premult source 0.2 dan dest 0.4. Hasil 0.2+0.75(0.4)=0.5, dengan alpha 1.

Pada Vulkan fixed-function blending untuk source straight atas destination opaque atau destination premultiplied yang konsisten, gunakan faktor warna SRC_ALPHA dan ONE_MINUS_SRC_ALPHA. Untuk source premultiplied, gunakan ONE dan ONE_MINUS_SRC_ALPHA. Faktor alpha source ONE, destination ONE_MINUS_SRC_ALPHA untuk rumus coverage output di atas.

Jika menggabungkan dua layer straight dengan alpha destination kurang dari satu, jangan memperlakukan formula RGB sederhana sebagai straight output umum tanpa perkalian alpha destination dan normalisasi.

Filtering premultiplied dapat mencegah halo dari texel transparan yang RGB-nya tidak mewakili kontribusi terlihat. Kontrak encoding dan premultiplication harus disepakati: lakukan perkalian di ruang linear, bukan sembarang pada kode nonlinear.

Blending source-over berurutan bukan operasi komutatif. Transparansi scene membutuhkan kebijakan urutan atau metode OIT tersendiri. Pengurutan berdasarkan pusat objek bukan solusi sempurna untuk semua mesh.

## GEV04.07 — HDR, exposure dan tone mapping

HDR (*high dynamic range*) menyimpan atau mengolah rentang intensitas yang lebih luas daripada rentang keluaran yang terbatas. Nilai scene-linear dapat melebihi 1.

Exposure dalam model sederhana adalah pengali intensitas. Bila EV dipakai sebagai jumlah stop yang diterapkan pada nilai scene:

```math
x=2^{EV}L.
```

EV=1 menggandakan L, EV=-1 membaginya dua. Ini definisi kompensasi relatif dalam model, bukan rumus kalibrasi kamera penuh.

Jika menulis nilai 0.5, 2 dan 8 langsung ke representasi UNORM, nilai di atas 1 akan kehilangan perbedaan melalui clipping atau clamping sesuai operasi. Tone mapping memilih cara memadatkan rentang sebelum encoding keluaran.

Kurva global sederhana seperti Reinhard:

```math
T(x)=\frac{x}{1+x},\qquad x\ge0.
```

T(0.5)=1/3, T(2)=2/3, T(8)=8/9. Turunannya positif, $T'(x)=1/(1+x)^2$. Maka nilai terang tetap berurutan tetapi jaraknya makin dipadatkan.

Ini kurva skalar, bukan rekonstruksi seluruh metode fotografis Reinhard dkk. Pemetaan luminance, chroma, gamut dan adaptasi spasial merupakan keputusan tambahan. Menggunakan kurva nonlinear per channel dapat mengubah perbandingan channel dan penampilan warna.

Urutan pipeline sederhana: shading scene-linear → exposure → tone mapping → transform/output color sesuai target → encode.

Jangan menyamakan HDR format float dengan output HDR monitor; format buffer, transfer, color space hasil presentasi, sistem operasi dan display harus cocok. Bab ini tidak mengklaim dukungan HDR perangkat tertentu.

## GEV04.08 — Format tekstur, kompresi dan dukungan fitur

Format menentukan representasi texel. UNORM mengubah bilangan tak bertanda menjadi nilai ternormalisasi; SFLOAT menyimpan pola floating-point; format SRGB menerapkan encoding warna yang relevan; format block compressed menyimpan sekumpulan texel sebagai satu blok.

RGBA8 memiliki 4 byte nominal per texel. Untuk image 1024x1024 tanpa mip, ukuran nominal:

```math
1024^2\cdot4=4194304\ \text{byte}=4\ \text{MiB}.
```

Format blok 4x4 dengan 8 byte per blok, seperti contoh BC1, memiliki nominal 4 bit per texel pada ukuran kelipatan blok. Untuk image 10x7, jumlah blok adalah $\lceil10/4\rceil\lceil7/4\rceil=3\cdot2=6$, jadi 48 byte. Tidak boleh membagi ukuran pixel dengan 16 lalu membulatkan hanya sekali.

Ukuran payload nominal bukan actual allocation device memory. Alignment, tiling, metadata, mip, array layer dan padding dapat menambah kebutuhan resource.

BC, ETC2/EAC, dan ASTC mempunyai format serta kemampuan berbeda. Pilih format berdasarkan kebutuhan channel, kualitas, jenis data, dan dukungan perangkat. Kompresi lossy dapat merusak normal atau mask jika format dan setting keliru.

Dalam Vulkan, periksa format properties pada tiling yang digunakan; bit SAMPLED_IMAGE dan SAMPLED_IMAGE_FILTER_LINEAR untuk penggunaan sampling linear yang relevan; COLOR_ATTACHMENT_BLEND untuk blending. Periksa image format properties juga bila kombinasi jenis image, usage, tiling, dan flags harus didukung. Dukungan format bukan izin semua penggunaan.

Feature textureCompressionBC, ETC2 atau ASTC_LDR mempunyai jaminan yang ditentukan per spec; bila feature group tidak diaktifkan, jangan menyimpulkan semua format individual otomatis tidak dapat digunakan. Query properti aktual dan patuhi feature rules. Siapkan fallback sesuai kebutuhan.

## GEV04.09 — Aliasing, sampling dan rekonstruksi

*Alias* berarti informasi lain yang tampak sama. Dalam sampling, sinyal frekuensi berbeda dapat menghasilkan sampel identik sehingga informasi asli tidak dapat dibedakan.

Ambil frekuensi $f$ dalam siklus per satuan dan laju sampling $f_s$. Sampel sinus di $t=n/f_s$ untuk f dan $f+kf_s$ sama:

```math
\cos(2\pi(f+kf_s)n/f_s)
=\cos(2\pi fn/f_s+2\pi kn)
=\cos(2\pi fn/f_s).
```

Ini bukan sekadar masalah bentuk pixel: data diskret sendiri tidak dapat membedakan dua sinyal itu.

Dengan laju 8 sampel per satuan, frekuensi 3 dan 11 menghasilkan sampel cosinus sama. Frekuensi Nyquist adalah 4. Untuk sinyal bandlimited di bawah Nyquist dan asumsi sampling/reconstruction ideal, rekonstruksi sinc dapat memulihkan sinyal. Pada tepat frekuensi Nyquist, kasus fase batas memerlukan perhatian; jangan menyatakan semua sinyal batas selalu dapat dipulihkan dari sampel sembarang.

Prefilter low-pass mengurangi frekuensi yang terlalu tinggi sebelum downsampling. Filter box atau linear praktis bukan low-pass ideal, tetapi dapat mengurangi artefak tertentu.

Edge geometri dan hard shadow bukan tekstur bandlimited. Mipmap tidak menghilangkan semua aliasing scene. MSAA, supersampling, temporal jitter dan reconstruction menangani aspek berbeda. TAA dapat memperkenalkan ghosting; tidak ada metode universal tanpa kompromi.

### Fixture CPU

<!-- python-test: gev04-sampling-color-math -->
```python
import math

def near(a, b):
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)

def decode(c):
    assert 0 <= c <= 1
    return c / 12.92 if c <= 0.04045 else ((c + .055) / 1.055) ** 2.4

def encode(l):
    assert 0 <= l <= 1
    return 12.92*l if l <= .0031308 else 1.055*l**(1/2.4)-.055

def bilinear(c00, c10, c01, c11, a, b):
    low = (1-a)*c00 + a*c10
    high = (1-a)*c01 + a*c11
    return (1-b)*low + b*high

def address(i, size, mode):
    if mode == "repeat":
        return i % size
    if mode == "edge":
        return min(size-1, max(0, i))
    raise ValueError(mode)

def over(ps, a, pd, b):
    return ps + (1-a)*pd, a + (1-a)*b

assert address(-1, 4, "repeat") == 3
assert address(-1, 4, "edge") == 0
assert near(bilinear(0, 4, 8, 12, .25, .5), 5)
assert near(math.log2(max(math.hypot(4,0), math.hypot(0,2))), 2)
assert near(.75*.8 + .25*.4, .7)
assert near(decode(.5), .21404114048223255)
assert near(encode(.5), .7353569830524495)
for c in [0, .02, .2, .5, .9, 1]:
    assert near(encode(decode(c)), c)
p, a = over(.25*.8, .25, .4, 1)
assert near(p, .5) and near(a, 1)
tone = lambda x: x/(1+x)
assert near(tone(8), 8/9)
assert math.ceil(10/4)*math.ceil(7/4)*8 == 48
for n in range(8):
    assert near(math.cos(2*math.pi*3*n/8),
                math.cos(2*math.pi*11*n/8))
```

Uji ini mengonfirmasi perhitungan yang dipilih. Ia tidak menguji presisi, feature support, operasi sampler, format presentasi, atau kualitas gambar pada GPU tertentu.

## Latihan bertahap

1. Apa beda texel dan pixel?
2. Pada W=8, u pusat texel ke-0?
3. Pada W=8, u pusat texel indeks 7?
4. Repeat i=-2 dengan W=5 memberi indeks berapa?
5. Clamp-to-edge untuk i=7, W=5?
6. Mengapa orientasi v harus ditentukan?
7. Jika u=0.3, W=10, berapa x untuk bilinear?
8. Pada x soal 7, berapa i dan a?
9. Jika dua texel 2 dan 6, interpolasi a=0.25 berapa?
10. Bila empat nilai sama dengan 9, hasil bilinear?
11. Empat nilai 0, 4, 8, 12 pada a=b=0.5 menghasilkan berapa?
12. Apa tujuan prefilter mip?
13. Chain persegi 16x16 sampai 1x1 memuat berapa level?
14. Jika r=8, LOD sederhana berapa?
15. Jika r=0.25, LOD mentah berapa?
16. Untuk W=256 dan du/dx=1/64, perubahan u dalam texel per pixel?
17. Jika LOD 1.5, dua hasil bilinear 0.2 dan 0.6, hasil trilinear?
18. Apa arti footprint 10x2 dalam rasio anisotropi?
19. Apakah maxAnisotropy=8 membuktikan tepat 8 kali sampling?
20. Mengapa patch miring dapat tampak kabur menggunakan mip isotropik?
21. Apakah kode sRGB 0.5 berarti intensitas linear 0.5?
22. Berapa kira-kira decode sRGB 0.5?
23. Berapa kira-kira encode linear 0.5?
24. Mengapa averaging cahaya dilakukan di linear-light?
25. Biasanya roughness berkontrak data linear atau sRGB?
26. Apakah alpha didecode dengan kurva RGB sRGB?
27. Straight C=0.6 alpha 0.5; premult P?
28. Source P=0.2 alpha 0.5, destination P=0.6 alpha 1; P out?
29. Berapa alpha output soal 28?
30. Apakah source-over komutatif?
31. EV=-2 memberi pengali exposure berapa?
32. Kurva tone T(x)=x/(1+x) pada x=3?
33. Mengapa HDR float buffer tidak otomatis menghasilkan output HDR?
34. RGBA8 32x32 memerlukan payload berapa byte?
35. Blok 4x4, 8 byte per blok pada image 5x9, payload berapa?
36. Apa beda payload nominal dengan device memory allocation?
37. Feature apa yang harus diperiksa untuk linear filter image format tertentu?
38. Dua frekuensi 2 dan 12 dengan laju sampling 10 dapat memberi sampel cosinus sama atau tidak?
39. Apa batas Nyquist jika laju 20?
40. Mengapa mipmap bukan obat semua aliasing?

## Pembahasan latihan

1. Texel adalah sampel fungsi tekstur; pixel adalah sampel atau lokasi image output.
2. 0.5/8=0.0625.
3. 7.5/8=0.9375.
4. 3.
5. 4.
6. Agar pemetaan baris image dan parameter mesh konsisten.
7. $3-0.5=2.5$.
8. i=2, a=0.5.
9. $0.75(2)+0.25(6)=3$.
10. 9, sebab jumlah bobot 1.
11. 6.
12. Mengurangi frekuensi yang terlalu tinggi untuk level lebih kasar.
13. Lima: 16,8,4,2,1.
14. 3.
15. -2.
16. 4.
17. 0.4.
18. 5:1.
19. Tidak; implementasi menentukan strategi.
20. Filter kasar pada dua arah mengurangi detail yang sebenarnya masih dapat dipertahankan pada arah sempit.
21. Tidak.
22. 0.214.
23. 0.735.
24. Agar operasi aritmetika mewakili kontribusi intensitas model.
25. Data linear, sesuai kontrak aset.
26. Tidak.
27. 0.3.
28. $0.2+0.5(0.6)=0.5$.
29. $0.5+0.5(1)=1$.
30. Tidak.
31. 1/4.
32. 3/4.
33. Format buffer bukan seluruh konfigurasi color space, transfer function dan display.
34. $32^2(4)=4096$ byte.
35. $\lceil5/4\rceil\lceil9/4\rceil8=48$ byte.
36. Alokasi nyata mencakup syarat layout, alignment, metadata dan kebutuhan lain.
37. SAMPLED_IMAGE dan SAMPLED_IMAGE_FILTER_LINEAR pada tiling yang relevan.
38. Ya, beda frekuensi adalah satu kali laju sampel.
39. 10 siklus per satuan.
40. Aliasing dapat berasal dari edge, shadow, temporal sampling dan sumber lain.

## Evaluasi mandiri

1. Image 8x4. Sampel u=0.3, v=0.5. Temukan posisi dalam kisi bilinear, indeks tetangga awal dan fraksi a,b. Empat nilai berturut 2,6,10,14; hitung hasil.
2. Image satu dimensi berisi nilai [10,20,30,40], u=0, filter linear. Hitung hasil dengan repeat dan clamp-to-edge. Jelaskan.
3. Untuk tekstur 1024x512, du/dx=1/256, dv/dx=0, du/dy=0, dv/dy=1/256. Hitung footprint model, LOD dan rasio sederhana antararah.
4. Mengapa trilinear dengan LOD isotropik tidak selalu mengatasi footprint 16x1? Usulkan kebijakan dengan tetap menyatakan batas klaim Vulkan.
5. Campurkan equal weight hitam sRGB 0 dan putih sRGB 1. Bandingkan pencampuran linear-light yang di-encode dan rata-rata kode sRGB langsung.
6. Source straight 0.8 alpha 0.25, destination straight 0.4 alpha 0.5. Hitung P output, alpha output dan straight color hasil.
7. Scene-linear 6 dengan EV=-1. Hitung nilai sesudah exposure dan tone T(x). Jelaskan tahapan berikutnya agar siap display.
8. Bandingkan payload level dasar RGBA8 dan format block 4x4 16 byte pada image 13x9. Nyatakan keputusan fitur jika ingin linear filtering.
9. Buktikan bahwa sinyal cosinus 1 dan 13 memberi sampel sama pada laju 12 untuk seluruh indeks integer.
10. Berikan rencana debugging apabila tekstur base color tampak terlalu gelap sementara roughness menjadi salah. Pisahkan encoding, filter, pencahayaan dan tone mapping.

## Pembahasan evaluasi

**1.** $x=8(0.3)-0.5=1.9$, $y=4(0.5)-0.5=1.5$. i=1, j=1; a=0.9 dan b=0.5. Tetangga ialah (1,1),(2,1),(1,2),(2,2). Interpolasi baris: 5.6 dan 13.6; campuran keduanya 9.6.

**2.** x=-0.5, jadi i=-1 dan a=0.5. Repeat mengubah -1 menjadi 3, tetangga selanjutnya indeks 0, campuran $(40+10)/2=25$. Clamp-to-edge mengubah -1 menjadi 0; kedua sampel adalah 10, sehingga hasil 10. Hal ini menjelaskan mengapa addressing diterapkan pada setiap tetangga.

**3.** d_x=(4,0), d_y=(0,2) texel/pixel. R maksimum 4, LOD mentah 2. Rasio panjang vektor 2:1 pada contoh ortogonal ini. Pada kasus turunan tidak ortogonal, rasio panjang dua vektor saja tidak sepenuhnya menentukan elips footprint.

**4.** Trilinear memilih mip yang seragam terhadap kedua arah; mip yang cukup kasar untuk panjang 16 dapat mengaburkan lebar 1. Anisotropic sampling dapat mengikuti orientasi footprint untuk menjaga lebih banyak detail. Periksa fitur dan limit perangkat; jangan menyimpulkan jumlah tap atau hasil persis sama pada semua implementasi.

**5.** Decode hitam dan putih menghasilkan 0 dan 1. Rata-rata linear =0.5. Encode hasilnya sekitar 0.735. Rata-rata kode langsung 0.5 didecode menjadi sekitar 0.214; berbeda dari rata-rata energi linear.

**6.** P source=0.2, P destination=0.2. Output $P_o=0.2+0.75(0.2)=0.35$. Alpha $0.25+0.75(0.5)=0.625$. Straight color $0.35/0.625=0.56$.

**7.** Exposure menghasilkan $6/2=3$. Tone menghasilkan $3/4=0.75$. Ini nilai linear hasil kurva model; kemudian lakukan transform/gamut mapping yang sesuai target dan encoding output. Jangan menerapkan sRGB dua kali apabila attachment melakukan encoding otomatis.

**8.** RGBA8: $13\cdot9\cdot4=468$ byte. Blok: $\lceil13/4\rceil\lceil9/4\rceil16=4\cdot3\cdot16=192$ byte. Ini payload nominal tanpa mip. Periksa properti format dengan tiling/usage sebenarnya, termasuk SAMPLED_IMAGE dan SAMPLED_IMAGE_FILTER_LINEAR. Jika format kompresi tidak didukung pada konfigurasi, pilih fallback.

**9.** Selisih frekuensi adalah 12. Pada $t=n/12$, sudut tambahan $2\pi(12)n/12=2\pi n$. Karena periodisitas cosinus, semua sampelnya sama. Sinyal kontinu di antara titik sampel masih berbeda.

**10.** Pastikan metadata base color sesuai sRGB dan decode sekali; roughness dibaca sebagai data menurut kontrak. Periksa format/view dan raw texel numerik, lalu uji nearest atau debug visual linear sample untuk mengisolasi masalah filter. Gunakan pencahayaan dan exposure yang diketahui, tone mapping konsisten, serta pembanding scene-linear. Jangan memperbaiki roughness dengan gamma yang dipilih berdasarkan penampilan saja.

## Jejak sumber dan batas

- **K53** Pharr, Jakob, Humphreys, *Physically Based Rendering*, 4th ed., [§10.1 Texture Sampling and Antialiasing](https://pbr-book.org/4ed/Textures_and_Materials/Texture_Sampling_and_Antialiasing) bagian awal dan 10.1.1, [§10.4 Image Texture](https://pbr-book.org/4ed/Textures_and_Materials/Image_Texture) definisi dan 10.4.1, [§8.1 Sampling Theory](https://pbr-book.org/4ed/Sampling_and_Reconstruction/Sampling_Theory) pengantar/Fourier, [§4.6 Color](https://pbr-book.org/4ed/Radiometry,_Spectra,_and_Color/Color) pengantar dan XYZ. Bagian terpilih dibaca dari isi aktual, tidak mengklaim seluruh chapter.
- **K54** Vulkan specification 1.4.372 snapshot 52a587d618bb7be59f3ed023843ac813c65c2247. [samplers.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/samplers.adoc), blob 6ef124346dc729115b1a0c859724bcba1be073ca, VkSamplerCreateInfo. [textures.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/textures.adoc), blob f66640d76e3912eabca5f2ea2d7c7768c9cbb16c, Derivative Image Operations, LOD Operation, Wrapping Operation, Texel Filtering dan Texel Anisotropic Filtering.
- [formats.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/formats.adoc), blob 4bebbb231459256b13801bb7f86c5fc376167464, Format Definition dan format features; [features.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/features.adoc), blob 2d4ff7d5647c596f9af5e5271d855fa36e7d52a5, samplerAnisotropy, textureCompressionBC/ETC2; [images.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/images.adoc), blob 5a31724b3c8bb1d56d9953fd85c525c3ed4a213d, numeric interpretation; [framebuffer.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/52a587d618bb7be59f3ed023843ac813c65c2247/chapters/framebuffer.adoc), blob 1627dde80903a44cc8d57290f1e1d021740bfaf1, Blending, Blend Factors dan konversi sRGB attachment. Blend formula berasal dari kontrak framebuffer, bukan fragops.
- Sumber tambahan resmi: [Khronos Data Format Specification 1.4 §13.3](https://registry.khronos.org/DataFormat/specs/1.4/dataformat.1.4.inline.html#sRGB) rumus EOTF dan invers; [glTF 2.0 §5.22.2](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#material-pbrmetallicroughness-basecolortexture) base color sRGB RGB dan alpha linear; Reinhard, Stark, Shirley, Ferwerda, [Photographic Tone Reproduction for Digital Images](https://web.tecgraf.puc-rio.br/~scuri/inf1378/pub/reinhard.pdf), pengantar dynamic range, sebagai konteks kurva skalar sederhana, bukan klaim implementasi seluruh metode.

Semua contoh, soal, solusi dan fixture dibuat orisinal. Model ini mengajarkan perhitungan dan batas kontrak; tidak menjadi bukti visual parity dengan renderer tertentu atau dukungan format, sampler, HDR pada device.
