# Bab 6.1 A — Ray dan perpotongan geometri

Bayangkan kamera ingin mengetahui permukaan pertama yang terlihat pada satu arah. Kita tidak perlu menggerakkan foton satu per satu. Kita dapat menyatakan garis terarah sebagai fungsi matematis lalu menghitung perpotongannya dengan bentuk geometris.

## GEV06.01 — Parameter ray dan transformasi

Ray berarti sinar atau garis setengah tak terbatas dengan asal dan arah. Titik pada ray dinyatakan:

```math
\mathbf{r}(t)=\mathbf{o}+t\mathbf{d},\qquad t\geq0
```

O adalah titik asal, d vektor arah tidak nol, dan t parameter. Jika norma d sama dengan 1, t menyatakan jarak dari asal dalam satuan koordinat. Jika d=(0,0,2), t=3 berarti perpindahan 6 satuan, bukan 3.

Bentuk affine $T(\mathbf{x})=M\mathbf{x}+\mathbf{a}$ mentransformasikan titik dan vektor berbeda. Dengan menyisipkan persamaan ray:

```math
T(\mathbf{r}(t))=(M\mathbf{o}+\mathbf{a})+t(M\mathbf{d})
```

Vektor arah tidak menerima translasi. Jika M invertible, transformasi ray dari world ke object space menggunakan invers affine. Parameter t tetap sama jika arah hasil transformasi tidak dinormalisasi.

Contoh skala object-to-world diagonal (2,3,1). Ray world asal (0,0,0) arah (1,0,0). Di object space arah menjadi (1/2,0,0). Jika perpotongan object ditemukan pada t=2, world hit berada di (2,0,0). Jika arah object dinormalisasi ke (1,0,0), parameter baru t'=1 pada titik object yang sama. Konversi kembali diperlukan: $t=t'/\lVert M^{-1}\mathbf d\rVert=2$.

Transformasi normal memakai inverse transpose dari bagian linear agar tetap tegak lurus tangent. Ini bukan transformasi ray. Skala nol membuat invers tidak tersedia. Untuk proyeksi perspektif umum, transformasi bukan affine pada koordinat Kartesius setelah pembagian w; rumus invariansi parameter di atas tidak berlaku begitu saja.

Dasar epistemologis: persamaan dibuktikan dengan substitusi aljabar. Ray dalam renderer adalah model optika geometris, bukan bukti bahwa seluruh efek gelombang cahaya dicakup.

## GEV06.02 — Interseksi sphere dan akar kuadrat stabil

Sphere adalah permukaan bola, bukan seluruh volume padat. Titik $\mathbf{x}$ berada di permukaan berpusat c berjari-jari R jika:

```math
\lVert\mathbf{x}-\mathbf c\rVert^2=R^2
```

Masukkan ray, definisikan m=o-c, lalu gunakan distributivitas dot product.

```math
(\mathbf m+t\mathbf d)\cdot(\mathbf m+t\mathbf d)=R^2
```

```math
at^2+bt+c_0=0
```

```math
a=\mathbf d\cdot\mathbf d,\quad
b=2\mathbf m\cdot\mathbf d,\quad
c_0=\mathbf m\cdot\mathbf m-R^2
```

Karena arah tidak nol, a>0 dalam aritmetika real. Diskriminan $\Delta=b^2-4ac_0$ menentukan jumlah akar real. Jika negatif, miss. Jika nol, satu akar ganda (tangent). Jika positif, dua kandidat. Akar negatif atau di luar interval ray ditolak.

Ambil sphere pusat (0,0,0), R=2, ray o=(-5,0,0), d=(2,0,0). Nilai a=4, b=-20, c0=21. Diskriminan 400-336=64. Akar (20±8)/8, jadi t=1.5 dan 3.5. Jarak fisik dari asal masing-masing 3 dan 7 satuan.

Akar standar dapat kehilangan digit signifikan ketika b dan akar diskriminan hampir sama. Pembatalan numerik tidak berarti rumus matematis salah; representasi floating-point menyusutkan presisi pada selisih dua angka besar.

Gunakan:

```math
q=-\frac12\bigl(b+\operatorname{copysign}(\sqrt{\Delta},b)\bigr)
```

```math
t_1=\frac qa,\qquad t_2=\frac{c_0}{q}
```

Akar kedua berasal dari hubungan Vieta $t_1t_2=c_0/a$. Saat q=0, gunakan akar ganda -b/(2a). Setelah itu urutkan akar.

Contoh polinom $t^2+10^8t+1=0$. Akar kecil sekitar -10^-8. Bentuk pengurangan langsung dapat kehilangan presisi; pembagian 1/q memperoleh akar kecil dari akar besar. Teknik q tidak memperbaiki overflow pada b², underflow, atau diskriminan yang sudah tidak akurat. Renderer robust seperti PBRT menggunakan interval error dan perumusan diskriminan yang berbeda; fixture kita bukan pengganti implementasi tersebut.

## GEV06.03 — Interseksi triangle dan barycentric coordinates

Barycentric berasal dari Yunani barys (berat) dan kentron (pusat). Koordinat barycentric menggambarkan kombinasi berbobot dari tiga titik triangle.

```math
\mathbf p=(1-u-v)\mathbf A+u\mathbf B+v\mathbf C
```

Untuk triangle tertutup dengan tiga titik nonkolinear, p berada di dalam jika u≥0, v≥0 dan u+v≤1.

Kita dapat mencari perpotongan dua langkah. Pertama, gunakan normal tak ternormalisasi:

```math
\mathbf n=(\mathbf B-\mathbf A)\times(\mathbf C-\mathbf A)
```

Jika n=0, triangle degenerat. Jika n·d=0, ray sejajar bidang (termasuk coplanar); model hit titik tunggal kita menolak keduanya. Apabila bukan nol:

```math
t=\frac{\mathbf n\cdot(\mathbf A-\mathbf o)}
{\mathbf n\cdot\mathbf d}
```

Kedua, untuk titik kandidat p, definisikan e=B-A, f=C-A, w=p-A. Kita mencari w=ue+vf. Ambil dot product terhadap e dan f:

```math
\begin{pmatrix}
e\cdot e&e\cdot f\\
e\cdot f&f\cdot f
\end{pmatrix}
\begin{pmatrix}u\\v\end{pmatrix}
=
\begin{pmatrix}w\cdot e\\w\cdot f\end{pmatrix}
```

Determinan Gram positif untuk triangle nondegenerat dalam aritmetika real. Selesaikan dengan Cramer; tolak koordinat di luar triangle.

Contoh A=(0,0,0), B=(4,0,0), C=(0,2,0), o=(1,0.5,3) dan d=(0,0,-1). t=3, w=(1,0.5,0), u=1/4, v=1/4. Barycentric (1/2,1/4,1/4).

Alternatif efisien menyelesaikan o+td=A+ue+vf sekaligus dengan determinan dan cross product. PBRT4 §6.5.3 memakai transformasi ray-aligned dan edge function untuk ketahanan shared edges, bukan algoritme plane-and-Gram sederhana yang kita demonstrasikan. Metode sederhana dapat salah klasifikasi titik yang sangat dekat edge bila pembulatan mengubah tanda. Uji winding, triangle tipis, dan edge bersama sebelum menyebut implementasi watertight.

## GEV06.04 — AABB dan metode slab

Axis-aligned bounding box (AABB) adalah kotak dengan sisi sejajar sumbu koordinat. Slab adalah daerah di antara sepasang bidang sejajar. AABB merupakan irisan tiga slab.

Untuk sumbu i dengan batas l_i dan h_i:

```math
l_i\leq o_i+t d_i\leq h_i
```

Jika d_i tidak nol, hitung t di kedua batas dan urutkan:

```math
a_i=\min\left(\frac{l_i-o_i}{d_i},\frac{h_i-o_i}{d_i}\right)
```

```math
b_i=\max\left(\frac{l_i-o_i}{d_i},\frac{h_i-o_i}{d_i}\right)
```

Gunakan irisan semua rentang dengan interval ray. Jika batas bawah melebihi batas atas, tidak ada hit. Kita mempertahankan interval tertutup untuk broad phase agar sentuhan tidak hilang.

Jika d_i=0, ray sejajar bidang slab. Bila o_i di luar slab, langsung miss. Bila o_i di dalam atau tepat pada batas, sumbu tersebut tidak menambah kendala t. Penanganan eksplisit ini menghindari 0/0 dan 0×infinity di bahasa host.

Contoh box [0,3]×[0,2]×[0,1]; o=(-2,1,0.5), d=(2,0,0). Slab x memberi [1,2.5], y/z paralel dan memenuhi batas. Interval total [1,2.5]. Bila asal y=3, miss.

Koreksi presisi: NaN tidak membuat semua perbandingan Boolean false; misalnya != terhadap NaN bernilai true dalam IEEE floating biasa. PBRT §6.1.2 memanfaatkan perilaku perbandingan urutan tertentu, bukan aturan semua perbandingan. Model di sini memeriksa parallel secara eksplisit.

## GEV06.05 — Closest hit, interval t dan self-intersection

Intersect bukan sekadar apakah ray menyentuh. Untuk shading, cari t terkecil pada interval yang ditentukan. Untuk shadow ray ke satu lampu, kita hanya perlu mengetahui apakah ada occluder dalam segmen sebelum lampu.

Gunakan kontrak jelas, misalnya primitive hit diterima jika $t_{\min}<t\leq t_{\max}$. Box broad phase boleh menerima interval tertutup lebih longgar sehingga tidak membuang calon hit. Jika dua primitive bertemu pada t yang sama, tie-break dengan ID stabil atau kebijakan eksplisit.

Self-intersection muncul ketika hit point yang dihitung dalam floating-point sedikit berada di bawah permukaan. Ray pantulan baru dimulai dari titik tersebut dan segera mengenai permukaan yang sama, menghasilkan acne. Menambah epsilon tetap dapat menyembunyikan masalah tetapi juga menghilangkan hit dekat, bayangan tipis atau geometri kecil.

Pendekatan robust menggunakan bound error posisi dan orientasi normal geometris untuk menggeser asal ke sisi yang tepat; langkah representable berikutnya dapat diperlukan. PBRT §6.8 mengembangkan strategi error yang konservatif. Fixture pembelajaran memakai t_min=0 dan batas finite sederhana, bukan klaim penghapusan acne.

### Praktikum CPU: hit dasar

Kode Python orisinal berikut mengimplementasikan q roots, plane-and-Gram triangle dan slab. Semua input fixture berhingga dengan skala sederhana; pemeriksaan degenerasi exact-zero tidak cukup untuk semua floating scene.

<!-- python-test: gev06-ray-shapes -->
```python
import math
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])
def point(o,d,t): return tuple(x+t*y for x,y in zip(o,d))
def roots(a,b,c):
    disc=b*b-4*a*c
    if disc<0: return ()
    q=-0.5*(b+math.copysign(math.sqrt(disc),b))
    if q==0: return (-b/(2*a),)
    return tuple(sorted((q/a,c/q)))
def sphere(o,d,center,r,lo=0,hi=math.inf):
    m=sub(o,center); a=dot(d,d)
    if a==0 or r<=0: raise ValueError("invalid ray or sphere")
    return next((t for t in roots(a,2*dot(m,d),dot(m,m)-r*r)
                 if lo<t<=hi),None)
def triangle(o,d,A,B,C,lo=0,hi=math.inf):
    e,f=sub(B,A),sub(C,A)
    n=cross(e,f); denom=dot(n,d)
    if denom==0: return None
    t=dot(n,sub(A,o))/denom
    if not lo<t<=hi: return None
    w=sub(point(o,d,t),A)
    ee,ef,ff=dot(e,e),dot(e,f),dot(f,f)
    we,wf=dot(w,e),dot(w,f)
    determinant=ee*ff-ef*ef
    if determinant<=0: return None
    u=(we*ff-wf*ef)/determinant
    v=(wf*ee-we*ef)/determinant
    if u<0 or v<0 or u+v>1: return None
    return t,(1-u-v,u,v)
def box(o,d,low,high,lo=0,hi=math.inf):
    for x,v,l,h in zip(o,d,low,high):
        if v==0:
            if not l<=x<=h: return None
            continue
        a,b=sorted(((l-x)/v,(h-x)/v))
        lo,hi=max(lo,a),min(hi,b)
        if lo>hi: return None
    return lo,hi

assert sphere((-5,0,0),(2,0,0),(0,0,0),2)==1.5
assert sphere((-5,0,0),(2,0,0),(0,0,0),2,lo=1.5)==3.5
assert sphere((0,0,0),(1,0,0),(0,0,0),2)==2
assert sphere((-4,2,0),(1,0,0),(0,0,0),2)==4
assert sphere((-4,3,0),(1,0,0),(0,0,0),2) is None
a,b=roots(1,1e8,1)
assert abs(b+1e-8)<1e-22 and abs(a*b-1)<1e-14
A,B,C=(0,0,0),(4,0,0),(0,2,0)
assert triangle((1,.5,3),(0,0,-1),A,B,C)==(3,(.5,.25,.25))
assert triangle((2,1,3),(0,0,-1),A,B,C)==(3,(0,.5,.5))
assert triangle((4,2,3),(0,0,-1),A,B,C) is None
assert triangle((1,.5,3),(0,0,-1),A,B,B) is None
assert triangle((1,.5,0),(1,0,0),A,B,C) is None
assert box((-2,1,.5),(2,0,0),(0,0,0),(3,2,1))==(1,2.5)
assert box((-2,3,.5),(2,0,0),(0,0,0),(3,2,1)) is None
assert box((0,0,0),(0,1,0),(0,0,0),(3,2,1))==(0,2)
assert box((4,1,.5),(-2,0,0),(0,0,0),(3,2,1))==(.5,2)
```

Sumber K53 Pharr, Jakob, Humphreys, *Physically Based Rendering*, edisi keempat: §3.10 Applying Transformations (points/vectors/normals/rays), §6.1 Basic Shape Interface khususnya 6.1.2, §6.2 Spheres, §6.5.3 Ray–Triangle Intersection dan §6.8 Managing Rounding Error, https://pbr-book.org/4ed/ . Semua derive/formulasi sederhana dan implementasi Python merupakan materi pengajaran orisinal.


## Latihan bertahap

**L1.** Apa formula ray?

**L2.** d=(0,0,3), t=2 berarti perpindahan berapa?

**L3.** Kapan t adalah jarak?

**L4.** Translasi diterapkan ke arah?

**L5.** Skala affine invertible mengubah t jika arah tidak dinormalisasi?

**L6.** Jika arah object bernorma 0,5 lalu dinormalisasi, t'=2 berarti t awal?

**L7.** Transformasi normal dengan linear M?

**L8.** Skala nol dapat diinvers?

**L9.** Sphere radius 3, pusat origin. (3,0,0) di mana?

**L10.** (0,0,0) ada pada permukaan sphere radius 3?

**L11.** Koefisien a dari ray sphere?

**L12.** Diskriminan negatif?

**L13.** Diskriminan nol?

**L14.** Ray dari (-5,0,0) arah (1,0,0), radius 2?

**L15.** Ray dari (-5,0,0) arah (2,0,0), radius 2?

**L16.** Ray dari pusat arah unit, R=2, hit depan?

**L17.** Tangent dari (-4,2,0), arah x+, R=2?

**L18.** Jika ray berasal (-4,3,0), arah x+, R=2?

**L19.** Apa alasan q roots?

**L20.** q roots selalu mencegah overflow?

**L21.** Syarat barycentric di triangle?

**L22.** A=(0,0,0), B=(4,0,0), C=(0,2,0), p=(2,1,0)?

**L23.** p=(1,0.5,0)?

**L24.** p=(4,2,0)?

**L25.** Normal triangle tiga titik kolinear?

**L26.** Ray coplanar pada model titik tunggal?

**L27.** Ray o=(1,0.5,3), d=(0,0,-3), bidang z=0?

**L28.** Apa alasan test edge bersama?

**L29.** AABB adalah irisan berapa slab?

**L30.** Slab x=[0,3], o_x=-2, d_x=2?

**L31.** Slab x=[0,3], o_x=4, d_x=-2?

**L32.** Slab d_i=0, o_i di luar?

**L33.** Slab d_i=0, o_i di batas?

**L34.** Jika irisan [1,2] dan [3,4]?

**L35.** Jika irisan [1,2] dan [2,3]?

**L36.** Interval primitif lo=1.5, akar 1.5 dan 3.5?

**L37.** Shadow ray membutuhkan closest hit semua?

**L38.** Apa self-intersection?

**L39.** Epsilon terlalu besar merusak apa?

**L40.** Apakah fixture watertight?

## Evaluasi mandiri

**E1.** Affine object-to-world x=4x_o+5, world ray o=1,d=2. Nyatakan ray object.

**E2.** Sphere pusat (2,0,0), radius1, ray o=(-2,0,0), d=(2,0,0). Hit?

**E3.** Jelaskan q formula dari Vieta dan boundary q=0.

**E4.** Ray sphere dari dalam pusat R=2, d=(0,0,3), lo>0?

**E5.** p=(1,1,0) dalam triangle A0 B=(3,0,0) C=(0,3,0)?

**E6.** Apa yang salah jika determinant Gram nol tetapi tetap membagi?

**E7.** Box [0,2]^3, o=(-1,1,3), d=(1,0,-1). Interval?

**E8.** Box [0,2]^3, o=(-1,1,3), d=(1,0,0). Hit?

**E9.** Ray dengan hit t=2,3,7 dan interval (2,5]. Mana closest?

**E10.** Mengapa normal offset yang memperhitungkan error lebih berguna dari epsilon universal?

## Solusi latihan

**L1.** o+t d.

**L2.** 6 satuan pada z.

**L3.** Saat norma d=1 dan t nonnegatif.

**L4.** Tidak.

**L5.** Tidak.

**L6.** 4.

**L7.** M inverse transpose lalu normalisasi jika perlu.

**L8.** Tidak.

**L9.** Pada permukaan.

**L10.** Tidak, di interior.

**L11.** d dot d.

**L12.** Tidak ada akar real.

**L13.** Satu akar ganda.

**L14.** t=3,7.

**L15.** t=1,5 dan 3,5.

**L16.** t=2.

**L17.** t=4.

**L18.** Miss.

**L19.** Mengurangi pembatalan numerik.

**L20.** Tidak.

**L21.** u,v nonnegatif dan u+v≤1.

**L22.** (0,1/2,1/2), tepat edge BC.

**L23.** (1/2,1/4,1/4).

**L24.** u=v=1, di luar.

**L25.** Nol.

**L26.** Ditolak.

**L27.** t=1.

**L28.** Roundoff dapat menyebabkan miss di kedua triangle.

**L29.** Tiga.

**L30.** t∈[1,2.5].

**L31.** t∈[0.5,2].

**L32.** Miss.

**L33.** Tidak mempersempit interval.

**L34.** Kosong.

**L35.** [2,2], sentuhan diterima broad phase.

**L36.** 3.5; lower eksklusif.

**L37.** Tidak, occluder mana pun sebelum lampu cukup.

**L38.** Ray baru salah mengenai permukaan tempat asalnya akibat presisi/hit origin.

**L39.** Hit dekat atau geometri tipis.

**L40.** Tidak; model edukatif skala sederhana.

## Solusi evaluasi

**E1.** o_obj=(1-5)/4=-1, d_obj=2/4=0.5; r_obj=-1+0.5t.

**E2.** m=(-4,0,0), a=4,b=-16,c=15, akar (16±4)/8=1.5,2.5.

**E3.** Hitung akar besar tanpa pengurangan dekat, akar kedua c/q dari produknya; jika q=0 gunakan akar ganda.

**E4.** Akar ±2/3; hit depan 2/3.

**E5.** u=v=1/3, barycentric (1/3,1/3,1/3).

**E6.** Triangle degenerat; koordinat tidak unik dan pembagian nol invalid.

**E7.** x [1,3], z [1,3], y bebas; [1,3].

**E8.** Miss karena z paralel dan asal 3 di luar [0,2].

**E9.** 3.

**E10.** Kesalahan bergantung skala dan operasi, dan offset tetap dapat terlalu kecil/besar; bound konservatif menargetkan ketidakpastian posisi.

