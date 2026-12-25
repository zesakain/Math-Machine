# Bab 2.1 A — Transformasi, kamera dan ruang clip Vulkan

Kamera virtual mengubah posisi dunia menjadi lokasi gambar. Untuk belajar prosesnya, kita harus memisahkan geometri dari konvensi API. Matriks yang benar secara aljabar dapat memberi gambar terbalik apabila kita menggunakan konvensi sumbu yang berbeda.

Bab ini memilih vektor kolom, matriks mengalikan dari kiri, dunia dan kamera tangan kanan, kamera melihat ke arah −z, x kamera ke kanan, y kamera ke atas. Vulkan tidak memaksa world space memiliki handedness tertentu. Kita gunakan clip volume Vulkan default (depth 0 sampai w, depth clipping aktif), tanpa extension pengubah clip volume.

## GEV02.01 — Koordinat homogen

Homogen berasal dari Yunani homos (sama) dan genos (jenis). Koordinat homogen memakai satu komponen tambahan untuk menyatukan berbagai transformasi sebagai perkalian matriks.

Titik ruang p=(x,y,z) direpresentasikan dengan (x,y,z,1). Vektor arah v direpresentasikan (v_x,v_y,v_z,0). Untuk titik dengan bobot w bukan nol:

```math
(x_h,y_h,z_h,w)\sim
\left(\frac{x_h}{w},\frac{y_h}{w},\frac{z_h}{w},1\right).
```

Sebagai contoh (4,6,8,2) menunjukkan titik (2,3,4). Translasi menambah vektor ke titik, tidak mengubah vektor arah. Perbedaan ini penting bagi vertex position, tangent dan ray direction.

Koordinat w=0 tidak boleh dibagi menjadi titik Euclidean hingga. Dalam transformasi affine, representasi vektor arah mempunyai w=0. Transformasi projective umum dapat mengubah w. Clip coordinate mempunyai aturan lain yang tidak invariant terhadap perkalian faktor negatif: walau titik projective dapat ekuivalen secara matematika, pipeline clip memakai half-space berorientasi.

## GEV02.02 — Matriks affine dan komposisi

Affine berasal dari affinis, berkaitan. Transformasi affine mempunyai bentuk linear ditambah translasi:

```math
p'=Ap+t,\qquad
M=\begin{pmatrix}A&t\\0&1\end{pmatrix}.
```

A adalah matriks 3×3, t kolom 3×1 dan baris bawah tiga nol diikuti 1. Untuk vektor arah, hasil Av; t dikalikan bobot nol.

Translasi T(t) dengan t=(3,0,0) dan skala S=diag(2,2,2,1) tidak komutatif. Untuk p=(1,0,0), TSp memberi (5,0,0). STp memberi (8,0,0). Matriks paling kanan bekerja dahulu pada vektor kolom.

Jika A invertible, inverse affine didapat dari p=A^{-1}(p'−t):

```math
M^{-1}=\begin{pmatrix}A^{-1}&-A^{-1}t\\0&1\end{pmatrix}.
```

Komposisi model, view lalu proyeksi adalah PVMp. Konvensi vektor baris akan mengubah urutan penulisan. Row-major/column-major penyimpanan array berbeda dari keputusan matematika vektor baris/kolom. Tuliskan indeks yang dipakai saat mengirim uniform buffer atau mengisi layout shader; jangan membalik matriks hanya karena nama array.

Transformasi aktif memindahkan objek dalam frame yang sama. Perubahan koordinat pasif menyatakan objek sama dalam basis lain. Matriks basis kamera-ke-dunia, misalnya, tidak otomatis menjadi view; kita perlu inversenya.

## GEV02.03 — Basis kamera dan view

View berasal dari pandangan. Kita menentukan posisi mata e, sasaran q, dan vektor up perkiraan a, dengan q≠e dan a tidak sejajar arah pandang. Definisikan:

```math
f=\frac{q-e}{\|q-e\|},\qquad
r=\frac{f\times a}{\|f\times a\|},\qquad
u=r\times f.
```

Vektor f adalah arah maju dunia, r kanan kamera, u atas kamera. Kamera melihat sepanjang −z kamera, jadi basis kamera-ke-dunia adalah r,u,−f. r×u=−f sehingga basis tangan kanan.

Untuk mengubah titik dunia p menjadi kamera, kurangi e, lalu ambil dot product:
```math
p_v=(r\cdot(p-e),\,u\cdot(p-e),\,-f\cdot(p-e)).
```

Matriks view:
```math
V=\begin{pmatrix}
r_x&r_y&r_z&-r\cdot e\\
u_x&u_y&u_z&-u\cdot e\\
-f_x&-f_y&-f_z&f\cdot e\\
0&0&0&1
\end{pmatrix}.
```

Bukti: koordinat dalam basis ortonormal adalah proyeksi dot product. Inverse view adalah kamera-ke-dunia, dengan rotasi transpose dan translasi e.

Contoh e=(0,0,5), q=(0,0,0), up=(0,1,0). f=(0,0,−1), r=(1,0,0), u=(0,1,0). Titik dunia origin menjadi (0,0,−5), depan kamera.

Jika arah hampir sejajar up, cross product mendekati nol dan normalisasi tidak stabil. Tolak input degenerat atau pilih sumbu up alternatif yang paling tidak sejajar. Jangan memakai epsilon sembarang sebagai bukti semua kasus aman; tetapkan batas berdasarkan skala dan presisi.

## GEV02.04 — Derivasi proyeksi perspektif

Perspektif berasal dari perspicere, melihat menembus. Geometri pinhole menyatakan objek lebih jauh tampak lebih kecil. Dari segitiga sebangun, jika jarak depan kamera d=−z_v positif dan setengah tinggi bidang near h, proyeksi vertikal NDC adalah ny/(hd). Untuk vertical field of view θ, h=n tan(θ/2). Definisikan s=cot(θ/2), aspek a=width/height.

```math
x_d=\frac{s x_v}{a d},\qquad y_d=\frac{s y_v}{d}.
```

Untuk menghasilkan pembagian oleh d melalui clip w, pilih w_c=−z_v=d. Near n positif dan far F>n. Vulkan default ingin z_d=0 pada d=n dan z_d=1 pada d=F. Bentuk z_c=A d+B memberikan z_d=A+B/d. Selesaikan dua persamaan:

```math
A+\frac{B}{n}=0,\qquad A+\frac{B}{F}=1,
```

sehingga A=F/(F−n) dan B=−Fn/(F−n). Matriks proyeksi yang sesuai:

```math
P=\begin{pmatrix}
s/a&0&0&0\\
0&s&0&0\\
0&0&-\frac{F}{F-n}&-\frac{Fn}{F-n}\\
0&0&-1&0
\end{pmatrix}.
```

Uji near (0,0,−n) menghasilkan z_c=0, w=n; far menghasilkan z_c=w=F. Titik (h a,h,−n) di sudut atas-kanan menghasilkan x_d=y_d=1. Bila n=1, F=9, θ=90°, aspek 1, titik (2,0,−4) menjadi x_d=1/2, z_d=27/32.

Depth tidak linear terhadap jarak, karena A+B/d. Turunannya Fn/((F−n)d²) positif namun mengecil dengan jarak. Dekat kamera mendapat perubahan depth lebih besar per meter pada proyeksi biasa; presisi akhirnya bergantung pada format depth. Reverse-Z dijelaskan bersama depth test; ia memerlukan pasangan matriks, clear value, compare op dan depth-range yang konsisten.

Syarat: θ di antara 0 dan π, aspek positif, far lebih besar dari near positif. Viewport Y convention dibahas nanti. Dalam Vulkan tidak ada matriks kamera otomatis; shader atau aplikasi menyediakan Position yang sesuai.

## GEV02.05 — Proyeksi ortografis

Ortho berarti lurus atau tegak; graph berarti menggambar. Proyeksi ortografis memakai sinar paralel, sehingga ukuran proyeksi tidak berubah dengan d jika lebar/tinggi objek tetap.

Ambil l lebih kecil dari r, b lebih kecil dari t, far lebih besar dari near positif, x_v dalam [l,r], y_v dalam [b,t], z_v=−d. Skala dan translasi yang memetakan interval ke NDC:

```math
x_d=\frac{2x_v-r-l}{r-l},\qquad
y_d=\frac{2y_v-t-b}{t-b},\qquad
z_d=\frac{-z_v-n}{F-n}.
```

Matriks (w_c=1):

```math
O=\begin{pmatrix}
2/(r-l)&0&0&-(r+l)/(r-l)\\
0&2/(t-b)&0&-(t+b)/(t-b)\\
0&0&-1/(F-n)&-n/(F-n)\\
0&0&0&1
\end{pmatrix}.
```

Contoh l=−2,r=2,b=−1,t=1,n=1,F=5. Titik (1,1,−3) dipetakan (1/2,1,1/2). Pada z_v=−4, x,y tetap sama dan depth berubah menjadi 3/4.

Ortografis berguna untuk editor, UI, map atau proyeksi directional light, tetapi tidak meniru efek perspective foreshortening. Near/far tetap diperlukan untuk clip depth default.

## GEV02.06 — Clip space Vulkan

Clip berarti memotong bagian di luar batas. Setelah stage shader vertex processing terakhir menghasilkan Position, Vulkan default menentukan view volume melalui:

```math
-w_c\leq x_c\leq w_c,\quad
-w_c\leq y_c\leq w_c,\quad
0\leq z_c\leq w_c.
```

Ini adalah enam half-space linear dalam empat koordinat. Perhatikan depth Vulkan default dari nol sampai w, bukan −w sampai w seperti desain clip convention yang lain. Ekstensi depth-clip-control dapat mengubah batas bawah depth menjadi −w jika diaktifkan sesuai fitur. Depth clipping dapat pula dinonaktifkan melalui state/feature yang relevan; bab ini tidak melakukannya.

Contoh (0,0,−1/2,1) berada di luar bidang near Vulkan default. (2,0,1,2) berada tepat di bidang kanan dan far? Tidak: x=w, tetapi z=1 lebih kecil dari w sehingga hanya berada di bidang kanan. (0,0,0,−1) tidak memenuhi pasangan batas x/y. w=0 dalam clip volume memaksa x=y=z=0; vektor nol bukan titik proyektif sah. Fixture hanya membagi w positif.

Membuang seluruh triangle hanya karena salah satu vertex di luar merupakan kesalahan: sisi dapat memotong volume dan sebagian geometri tetap terlihat. Clipping pemotongan berbeda dari face culling berdasarkan winding.

## GEV02.07 — Homogeneous clipping

Homogeneous clipping dilakukan sebelum perspective division agar koordinat tetap linear pada sisi. Untuk satu plane definisikan fungsi H(v) bernilai nonnegatif di dalam. Plane kiri x+w, kanan w−x, bawah y+w, atas w−y, near z, far w−z.

Untuk sisi A ke B:
```math
Q(t)=(1-t)A+tB,\qquad H(Q(t))=(1-t)H(A)+tH(B).
```
Jika tanda H(A),H(B) berlawanan, intersection tercapai saat:
```math
t=\frac{H(A)}{H(A)-H(B)}.
```

Contoh edge A=(0,0,−1,2), B=(0,0,1,3). Near H=z, t=1/2, Q=(0,0,0,5/2). Membagi dulu pada kedua ujung memberi bentuk berbeda untuk interpolasi atribut.

Algoritma Sutherland–Hodgman untuk polygon convex: kunjungi edge secara siklik, pertahankan B bila inside, masukkan intersection bila pindah side; inside→inside keluarkan B, inside→outside intersection saja, outside→inside intersection lalu B, outside→outside tidak keluaran. Ulangi enam plane. Polygon hasil dapat mempunyai lebih dari tiga vertex; triangulasi fan setelah membuang degenerasi selama polygon cembung.

Atribut smooth di vertex hasil clipping mengikuti interpolasi yang sesuai pada posisi baru. Untuk sisi dalam original clip homogeneous parameter t, smooth value pada endpoint baru diperoleh dengan linear interpolation pada t sebelum perspective-correct interpolation saat rasterisasi. Flat tetap mengikuti provoking vertex semantics, bukan interpolasi smooth. Noperspective membutuhkan penanganan berbeda; oracle bab ini hanya posisi dan satu smooth atribut.

Hasil di plane termasuk inside. Batas hampir nol untuk floating point membutuhkan kebijakan stabil; fixture memakai Fraction agar perpotongan matematis tepat, bukan mengklaim presisi hardware.

## GEV02.08 — NDC dan viewport

NDC adalah normalized device coordinates. Normalized di sini berarti rentang koordinat dibuat seragam untuk pemetaan berikutnya. Dalam default Vulkan sesudah pembagian w positif:
```math
(x_d,y_d,z_d)=(x_c/w_c,y_c/w_c,z_c/w_c).
```
x,y berada −1 sampai 1, depth 0 sampai 1.

Untuk viewport origin (X,Y), width W positif, height H bertanda, minDepth m dan maxDepth M:
```math
x_f=X+\frac{W}{2}(x_d+1),\quad
y_f=Y+\frac{H}{2}(y_d+1),\quad
z_f=m+(M-m)z_d.
```

Default framebuffer x kanan, y turun. Jika H positif, y_d=−1 dipetakan ke Y dan y_d=1 ke Y+H. Karena kamera kita y naik, tampilan dapat terbalik. Supaya y_d=+1 tampil di atas, kita dapat memakai Y=height, H=−height (dukungan core Vulkan 1.1 dan kondisi valid usage). Alternatif: flip y pada matriks proyeksi dengan viewport positif. Jangan melakukan keduanya tanpa maksud.

Contoh viewport X=0,Y=600,W=800,H=−600. NDC (0,0,1/2) menjadi (400,300,1/2). NDC (−1,+1,0) menjadi (0,0,0). NDC (+1,−1,1) menjadi (800,600,1), batas kontinu, bukan indeks pixel terakhir.

Viewport menentukan transformasi, sedangkan scissor membatasi sampel di framebuffer. Nilai m,M umumnya di [0,1] (ekstensi dapat mengubah batas); m≤M tidak wajib. Mengubah viewport height bertanda membalik signed area framebuffer, sehingga pengaturan frontFace harus konsisten.

## GEV02.09 — Transformasi normal dan handedness

Normal berasal dari norma, alat siku atau aturan. Secara geometri normal bidang tegak lurus tangent. Bila p'=Ap+t, tangent berubah menjadi Av. Agar n' tetap tegak lurus semua tangent yang berubah, ambil:

```math
n'=A^{-T}n,\qquad
(n')^T(Av)=n^TA^{-1}Av=n^Tv=0.
```

Syarat A invertible. Normal biasanya dinormalisasi ulang untuk shader lighting. Translasi tidak mempengaruhi normal. Untuk rotasi ortonormal, A^{-T}=A; untuk skala nonuniform, menggunakan A langsung sering keliru.

Contoh tangent v=(1,1,0), normal n=(1,−1,0). A=diag(2,1,1). Av=(2,1,0); An=(2,−1,0) menghasilkan dot 3 (tidak ortogonal), A^{-T}n=(1/2,−1,0) menghasilkan dot 0.

Handedness adalah orientasi basis. Transformasi affine dengan det A negatif menukar orientasi. Identitas cross product:
```math
(Au)\times(Av)=\det(A)\,A^{-T}(u\times v).
```
Bukti: ambil dot dengan Aw; kedua sisi memberi det(A) kali triple product awal untuk semua w. Karena A invertible, Aw merentang ruang. Tanda det menentukan apakah normal yang dihitung dari winding searah inverse-transpose normal. Refleksi dapat membuat winding terbalik; jangan sekadar menukar normal tanpa memperhatikan pengaturan culling dan definisi sisi luar.

Jika A singular (misal skala satu sumbu nol), inverse normal matrix tidak ada. Pilih kebijakan: tolak transformasi untuk mesh yang memerlukan normal; atau bangun ulang normal geometri pada permukaan nondegenerate yang masih tersisa. Tidak ada inverse ajaib.

### Fixture CPU exact arithmetic

Python Fraction dipakai untuk near/far dan clipping, float untuk basis orthonormal umum dengan tolerance. Fixture menguji matriks yang dipilih, bukan Vulkan device maupun shader execution.

<!-- python-test: gev-camera-clip-oracle -->
```python
from fractions import Fraction as Q
from math import sqrt, isclose

def dot(a, b):
    return sum(x*y for x, y in zip(a,b))

def mm(a, b):
    return tuple(tuple(dot(row, col) for col in zip(*b)) for row in a)

def mv(a, v):
    return tuple(dot(row,v) for row in a)

def cross(a,b):
    x,y,z=a; u,v,w=b
    return (y*w-z*v,z*u-x*w,x*v-y*u)

def unit(v):
    n=sqrt(dot(v,v))
    if n == 0:
        raise ValueError("zero direction")
    return tuple(x/n for x in v)

def look_at(eye,target,up):
    f=unit(tuple(t-e for e,t in zip(eye,target)))
    r=unit(cross(f,up))
    u=cross(r,f)
    back=tuple(-x for x in f)
    return tuple(tuple(row)+(-dot(row,eye),) for row in (r,u,back))+((0,0,0,1),)

def perspective(s, aspect, n, far):
    s,aspect,n,far=map(Q,(s,aspect,n,far))
    assert s>0 and aspect>0 and far>n>0
    return ((s/aspect,0,0,0),(0,s,0,0),
            (0,0,-far/(far-n),-far*n/(far-n)),(0,0,-1,0))

def ortho(l,r,b,t,n,far):
    l,r,b,t,n,far=map(Q,(l,r,b,t,n,far))
    return ((2/(r-l),0,0,-(r+l)/(r-l)),
            (0,2/(t-b),0,-(t+b)/(t-b)),
            (0,0,-1/(far-n),-n/(far-n)),(0,0,0,1))

def ndc(v):
    assert v[3]>0
    return tuple(Q(x)/Q(v[3]) for x in v[:3])

planes=(lambda v:v[3]+v[0],lambda v:v[3]-v[0],
        lambda v:v[3]+v[1],lambda v:v[3]-v[1],
        lambda v:v[2],lambda v:v[3]-v[2])

def lerp(a,b,t):
    return tuple((1-t)*x+t*y for x,y in zip(a,b))

def clip(poly):
    # Vertices may be (xc,yc,zc,wc,smooth_attribute).
    poly=[tuple(map(Q,p)) for p in poly]
    for H in planes:
        if not poly:
            break
        out=[]
        a=poly[-1]
        for b in poly:
            ha,hb=H(a),H(b)
            if (ha>=0)!=(hb>=0):
                p=lerp(a,b,ha/(ha-hb))
                if not out or p!=out[-1]:
                    out.append(p)
            if hb>=0 and (not out or b!=out[-1]):
                out.append(b)
            a=b
        if len(out)>1 and out[0]==out[-1]:
            out.pop()
        poly=out
    return poly

def viewport(p,X,Y,W,H,m=0,M=1):
    x,y,z=p
    return (Q(X)+Q(W)*(x+1)/2,Q(Y)+Q(H)*(y+1)/2,m+(M-m)*z)

T=((1,0,0,3),(0,1,0,0),(0,0,1,0),(0,0,0,1))
S=((2,0,0,0),(0,2,0,0),(0,0,2,0),(0,0,0,1))
assert mv(mm(T,S),(1,0,0,1))==(5,0,0,1)
assert mv(mm(S,T),(1,0,0,1))==(8,0,0,1)
assert mv(T,(1,0,0,0))==(1,0,0,0)
V=look_at((0,0,5),(0,0,0),(0,1,0))
assert mv(V,(0,0,0,1))==(0,0,-5,1)
assert mv(V,(0,0,5,1))==(0,0,0,1)
V2=look_at((3,4,2),(1,1,-2),(0,1,0))
assert all(isclose(x,0,abs_tol=1e-12) for x in mv(V2,(3,4,2,1))[:3])
assert isclose(dot(V2[0][:3],V2[1][:3]),0,abs_tol=1e-12)
P=perspective(1,1,1,9)
assert ndc(mv(P,(0,0,-1,1)))==(0,0,0)
assert ndc(mv(P,(0,0,-9,1)))==(0,0,1)
assert ndc(mv(P,(2,0,-4,1)))==(Q(1,2),0,Q(27,32))
assert ndc(mv(P,(1,1,-1,1)))==(1,1,0)
O=ortho(-2,2,-1,1,1,5)
assert ndc(mv(O,(1,1,-3,1)))==(Q(1,2),1,Q(1,2))
tri=[(0,0,-1,2,0),(1,0,1,3,10),(0,1,1,3,20)]
clipped=clip(tri)
assert len(clipped)==4
assert all(H(v)>=0 for H in planes for v in clipped)
assert {(v[0],v[1],v[2],v[3],v[4]) for v in clipped if v[2]==0}=={
    (Q(1,2),0,0,Q(5,2),5),(0,Q(1,2),0,Q(5,2),10)}
assert clip([(4,0,1,2),(5,1,1,2),(5,-1,1,2)])==[]
assert viewport((Q(0),Q(0),Q(1,2)),0,600,800,-600)==(400,300,Q(1,2))
assert viewport((Q(-1),Q(1),Q(0)),0,600,800,-600)==(0,0,0)
assert dot((2,1,0),(2,-1,0))==3
assert dot((2,1,0),(Q(1,2),-1,0))==0
```

Fixture menyederhanakan projection cotangent sebagai parameter s yang diberikan. Near/far, corner dan clipping menggunakan expected value terpisah yang diturunkan dari geometri. Ia tidak mengukur perilaku GPU, subpixel rounding atau valid usage API.

### Sumber aktual

K53 — Pharr, Jakob, Humphreys, Physically Based Rendering, 4e: [§3.1 Coordinate Systems](https://pbr-book.org/4ed/Geometry_and_Transformations/Coordinate_Systems), [§3.9 Transformations](https://pbr-book.org/4ed/Geometry_and_Transformations/Transformations), [§3.10 Applying Transformations](https://pbr-book.org/4ed/Geometry_and_Transformations/Applying_Transformations), [§5.2 Projective Camera Models](https://pbr-book.org/4ed/Cameras_and_Film/Projective_Camera_Models). PBRT menggunakan camera convention sendiri dan NDC raster x/y 0..1; tidak disalin sebagai Vulkan clip matrix. Derivasi bab ini memakai tangan kanan dan Vulkan default.

K54 — Khronos Vulkan-Docs v1.4.372, exact commit 52a587d618bb7be59f3ed023843ac813c65c2247, [chapters/vertexpostproc.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/v1.4.372/chapters/vertexpostproc.adoc), Primitive Clipping, Clipping Shader Outputs, Coordinate Transformations, Controlling the Viewport, blob 015cd70237ed0b1b1e0b0ac9e6a78b227fd415bc. Bagian extension dipisahkan dari default; contoh dan fixture asli.

## Latihan bertahap

1. Konversi (8,2,−4,2) ke titik 3D.
2. Representasi homogen arah (3,2,1)?
3. Apakah w=0 dapat dipakai pembagian perspective?
4. Translasi t=(4,0,0) terhadap arah (1,0,0)?
5. Translasi sama terhadap titik (1,0,0)?
6. Untuk S skala 3 dan T translasi x=2, TSp untuk p=(1,0,0)?
7. STp untuk p yang sama?
8. Beda world-to-view dan camera-to-world.
9. Apakah row-major menentukan urutan aljabar otomatis?
10. Inverse translasi (3,−4,2)?
11. f untuk eye (0,0,4), target origin?
12. r untuk soal 11, up=(0,1,0)?
13. u?
14. Origin dalam view?
15. Eye dalam view?
16. Apa masalah up sejajar f?
17. Jika θ=90°, berapa s?
18. Untuk aspek 2, s=1, titik x=2,d=4, x_d?
19. Near n=1,F=9; z_d pada d=1?
20. Depth pada d=9?
21. Depth pada d=3?
22. Jika n=2,F=10, w_c pada z=−5?
23. FOV terlalu mendekati π, apa risiko?
24. Mengapa finite far harus lebih besar dari near?
25. Ortho l=−4,r=4, x=2, x_d?
26. Ortho n=2,F=6,d=4, z_d?
27. Apakah ukuran ortho berubah karena d?
28. Apakah posisi (0,0,−1,2) inside default Vulkan?
29. (2,0,1,2) inside?
30. (0,3,1,2) inside?
31. (0,0,3,2) inside?
32. Apakah satu vertex outside cukup membuang triangle?
33. Near plane function H?
34. Jika H(A)=−2,H(B)=6, t intersection?
35. Inside→outside keluarkan vertex apa?
36. Outside→inside keluarkan vertex apa?
37. Apakah smooth dan flat diperlakukan sama?
38. NDC (0,0,0) pada viewport 800×600 positif?
39. NDC (−1,+1,0) pada viewport Y=600,H=−600?
40. Apakah viewport sama dengan scissor?
41. Depth range min=0.2,max=0.8,z_d=1/2, z_f?
42. Apa efek viewport H negatif pada signed area?
43. A=diag(3,1,1), v=(1,1,0), n=(1,−1,0); Av?
44. A^{-T}n?
45. Dot hasil soal 43–44?
46. Mengapa An tidak tepat?
47. Matriks rotasi ortonormal: A^{-T} sama dengan apa?
48. A=diag(−1,1,1); determinant?
49. Apakah normal inverse-transpose ada untuk A=diag(1,0,1)?
50. Mengapa fixture CPU bukan bukti GPU?

## Evaluasi mandiri

1. Turunkan inverse affine untuk p'=Ap+t, sebutkan syarat.
2. Hitung view untuk eye (1,2,5), target (1,2,0), up (0,1,0), lalu titik dunia (3,6,1).
3. Turunkan A,B dalam z_d=A+B/d untuk n=2,F=8.
4. Dengan kriteria soal 3, d=4, s=1, aspek 2, titik x=2,y=1. Hitung NDC.
5. Ortho l=−2,r=6,b=−1,t=3,n=1,F=9 pada titik (2,1,−5).
6. Hitung intersection near A=(−1,0,−2,2), B=(1,0,2,4), smooth a_A=2,a_B=8.
7. Jelaskan mengapa perspektif division sebelum clipping bisa menghasilkan hasil palsu.
8. NDC (1/2,−1/2,3/4), viewport X=10,Y=210,W=400,H=−200,min=0,max=1.
9. Buktikan inverse-transpose menjaga dot product n·v.
10. Untuk refleksi x, jelaskan hubungan normal geometris cross product, inverse-transpose dan winding.

## Pembahasan latihan

1. (4,1,−2).
2. (3,2,1,0).
3. Tidak, pembagian tidak terdefinisi.
4. (1,0,0), translasi dikalikan w=0.
5. (5,0,0).
6. (5,0,0).
7. (9,0,0).
8. Inverse satu sama lain, view mengubah basis dunia ke kamera.
9. Tidak; layout memori bukan konvensi aljabar.
10. (−3,4,−2).
11. (0,0,−1).
12. (1,0,0).
13. (0,1,0).
14. (0,0,−4).
15. (0,0,0).
16. Cross product nol, basis tidak bisa dinormalisasi.
17. 1.
18. 1/4.
19. 0.
20. 1.
21. 9/8−9/24=3/4.
22. 5.
23. s mendekati 0; perspektif degenerate pada θ=π dan konfigurasi ekstrem tidak stabil.
24. Agar interval depth tak kosong dan denominator bukan nol.
25. 1/2.
26. 1/2.
27. Tidak untuk skala kamera sama.
28. Tidak, z negatif.
29. Ya, tepat bidang kanan.
30. Tidak karena y>w.
31. Tidak karena z>w.
32. Tidak, triangle dapat berpotongan view volume.
33. H=z_c.
34. (−2)/(−8)=1/4.
35. Intersection saja.
36. Intersection lalu vertex tujuan.
37. Tidak; flat mengikuti provoking vertex.
38. (400,300,0).
39. (0,0,0).
40. Tidak; viewport memetakan, scissor membatasi.
41. 0.5.
42. Membalik signed area untuk lebar positif tetap.
43. (3,1,0).
44. (1/3,−1,0).
45. 0.
46. An=(3,−1,0), dot=8.
47. A.
48. −1, orientasi berbalik.
49. Tidak, A singular.
50. Fixture menguji aritmetika model, bukan shader/driver/device atau precision rules.

## Pembahasan evaluasi

1. A invertible; inverse p=A^{-1}p'−A^{-1}t. Matriks blok bawah tetap (0,1).
2. Basis r=(1,0,0), u=(0,1,0), back=(0,0,1), translasi view −eye. Hasil (2,4,−4).
3. A+B/2=0, A+B/8=1. Kurangi, B(1/8−1/2)=1, B=−8/3; A=4/3.
4. x_d=2/(2*4)=1/4, y_d=1/4, z_d=4/3−8/12=2/3.
5. x_d=(4−6+2)/8=0, y_d=(2−3+1)/4=0, z_d=(5−1)/(9−1)=1/2.
6. H(A)=−2,H(B)=2, t=1/2. Q=(0,0,0,3), atribut 5.
7. w dapat berubah di sepanjang sisi atau nol/negatif, sehingga projective division sebelum clip kehilangan half-space linear dan bisa memunculkan titik di belakang kamera seolah depan. Interpolasi t juga berubah.
8. x=10+200*1.5=310, y=210−100*0.5=160, depth=3/4.
9. (A^{-T}n)^T Av=n^TA^{-1}Av=n^Tv. Untuk tangent awal dot nol, hasil tetap nol.
10. det A negatif. Cross product dua tangent berubah menjadi det(A)A^{-T} normal lama, berlawanan tanda dengan inverse-transpose normal yang mempertahankan sisi geometris sesuai definisi. Culling/front face dan pilihan orientation perlu disesuaikan.
