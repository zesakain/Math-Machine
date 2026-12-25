# Bab 3.1 A — Rasterisasi triangle, coverage dan depth

Rasterisasi mengubah primitive geometris menjadi sampel yang dapat diproses fragment shader. Kita melanjutkan konvensi bab kamera: koordinat framebuffer x bertambah ke kanan, y bertambah ke bawah. Dalam bab ini model CPU mengerjakan triangle biasa yang sudah di-clip, viewport dan depth default, tanpa conservative rasterization, fragment shading rate khusus atau extension lain. Ini bukan implementasi semua aturan Vulkan.

## GEV03.01 — Edge function triangle

Raster berasal dari gagasan kisi garis pemindaian. Pixel mewakili unit grid gambar; sample adalah lokasi tertentu di dalam atau pada batas unit pixel. Triangle di framebuffer adalah daerah kontinu; rasterizer memutuskan sample mana yang berada di dalamnya.

Untuk edge dari A=(a_x,a_y) ke B=(b_x,b_y), gunakan determinant:

```math
E(A,B,P)=(b_x-a_x)(p_y-a_y)-(b_y-a_y)(p_x-a_x).
```

Nilai nol berarti P berada pada garis tak berhingga yang memuat AB. Tanda E memberi sisi garis. Karena y framebuffer bertambah ke bawah, interpretasi visual tanda terbalik dibandingkan diagram sumbu y ke atas.

Contoh A=(0,0), B=(4,0). Untuk P=(1,1), E=4 positif. Untuk P=(1,−1), E=−4. P=(5,0) memberi 0, tetapi berada di luar ruas AB; sebab edge function menguji half-plane, bukan jarak pada ruas.

Untuk triangle A,B,C dengan E(A,B,C) positif, interior memenuhi E(A,B,P), E(B,C,P), E(C,A,P) semuanya positif. Jika orientasi negatif, balik urutan dua vertex atau gunakan tanda yang konsisten. Equality di edge memerlukan kebijakan tie-break bab berikutnya.

Karena E affine-linear terhadap P, kita dapat memperbarui nilai pada sample berikutnya:
```math
E(x+1,y)=E(x,y)-(b_y-a_y),\qquad
E(x,y+1)=E(x,y)+(b_x-a_x).
```
Ini membantu implementasi incremental. CPU oracle kita sengaja menghitung ulang agar lebih mudah diverifikasi; optimasi bukan tujuan pertama.

## GEV03.02 — Winding dan face culling

Winding adalah urutan melingkar vertex. Pada model kita, determinant E(A,B,C) positif berarti visual clockwise (y ke bawah), bukan counter-clockwise.

Spesifikasi Vulkan memakai area a bertanda dengan minus pada shoelace framebuffer:
```math
a=-\frac12\sum_{i=0}^{n-1}
(x_i y_{i+1}-x_{i+1}y_i),\qquad (i+1)\bmod n.
```
Untuk triangle, a=−E(A,B,C)/2. Vulkan frontFace COUNTER_CLOCKWISE memilih a positif; CLOCKWISE memilih a negatif. Zero-area triangle bukan front-facing.

Contoh A=(0,0), B=(4,0), C=(0,4) mempunyai E=16, area Vulkan a=−8. Visual clockwise, front-facing jika CLOCKWISE. Dengan cullMode BACK dan frontFace COUNTER_CLOCKWISE, triangle dibuang. Jika winding dibalik, tanda berubah.

Clip dapat menghasilkan polygon lebih dari tiga vertex; Vulkan mengizinkan area determination berdasarkan polygon clipped atau unclipped sebagaimana aturan rasterization. Oracle ini hanya menerima triangle yang sudah siap dalam framebuffer, lalu menghitung tanda dari tiga vertex.

Cull mode memilih NONE, FRONT, BACK atau FRONT_AND_BACK. Culling tidak sama dengan clipping dan tidak selalu menentukan occlusion (tertutup oleh objek lain). Double-sided material dapat memilih tidak mencull. Skala negatif object dan flip viewport y dapat mengubah winding; tentukan frontFace dari convention yang benar-benar dipakai.

## GEV03.03 — Signed area dan barycentric coordinates

Barycentric berasal dari barys (berat) dan center. Koordinat barycentric menggambarkan titik sebagai bobot tiga vertex. Untuk triangle nondegenerate dengan D=E(A,B,C), definisikan:

```math
\lambda_A=\frac{E(B,C,P)}D,\quad
\lambda_B=\frac{E(C,A,P)}D,\quad
\lambda_C=\frac{E(A,B,P)}D.
```

Karena edge function menurunkan signed subarea, ketiga bobot berjumlah satu. Bukti: ekspansi determinant menunjukkan E(B,C,P)+E(C,A,P)+E(A,B,P)=D; koefisien x dan y dari P saling menghapus. Dengan mengganti P=A,B,C, kita memperoleh (1,0,0), (0,1,0), (0,0,1). Karena pemetaan affine, hasil rekontruksi P=λ_A A+λ_B B+λ_C C benar untuk seluruh plane.

Contoh A=(0,0), B=(4,0), C=(0,4), P=(1,2):
```math
\lambda_A=\frac14,\quad\lambda_B=\frac14,\quad\lambda_C=\frac12.
```
Rekonstruksi (1,2) dan jumlah satu. Ketiga bobot nonnegatif iff titik di dalam atau pada boundary untuk triangle nondegenerate.

Degenerate triangle D=0 tidak memiliki koordinat barycentric unik; jangan membagi D. Model filled triangle kita tidak menghasilkan coverage untuk kasus ini. Mode rasterisasi lain, seperti conservative rasterization, dapat memiliki aturan tambahan yang tidak dicakup.

## GEV03.04 — Sample pixel dan aturan shared edge

Single sample model Vulkan menempatkan sample di pusat fragment pixel biasa, yaitu (i+1/2,j+1/2) untuk raster 1×1 tanpa fitur khusus. Jika semua edge equality disertakan untuk setiap triangle, dua triangle berbagi diagonal dapat menggambar sample yang sama dua kali. Jika semua equality ditolak, muncul celah.

Khronos Vulkan menjamin tepat satu polygon mencakup sample edge bersama ketika dua polygon terletak pada sisi berlawanan dari edge identik. Spesifikasi berlaku sesuai kondisi tersebut; bukan kewajiban menyebut semua vendor memakai implementasi top-left tertentu.

Untuk CPU oracle kita memilih aturan top-left yang eksplisit. Normalisasikan winding menjadi D positif (visual clockwise pada y-down). Edge inclusion jika:
- dy negatif (edge menuju ke atas); atau
- dy nol dan dx positif (edge horizontal menuju kanan).

Semua sample dengan E positif lolos edge; E=0 hanya lolos edge inclusive. E negatif ditolak. Ini memasukkan tepi kiri dan atas pada triangle dengan convention yang dipilih. Untuk edge nonzero, membalik orientasi mengubah dx,dy menjadi negatif sehingga tepat salah satu dari e dan reverse(e) inclusive.

Bukti shared edge: setelah normalisasi orientasi, dua triangle bersebelahan mempunyai arah edge bersama yang berlawanan. Jika sample terletak pada interior edge (bukan salah satu vertex) dan memenuhi dua edge lainnya secara strict, satu triangle menerima equality, satunya menolak. Pada vertex pertemuan banyak primitive perlu aturan keseluruhan; oracle menguji partisi rectangle lengkap dengan beberapa grid.

Contoh square (0,0),(4,0),(4,4),(0,4), dibagi diagonal. Dua triangle menutup 16 sample pixel pusat. Empat sample tepat diagonal x=y; aturan memastikan masing-masing hanya sekali. Rectangle half-open juga menjelaskan kenapa pixel indeks 0..3, bukan 0..4.

Bounding box mempersempit iterasi kandidat sample; scissor dan extent tetap harus mencegah indeks di luar image. Floating epsilon simetris yang menganggap area hampir nol sebagai equality tidak otomatis menjaga shared-edge ownership. Fixed-point atau aritmetika presisi sesuai perangkat diperlukan untuk representasi konsisten.

## GEV03.05 — Atribut perspective-correct

Interpolasi berarti memperkirakan atau menentukan nilai di antara titik. Untuk proyeksi perspektif, atribut asli tidak umumnya linear dalam x,y framebuffer karena pembagian w mengubah bobot.

Misalkan clip vertices C_i mempunyai w_i positif dan atribut a_i. Bobot affine pada clip triangle adalah μ_i dengan jumlah satu. Titik clip yang sesuai adalah Σμ_i C_i. Setelah divide, screen point merupakan gabungan screen vertices dengan bobot:
```math
\lambda_i=\frac{\mu_i w_i}{\sum_j\mu_j w_j}.
```
Balik hubungan:
```math
\mu_i=\frac{\lambda_i/w_i}{\sum_j\lambda_j/w_j}.
```
Sehingga atribut smooth:
```math
a(P)=\frac{\sum_i\lambda_i a_i/w_i}
{\sum_i\lambda_i/w_i}.
```

Contoh λ=(1/3,1/3,1/3), w=(1,2,4), atribut a=(0,1,0). Numerator 1/6, denominator 7/12, hasil 2/7, bukan 1/3. Jika semua w sama, rumus kembali ke linear interpolation.

Untuk UV texture gunakan rumus per komponen. Noperspective sengaja memilih affine interpolation dalam framebuffer (berlaku sesuai shader interface); flat tidak menginterpolasi, memakai hasil flat shading sesuai provoking vertex. Centroid dan sample mengubah lokasi evaluasi interpolasi, bukan sekadar mencampur atribut dengan rumus lain.

Depth rasterizer z_d= z_c/w_c adalah kasus berbeda. Pada screen point:
```math
z_d(P)=\sum_i\lambda_i\frac{z_{c,i}}{w_i}.
```
Bukti: z_d=Σμ_i z_ci / Σμ_i w_i, substitusi hubungan μ dan λ memberi rumus linear. Jangan melakukan perspective-correct formula kedua kali pada depth yang sudah dibagi.

## GEV03.06 — Depth buffer dan pengujian

Depth buffer menyimpan depth pada lokasi raster, biasanya per sample untuk multisample. Depth test membandingkan incoming fragment depth dengan nilai depth attachment. Dalam desain proyeksi biasa near→0, far→1, clear depth 1, dan compare LESS, sample dengan depth lebih kecil menang.

Contoh depth storage awal 1. Fragmen pertama depth 0.6 lolos dan menulis 0.6. Fragmen kedua 0.3 lolos, menulis 0.3. Fragmen 0.5 berikutnya gagal. Equality pada LESS gagal; LEQUAL menerima. Jika depth test lolos namun depth write tidak aktif, storage tidak berubah. Depth write bergantung pada state dan tahap test lain, bukan setiap pemanggilan fragment shader.

Depth attachment tidak ada berarti depth test dilewati sesuai Vulkan. Berbagai state depth clamp/range, stencil, fragment shader output depth, early/late tests atau discard dapat mengubah proses. Model ini memakai opaque fill, tanpa stencil, tanpa shader depth replacement, compare dan write sederhana.

Reverse-Z memilih near→1 dan far→0, clear 0, compare GREATER. Dari bab kamera d>0, formula finite:
```math
z_{\mathrm{rev}}(d)=1-z_d(d)=
\frac{n}{F-n}\left(\frac Fd-1\right).
```
Saat F menuju tak hingga, z_rev=n/d. Ini sering membantu floating-point depth precision karena distribusi representasi float dekat nol. Bukan jaminan semua format fixed-point atau semua konfigurasi lebih baik. Semua state harus konsisten; jangan hanya mengganti compare op.

Z-fighting dapat terjadi ketika dua permukaan menghasilkan depth sama atau hampir sama pada precision attachment. Menjauhkan near plane dari nol bila scene memungkinkan dapat mengurangi kehilangan presisi. Transparent blending membutuhkan urutan dan kebijakan depth write yang cocok; depth test saja tidak menyelesaikan seluruh transparansi.

## GEV03.07 — Viewport, scissor dan batas image

Viewport memetakan NDC ke framebuffer secara kontinu. Scissor berasal dari scissors, gunting; ia membatasi sample pada rectangle. Dalam Vulkan, scissor rectangle memilih sample dengan koordinat dalam interval half-open pada x dan y:
```math
o_x\leq x_f<o_x+w,\qquad o_y\leq y_f<o_y+h.
```

Dengan scissor offset (1,1), extent (2,2), pixel pusat (1.5,1.5) lolos, (3,1.5) di luar. Scissor tidak memindahkan vertex dan tidak mengubah perspective matrix. Render area dan extent attachment juga membatasi area yang sah; jangan memproses alamat storage di luar.

Jika viewport W=800,H=600,Y=0, NDC y=1 menjadi y_f=600. Ini batas kontinu, bukan pixel index sah; pusat terakhir ialah 599.5. Ketika viewport memakai negatif H, scissor masih menggunakan rectangle framebuffer yang sah, bukan height negatif.

State viewport/scissor dapat statis di pipeline atau dinamis ketika command recorded sesuai pipeline configuration dan fitur. Mengubah scissor dapat mengurangi coverage tanpa mengubah projection, berguna untuk UI clipping atau render ke subregion.

## GEV03.08 — MSAA, coverage mask dan sample shading

Anti-aliasing mengurangi artefak sampling. Multi-sample anti-aliasing (MSAA) mengambil beberapa lokasi sample per pixel untuk menentukan coverage geometri. Setiap sample attachment dapat menyimpan color/depth/stencil sesuai format dan konfigurasi.

Contoh offline pattern empat titik (1/4,1/4), (3/4,1/4), (1/4,3/4), (3/4,3/4) dalam pixel. Triangle dengan jumlah x+y lebih kecil dari 1 mencakup titik pertama (sum=1/2). Dua sample sum=1 berada di boundary, hasil bergantung edge rule. Coverage mask adalah bitvector: mask 0001 berarti sample 0 tercakup.

Sample positions hardware Vulkan dapat mengikuti standard sample locations atau lokasi lain sesuai property/feature. Empat titik ilustrasi ini bukan klaim pola standar device. Coverage mask dapat dikombinasikan dengan mask lain dan fragment operations. Resolve warna menggabungkan beberapa color sample menjadi satu pixel sesuai mode/format. Dalam CPU model kita memakai rata-rata sederhana.

MSAA tidak otomatis berarti fragment shader empat kali per pixel pada 4×. Shader invocation dapat mencakup beberapa sample. Sample shading mengatur minimum unique sample evaluations; bila aktif pada N sample dan minSampleShading m, batas minimum invocation per fragment adalah max(ceil(mN),1), sesuai kondisi spesifikasi. Beberapa builtin/per-sample input dapat memaksa atau mengaktifkan evaluasi per sample. Feature serta batas device harus diperiksa.

MSAA membantu geometric edge aliasing, tidak otomatis menghilangkan aliasing akibat tekstur, shader, specular highlight atau motion. SSAA mengevaluasi shading pada resolusi sampling lebih tinggi secara lebih umum; biaya dan keuntungan berbeda.

## GEV03.09 — CPU rasterizer oracle

Oracle berarti rujukan hasil yang kita gunakan untuk memeriksa implementasi. Kita membangun rasterizer kecil menggunakan bilangan rasional exact, triangle yang telah berada di framebuffer, aturan top-left jelas, barycentric, depth dan sample mask.

Tujuan bukan kecepatan. Dengan oracle, kita memeriksa counterexample konkret: coverage shared edge tepat satu, barycentric sum satu, perspective formula known result, depth order invariant untuk warna opaque dengan depth berbeda, scissor half-open, dan degenerasi.

Khronos hanya mewajibkan coverage shared edge dalam kondisi spesifik. CPU edge selection boleh berbeda dari pilihan hardware untuk beberapa sample boundary yang tidak dijamin secara spesifik. Precision model GPU, fixed-point rounding serta sample locations dapat menghasilkan perbedaan yang legal; jangan menyimpulkan driver rusak hanya dari beda satu pixel tanpa membaca aturan.

<!-- python-test: gev-raster-coverage-depth-oracle -->
```python
from fractions import Fraction as Q
from itertools import permutations

def E(a,b,p):
    return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])

def included(a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    return dy<0 or (dy==0 and dx>0)

def vertices_ccw_numeric(tri):
    a,b,c=tri
    d=E(a,b,c)
    if d==0: return None
    return (a,b,c) if d>0 else (a,c,b)

def coverage(tri,p):
    t=vertices_ccw_numeric(tri)
    if t is None: return False
    pairs=zip(t,(t[1],t[2],t[0]))
    return all(E(a,b,p)>0 or (E(a,b,p)==0 and included(a,b))
               for a,b in pairs)

def bary(tri,p):
    a,b,c=tri
    d=E(a,b,c)
    if d==0: raise ValueError("degenerate")
    return tuple(Q(e)/Q(d) for e in (E(b,c,p),E(c,a,p),E(a,b,p)))

def smooth(weights, ws, attribs):
    inv=[l/Q(w) for l,w in zip(weights,ws)]
    return sum(x*a for x,a in zip(inv,attribs))/sum(inv)

def linear(weights, attribs):
    return sum(l*a for l,a in zip(weights,attribs))

def scissor(p,rect):
    x,y=p; ox,oy,w,h=rect
    return ox<=x<ox+w and oy<=y<oy+h

def mask(tri, pixel, offsets, rect):
    x,y=pixel
    ans=0
    for i,(dx,dy) in enumerate(offsets):
        p=(x+dx,y+dy)
        if scissor(p,rect) and coverage(tri,p):
            ans|=1<<i
    return ans

def draw_depth(fragments, reverse=False, write=True):
    depth=Q(0 if reverse else 1)
    color=None
    for z,c in fragments:
        pass_depth=(z>depth) if reverse else (z<depth)
        if pass_depth:
            color=c
            if write: depth=z
    return depth,color

# Rectangle tiles: all samples strictly within outer bounds
# are owned once, including samples on their common edge.
center=((Q(1,2),Q(1,2)),)
four=((Q(1,4),Q(1,4)),(Q(3,4),Q(1,4)),
      (Q(1,4),Q(3,4)),(Q(3,4),Q(3,4)))
for w in range(1,7):
    for h in range(1,6):
        a,b,c,d=(0,0),(w,0),(w,h),(0,h)
        for t0,t1 in [((a,b,c),(a,c,d)),((a,b,d),(b,c,d))]:
            for x in range(w):
                for y in range(h):
                    for offsets,full in [(center,1),(four,15)]:
                        m0=mask(t0,(x,y),offsets,(0,0,w,h))
                        m1=mask(t1,(x,y),offsets,(0,0,w,h))
                        assert (m0&m1)==0 and (m0|m1)==full
            # Both original and reversed/cyclic winding give same coverage
            # in this uncullled oracle.
            p=(Q(1,2),Q(1,2))
            assert all(coverage(t,p)==coverage(t0,p) for t in permutations(t0))

tri=((0,0),(4,0),(0,4))
p=(1,2)
assert E(*tri)==16
assert -Q(E(*tri),2)==-8 # Vulkan signed area
weights=bary(tri,p)
assert weights==(Q(1,4),Q(1,4),Q(1,2))
assert sum(weights)==1
assert tuple(sum(l*v[i] for l,v in zip(weights,tri)) for i in (0,1))==p
assert not coverage(((0,0),(1,1),(2,2)),(1,1))
w=(Q(1,3),)*3
assert smooth(w,(1,2,4),(0,1,0))==Q(2,7)
assert linear(w,(0,1,0))==Q(1,3)
assert smooth(w,(2,2,2),(0,1,0))==Q(1,3)
assert linear(w,(0,Q(1,2),1))==Q(1,2)
assert scissor((Q(3,2),Q(3,2)),(1,1,2,2))
assert not scissor((3,Q(3,2)),(1,1,2,2))
small=((0,0),(1,0),(0,1))
assert mask(small,(0,0),four,(0,0,1,1))==1
assert mask(small,(0,0),four,(1,0,1,1))==0
frags=[(Q(3,5),"far"),(Q(3,10),"near"),(Q(1,2),"middle")]
for order in permutations(frags):
    assert draw_depth(order)==(Q(3,10),"near")
    assert draw_depth([(1-z,c) for z,c in order],reverse=True)==(Q(7,10),"near")
assert draw_depth([(Q(1,2),"a"),(Q(1,2),"b")])==(Q(1,2),"a")
assert draw_depth(frags,write=False)==(1,"middle")
# CPU box resolve: four color values, only sample 0 covered white
assert sum((1,0,0,0))/Q(4)==Q(1,4)
```

Fixture tidak mengalokasikan framebuffer nyata; depth oracle melewatkan satu sample berurutan untuk membuktikan keputusan. Rectangle coverage exhaustif pada dimensi kecil (dua diagonal, satu atau empat sample). Bias tie-break dan pola sample eksplisit, tidak diklaim bit-for-bit GPU.

### Sumber aktual

K54 — Khronos Vulkan-Docs v1.4.372 pinned 52a587d618bb7be59f3ed023843ac813c65c2247, [chapters/primsrast.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/v1.4.372/chapters/primsrast.adoc), Multisampling, Sample Shading, Basic Polygon Rasterization dan barycentric formulas (blob f67b904367757fdeca81853d4ea760e703d30d02); [chapters/fragops.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/v1.4.372/chapters/fragops.adoc), Scissor Test, Depth Test, Depth Comparison, Depth Attachment Writes (blob aff641e0762198f0123e0cc1c8ed35c9232168f4); [chapters/vertexpostproc.adoc](https://github.com/KhronosGroup/Vulkan-Docs/blob/v1.4.372/chapters/vertexpostproc.adoc), Clipping Shader Outputs, Controlling the Viewport (blob 015cd70237ed0b1b1e0b0ac9e6a78b227fd415bc). Derivasi top-left CPU adalah convention pedagogis dengan pembuktian sendiri, bukan klaim semua perangkat memakai aturan yang sama. Seluruh fixture dan soal asli.

## Latihan bertahap

1. E((0,0),(3,0),(1,2))?
2. E((0,0),(3,0),(1,−2))?
3. P=(4,0) terhadap A=(0,0), B=(3,0) memiliki E nol; apakah di ruas?
4. Apakah E affine-linear dalam P?
5. Bagaimana E berubah bila P.x bertambah 1?
6. Dengan y-down, D positif menunjukkan orientasi visual apa?
7. Triangle (0,0),(3,0),(0,2): D?
8. Area signed Vulkan?
9. FrontFace mana membuat triangle soal 7 front-facing?
10. Apakah zero-area triangle front-facing?
11. CullMode FRONT_AND_BACK memberi apa?
12. Apakah face culling menentukan objek mana menutupi objek lain?
13. D mengapa tidak boleh nol pada barycentric?
14. Untuk A=(0,0),B=(4,0),C=(0,4), P=(2,1), λ_B?
15. λ_C?
16. λ_A?
17. Apakah jumlah λ selalu satu untuk triangle nondegenerate?
18. Pada A, barycentric?
19. Untuk P di luar, dapatkah salah satu bobot negatif?
20. Apa masalah memasukkan semua equality edge?
21. Apa masalah menolak semua equality edge?
22. Edge (0,0)→(3,0), inclusive model?
23. Reverse edge soal 22 inclusive?
24. Edge (0,3)→(0,0), inclusive?
25. Edge (0,0)→(0,3), inclusive?
26. Berapa sample pusat untuk square 4×4?
27. Mengapa top-left CPU bukan klaim normatif semua GPU?
28. Jika w semua sama, formula smooth menjadi?
29. λ=(1/3,1/3,1/3), w=(1,2,4), a=(0,1,0), hasil?
30. Hasil affine untuk a soal 29?
31. Apakah noperspective memakai formula perspective-correct?
32. Apakah flat interpolasi nilai semua vertex?
33. λ=(1/4,1/4,1/2), z_d=(0,0,1), depth?
34. Normal clear 1, LESS incoming 0.7, lolos?
35. Storage 0.7, LESS incoming 0.7, lolos?
36. Storage 0.7, LEQUAL incoming 0.7?
37. Reverse-Z clear dan compare apa?
38. Infinite far reverse depth pada d=4n?
39. Depth write false, incoming lolos; apa perubahan depth?
40. Apakah depth test sama dengan alpha blending?
41. Scissor (2,3,4,2), x=6,y=4 inside?
42. Scissor sama, x=2,y=3 inside?
43. Apakah scissor mengubah posisi vertex?
44. Viewport 800×600 dengan NDC x=1, x_f?
45. Apakah x=800 adalah indeks pixel terakhir?
46. Coverage mask 0101 berarti sample mana tercakup?
47. MSAA 4× otomatis empat shader invocation setiap pixel?
48. N=4, minSampleShading=.5, minimum invocation sesuai mode aktif?
49. Apakah semua GPU memakai pola empat titik fixture?
50. Apakah uji CPU membuktikan Vulkan driver benar?

## Evaluasi mandiri

1. Turunkan rumus incremental edge function ketika x atau y bertambah satu.
2. Triangle A=(1,1), B=(5,1), C=(1,5), P=(2,3): hitung D, signed area Vulkan dan λ.
3. Apabila viewport height dibalik sementara width tetap, apa efek terhadap signed area dan frontFace?
4. Buktikan satu owner untuk sample interior edge bersama pada aturan top-left.
5. λ=(1/2,1/4,1/4), w=(1,2,2), a=(0,4,8): hitung perspective-correct value.
6. Pada bobot soal 5, z_d=(0,1/2,1), hitung depth. Mengapa tidak memakai rumus smooth lagi?
7. Incoming depths .9,.3,.5, clear 1 dan LESS+write: urutan nilai storage. Ulangi reverse dengan 1−z dan GREATER.
8. Scissor offset (10,20) extent (3,5). Tentukan status sample (12.5,24.5), (13,24), (10,25).
9. Empat sample warna (1,0,1,0); CPU average resolve? Apakah ini membuktikan warna hardware identik?
10. Jelaskan tiga uji oracle yang dapat menangkap kesalahan rasterizer serta dua aspek yang tidak diuji.

## Pembahasan latihan

1. 6.
2. −6.
3. Tidak, pada perpanjangan garis.
4. Ya, linear plus constant.
5. Kurangi b_y−a_y.
6. Clockwise.
7. 6.
8. −3.
9. CLOCKWISE.
10. Tidak.
11. Semua triangle dibuang dalam mode tersebut.
12. Tidak; occlusion membutuhkan depth atau metode lain.
13. Karena pembagi nol, basis affine triangle tidak independen.
14. 1/2.
15. 1/4.
16. 1/4.
17. Ya, dari identitas edge sums.
18. (1,0,0).
19. Ya.
20. Shared edge dapat ditulis dua kali.
21. Shared edge dapat menjadi celah.
22. Ya, dy=0 dan dx positif.
23. Tidak.
24. Ya, dy negatif.
25. Tidak, dy positif.
26. 16.
27. Khronos menjamin ownership shared edge, tidak menyatakan semua hardware memilih model exact rule ini.
28. Affine interpolation.
29. 2/7.
30. 1/3.
31. Tidak, linear framebuffer.
32. Tidak, nilai flat sesuai provoking vertex.
33. 1/2.
34. Ya.
35. Tidak karena equality.
36. Ya.
37. Clear 0, GREATER.
38. 1/4.
39. Tetap, jika tidak ada depth write.
40. Tidak.
41. Tidak, ujung kanan eksklusif.
42. Ya, batas kiri atas inklusif.
43. Tidak.
44. 800 (asal viewport x=0).
45. Tidak, terakhir 799; sample pusat 799.5.
46. Bit 0 dan 2.
47. Tidak.
48. max(ceil(2),1)=2.
49. Tidak, periksa property/state.
50. Tidak; menguji model, bukan driver.

## Pembahasan evaluasi

1. E=(b_x−a_x)(y−a_y)−(b_y−a_y)(x−a_x). Increment x mengubah suku kedua sebesar −(b_y−a_y), increment y mengubah suku pertama sebesar b_x−a_x.
2. D=16. Vulkan a=−8. Dari posisi relatif, λ_B=1/4, λ_C=1/2 dan λ_A=1/4.
3. Transformasi Y mempunyai determinant 2D berubah tanda, maka area signed berubah tanda. Jika ingin mempertahankan sisi front-facing, ganti frontFace atau kompensasi flip di tempat lain, tidak keduanya tanpa alasan.
4. Dalam D positif, edge bersama arahnya berlawanan. Untuk dy≠0, hanya satu arah dy negatif; horizontal dy=0 dan dx≠0, hanya satu dx positif. Sample tengah edge memenuhi edge lain strict, jadi tepat satu triangle menerima equality.
5. Numerator=(1/2)*0+(1/4)*4/2+(1/4)*8/2=3/2. Denominator=1/2+1/8+1/8=3/4. Hasil 2.
6. 0+1/8+1/4=3/8. Depth sudah z_c/w dan linear screen-space; membobot 1/w kembali mengubah makna.
7. Normal 1→.9→.3→.3. Reverse 0→.1→.7→.7. Warna sampel depth terdekat menang pada kedua convention.
8. Pertama inside, kedua outside karena batas kanan 13 eksklusif, ketiga outside karena batas bawah 25 eksklusif.
9. Rata-rata 1/2 dalam model. Resolve hardware tergantung mode/format dan state; model tidak menguji itu.
10. Tes partisi rectangle menangkap celah/double coverage; barycentric/atribut menangkap kesalahan pembagian w; depth order menangkap compare/clear salah. Tidak menguji device subpixel precision dan fragment shader actual/sample location vendor; juga tidak menguji sinkronisasi.
