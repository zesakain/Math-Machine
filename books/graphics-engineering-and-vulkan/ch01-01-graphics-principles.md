# Bab 1.1 A — Dari geometri, cahaya dan angka menuju citra

Kita akan membuat fondasi grafik yang diperlukan untuk memahami Vulkan dan, sesudahnya, driver Mesa. Matematika sebelumnya memberi vektor, transformasi, integral dan probabilitas. C++ memberi lifetime, resource dan concurrency. Kini kita menyatukan konsep itu untuk menghasilkan gambar.

Target kita bukan sekadar membuat satu segitiga muncul. Kita ingin memahami mengapa hasilnya benar, apa yang sebenarnya dihitung GPU, dan bagaimana memeriksa kegagalan.

## GEV01.01 — Rendering dan masalah invers

*Graphics* berakar pada Yunani *graphein*, menulis atau menggambar. *Rendering* dalam konteks ini berarti membentuk citra dari deskripsi adegan. Deskripsi itu memuat geometri, material, pencahayaan dan kamera.

Rendering adalah masalah maju: diberikan adegan dan aturan transport cahaya, hitung gambar. Merekonstruksi adegan dari foto adalah masalah invers yang umumnya tidak mempunyai satu jawaban. Bayangan gelap dapat berasal dari material gelap atau pencahayaan lemah.

Kita pisahkan dua pertanyaan:

1. Apakah sebuah bentuk terlihat pada posisi tertentu?
2. Bila terlihat, berapa banyak cahaya yang sampai ke sensor?

Jawab pertama dapat berguna dalam rasterizer. Jawab kedua memerlukan model cahaya. Renderer fotorealistik membutuhkan keduanya; rasterization dapat dipadukan dengan banyak teknik shading, sedangkan ray tracing juga memerlukan material dan sampling yang tepat.

## GEV01.02 — Scene, mesh dan primitive

Scene adalah himpunan objek dan aturan penampilan. Mesh adalah representasi permukaan dengan vertex, edge dan face. *Vertex* berasal dari Latin *vertere*, memutar; titik sudut adalah tempat perubahan arah pada poligon.

Segitiga memiliki tiga vertex yang tidak kolinear jika ingin memiliki luas positif. Dengan tiga titik $a,b,c$ di ruang tiga dimensi, vektor normal tak dinormalkan adalah

```math
n=(b-a)\times(c-a).
```

Luas segitiga:

```math
A=\frac12\lVert n\rVert.
```

Jika titik kolinear, $n=0$, luas nol, dan normal unit tidak dapat dibuat dengan membagi nol. Mesh production harus menangani degenerate primitive.

Primitive ialah bentuk dasar yang diproses algoritma, misalnya triangle. Satu vertex dapat memuat posisi, normal, UV, warna atau atribut lain. Posisi sama tidak berarti semua atribut sama, misalnya batas UV atau tepi tajam.

## GEV01.03 — Pixel, sample dan citra diskret

*Pixel* berasal dari gabungan picture dan element. Pixel citra digital adalah elemen representasi; pixel fisik monitor adalah perangkat pemancar cahaya. Keduanya tidak sama.

Sample adalah evaluasi suatu fungsi pada posisi tertentu. Kita akan memakai koordinat indeks integer $i,j$, dimensi $W,H$, dan pusat sample pedagogis $(i+1/2,j+1/2)$. Ini bukan klaim semua sample MSAA berlokasi di pusat.

Untuk array row-major satu kanal:

```math
k=jW+i,\qquad 0\le i<W,\quad 0\le j<H.
```

Untuk empat kanal interleaved berukuran satu byte, offset $4k$. Pada buffer dengan row pitch $P$ byte dan ukuran pixel $B$ byte:

```math
\operatorname{offset}=jP+iB.
```

Pitch dapat lebih besar daripada $WB$ karena padding. Jangan menduga setiap image GPU dapat dipetakan sebagai row-major linear; tiling dan layout adalah bagian kontrak resource.

## GEV01.04 — Geometri kamera dan visibilitas

Kamera memetakan informasi ruang ke citra dua dimensi. *Projection* berasal dari Latin *proicere*, melempar ke depan. Proyeksi perspektif membuat objek seukuran sama tampak lebih kecil saat lebih jauh.

Untuk model pinhole sederhana, dengan kamera di asal melihat arah positif $z$, titik $(x,y,z)$ untuk $z>0$ memiliki posisi film

```math
u=f\frac{x}{z},\qquad v=f\frac{y}{z},
```

dengan $f>0$ jarak bidang film virtual.

Jika $x=2$ dan $z=4$ dengan $f=1$, proyeksi $u=1/2$. Jika $z=8$, proyeksi $u=1/4$.

Ini konvensi khusus untuk model ini. Bab transformasi akan menggunakan konvensi kamera Vulkan yang dinyatakan dengan lengkap. Jangan campur handedness, arah pandang, dan sumbu buffer.

Visibilitas menyatakan apakah sebuah permukaan dapat dilihat dari titik pengamatan tanpa terhalang. Proyeksi saja tidak menjawabnya: dua objek dapat memproyeksikan ke koordinat sama.

## GEV01.05 — Warna linear dan encoding tampilan

Cahaya mempunyai distribusi spektral. Warna adalah representasi persepsi atau koordinat suatu color space. RGB tidak memberi informasi lengkap seluruh spektrum.

Kita dapat menyimpan kanal linear sebagai bilangan 0–1 untuk model sederhana. Linear artinya operasi seperti penjumlahan energi dapat dilakukan secara proporsional pada basis yang sesuai. Encoding tampilan seperti sRGB menggunakan fungsi transfer, sehingga rata-rata nilai encoded bukan rata-rata cahaya linear.

Pilih dua sample dengan intensitas linear 0 dan 1. Rata-rata energi adalah 0,5. Bila encode sRGB, nilai 0,5 linear menjadi sekitar 0,735. Merata-ratakan 0 dan 1 encoded memberi 0,5 encoded; decode menjadi sekitar 0,214 linear, terlalu gelap.

Kita tidak akan menganggap semua RGB sama: primaries, white point, transfer function dan domain harus diketahui. Model sederhana tidak identik dengan spectral rendering PBRT.

## GEV01.06 — Sampling, rekonstruksi dan aliasing

*Aliasing* berarti informasi berbeda tampak sama ketika diwakili oleh sample yang tidak cukup. Dalam grafik ia muncul sebagai tepi bergerigi, pola moiré atau flicker.

Misalnya sebuah pixel menutup interval $[0,1]$ dan nilai fungsi 1 pada bagian $[0,1/4]$, 0 di luar itu. Rata-rata area eksak adalah

```math
\int_0^1 f(x)\,dx=\frac14.
```

Satu sample pusat di $x=1/2$ menghasilkan 0. Empat sample pusat subinterval pada $1/8,3/8,5/8,7/8$ menghasilkan rata-rata $1/4$.

Hasil empat sample yang tepat pada contoh khusus bukan bukti semua fungsi direkonstruksi dengan empat sample. Sampling theorem membutuhkan asumsi bandlimit dan sampling rate yang tepat. Tepi diskontinu tidak bandlimited.

## GEV01.07 — Dua pendekatan: rasterization dan ray tracing

Rasterization mengubah primitive yang diproyeksikan menjadi sample yang tercakup pada layar. Kata *raster* merujuk pada pola grid atau sapuan baris. Ray tracing menelusuri sinar (*ray*) untuk mencari interaksi adegan.

Rasterizer umumnya mengolah segitiga menuju fragment, melakukan depth test dan shading. Ray tracer biasanya memulai dari kamera menuju adegan, mencari surface hit, lalu menghitung efek cahaya.

Keduanya dapat muncul bersama dalam renderer hybrid. Bayangan, pantulan, pencahayaan global, transparansi dan efek temporal dapat memiliki teknik yang berbeda.

Tidak tepat menyebut renderer tertentu selalu lebih fotorealistik semata karena memakai ray tracing. Model material, sampling, exposure, noise, filtering, denoise dan data scene menentukan kualitas.

## GEV01.08 — Oracle pertama: sample dan buffer CPU

*Oracle* adalah jawaban yang diketahui untuk memeriksa implementasi. Kita mulai dari image buffer 5×3 dengan pitch 24 byte dan empat channel. Hasil ditulis ke buffer CPU; tidak menghasilkan gambar sintetis untuk dibandingkan dengan software tertentu, tidak memakai GPU.

Fixture Python berikut menguji luas segitiga, alamat row-pitch, rata-rata sample dan transfer function sederhana. Ia sengaja tidak mengklaim menyamai kualitas renderer produksi.

<!-- python-test: gev-image-principles -->
```python
from math import sqrt, isclose
from fractions import Fraction as F

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
def cross(a,b):
    x,y,z=a
    p,q,r=b
    return y*r-z*q, z*p-x*r, x*q-y*p
def area(a,b,c):
    n=cross(sub(b,a),sub(c,a))
    return sqrt(sum(x*x for x in n))/2

assert area((0,0,0),(6,0,0),(0,4,0))==12
assert area((0,0,0),(2,2,2),(3,3,3))==0

w,h,b,pitch=5,3,4,24
buf=bytearray([255])*(h*pitch)
for j in range(h):
    for i in range(w):
        offset=j*pitch+i*b
        buf[offset:offset+b]=bytes((i,j,i+j,255))
assert list(buf[2*pitch+4*b:2*pitch+5*b])==[4,2,6,255]
for j in range(h):
    assert buf[j*pitch+w*b:(j+1)*pitch]==bytes([255])*4

def signal(x):
    return int(x < F(1,4))
assert signal(F(1,2))==0
assert sum(signal(F(2*k+1,8)) for k in range(4))/4==0.25

def encode(x):
    return 12.92*x if x<=0.0031308 else 1.055*x**(1/2.4)-0.055
def decode(s):
    return s/12.92 if s<=0.04045 else ((s+0.055)/1.055)**2.4
assert isclose(encode(0.5),0.7353569830524495)
assert isclose(decode(0.5),0.21404114048223255)
for n in range(1001):
    x=n/1000
    assert isclose(decode(encode(x)),x,rel_tol=1e-6,abs_tol=1e-8)
print("image principles: area, row-pitch, sample, 1001 transfer checks")
```

Buffer berukuran 72 byte dan memuat 60 byte pixel serta 12 byte padding. Kita memastikan padding tidak ditulis.

### Latihan

1. Apa beda rendering maju dan masalah invers?
2. Apa peran material dalam renderer?
3. Hitung luas segitiga (0,0,0),(3,0,0),(0,4,0).
4. Mengapa segitiga kolinear tidak mempunyai normal unit?
5. Bolehkah dua vertex dengan posisi sama memiliki UV berbeda?
6. Hitung indeks pixel (3,2) pada citra 8×4.
7. Hitung offset RGBA 4 byte pada indeks 19.
8. Hitung offset (3,2) jika row pitch 40.
9. Mengapa pitch tidak selalu W×B?
10. Apa beda pixel fisik dan sample fungsi?
11. Dengan f=2, x=3,z=6, hitung u.
12. Apa akibat z bertambah dua kali?
13. Mengapa projection tidak cukup untuk visibility?
14. Apa perbedaan warna dan spektrum?
15. Berapa rata-rata linear 0,2 dan 0,8?
16. Mengapa average encoded sRGB dapat salah?
17. Apa itu aliasing?
18. Hitung area signal bernilai 1 di seperempat interval.
19. Apakah sampling pusat selalu memberi average area?
20. Jelaskan beda rasterization/ray tracing.
21. Mengapa ray tracing tidak otomatis fotorealistik?
22. Sebutkan dua output yang dapat dipakai sebagai oracle.
23. Apa risiko membandingkan gambar dari dua renderer dengan exposure berbeda?
24. Apa ukuran buffer 7×4 dengan pitch 32?
25. Sebutkan tiga hal yang tidak diuji fixture.

### Jawaban

1. Rendering menghitung citra dari scene; invers mencoba menemukan scene dari citra yang mungkin tak unik.
2. Menentukan interaksi cahaya/permukaan.
3. Setengah 12 = 6.
4. Cross product nol sehingga norm nol.
5. Ya, untuk seam/batas normal/material.
6. 2×8+3=19.
7. 76 byte.
8. 2×40+3×4=92 byte.
9. Padding/alignment atau layout khusus; tidak selalu bisa dimap linear.
10. Sample bilangan atau nilai fungsi, pixel monitor perangkat.
11. 1.
12. u menjadi separuh jika x dan f tetap.
13. Dua objek dapat memproyeksikan ke lokasi sama tetapi berbeda depth.
14. Spektrum distribusi fisik panjang gelombang; warna representasi persepsi/basis.
15. 0,5.
16. Transfer nonlinear, hasil encoded bukan rata-rata energi.
17. Hilangnya perbedaan signal saat sampling tidak memadai.
18. 1/4.
19. Tidak.
20. Raster primitive ke coverage; ray menelusuri interaksi adegan.
21. Material, cahaya, data scene, noise, filtering dan exposure penting.
22. Luas segitiga analitik, offset buffer yang dihitung tangan.
23. Perbedaan exposure dapat disalahartikan sebagai perbedaan material.
24. 4×32=128 byte.
25. GPU, shading material penuh, visibility 3D, hardware display, Vulkan WSI.

### Evaluasi

E1. Jelaskan dua representasi scene dan citra. E2. Turunkan offset padded. E3. Buat satu signal yang miss pada sample pusat. E4. Bandingkan linear vs encoded. E5. Tentukan batas klaim renderer/fixture.

### Solusi

E1. Scene mendeskripsikan geometri, material, lampu, kamera; citra mendeskripsikan sample/reconstruction dalam ruang warna. E2. Setiap j melewati pitch P, i melewati B byte; $jP+iB$. E3. Signal seperempat tepi seperti GEV01.06. E4. Rata energy computed linear lalu encode, bukan sebaliknya. E5. Fixture finite CPU, tidak menyatakan API driver atau renderer berkualitas produksi.

Target 16/20 (4 per soal).

**Kredit:** K53 Pharr, Jakob, Humphreys *Physically Based Rendering: From Theory to Implementation*, 4e, official actual §§1.2,4.6,8.1 (pengantar rendering, color, sampling). K54 Vulkan 1.4.372 official spec/documentation snapshot 52a587d618bb7be59f3ed023843ac813c65c2247. Contoh, fixture dan latihan orisinal.
