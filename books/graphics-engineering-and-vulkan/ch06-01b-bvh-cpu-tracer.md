# Bab 6.1 B — BVH dan tracer CPU

Saat adegan memuat sejuta triangle, memeriksa semua triangle untuk setiap ray mahal. Kita akan mengurangi jumlah pemeriksaan dengan membangun struktur batas. Struktur ini tidak mengubah definisi hit; ia hanya membuktikan bagian mana tidak perlu diperiksa.

## GEV06.06 — Konstruksi BVH

Bounding Volume Hierarchy (BVH) merupakan pohon yang setiap node menyimpan volume yang melingkupi seluruh primitive di bawahnya. Primitive berarti elemen geometri dasar yang dapat diuji perpotongan. Hierarchy dari gagasan pengelompokan bertingkat.

Di BVH primitive subdivision, setiap primitive ditempatkan tepat sekali pada leaf. Kotak dua anak dapat saling overlap; berbeda dari spatial partition yang membagi ruang. Parent box harus mencakup semua child bounds.

Algoritme median sederhana:

1. Hitung AABB tiap primitive.
2. Gabungkan bounds menjadi batas node.
3. Jika jumlah primitive sedikit, jadikan leaf.
4. Pilih sumbu dengan rentang centroid terbesar.
5. Urutkan atau partition primitive menurut centroid di sumbu itu, pisahkan di tengah.
6. Rekursi ke dua bagian; pastikan setiap split menghasilkan dua bagian tidak kosong.

Jika centroid semua sama, masih mungkin membagi menurut jumlah primitive atau membuat leaf. Jangan membuat rekursi tanpa kemajuan. Algoritme median menyeimbangkan jumlah primitive, bukan jaminan ray traversal seimbang atau volume overlap minim.

Untuk pohon biner penuh dengan satu primitive tiap leaf dan N>0, terdapat N-1 node internal, total 2N-1. Buktinya dengan menghitung edge: jika I internal dan N leaf, jumlah edge 2I, juga I+N-1, maka I=N-1. Pohon dengan beberapa primitive per leaf memiliki lebih sedikit node.

## GEV06.07 — Traversal BVH

Traversal berasal dari gagasan melintasi struktur. Dari root, uji apakah ray mengenai box node. Bila tidak, semua primitive di dalam box tidak mungkin mengenai ray; skip subtree. Bila leaf, uji primitive. Bila internal, lanjut ke anak yang mungkin terkena.

Untuk closest hit, pertahankan batas t_best. Saat kandidat yang lebih dekat ditemukan, perbarui batas. Anak yang interval box-nya dimulai setelah t_best tidak perlu dikunjungi. Prioritas anak dengan t_enter lebih kecil sering membantu mempersempit t_best lebih cepat. Jika tie pada jarak, traversal tetap harus memeriksa kandidat yang dapat memenuhi kebijakan ID.

**Bukti kebenaran dalam aritmetika real:** karena tiap primitive subset batas node, hit primitive mengimplikasikan adanya titik ray dalam box. Jadi jika box miss, primitive miss. Jika hit lebih jauh daripada t_best, ia tidak dapat mengubah hasil closest; pruning sah. Ini bergantung pada bounds konservatif dan test tidak false-negative.

Any-hit untuk ray visibilitas boleh kembali segera setelah blocker valid ditemukan. Closest hit tidak boleh mengakhiri traversal hanya karena mengunjungi leaf pertama, sebab box dekat tidak menjamin primitive dekat.

Traversal stack perlu kapasitas sesuai depth pohon. Root kosong harus ditangani. Bentuk flattened array dapat meningkatkan locality, tetapi cache, layout dan ray coherence adalah faktor empiris. Kompleksitas worst-case dapat tetap O(N), misalnya bounds overlap semua pada arah yang sama. Median seimbang bukan bukti O(log N) ray.

## GEV06.08 — Surface area heuristic dan biaya

Heuristic adalah aturan pendekatan untuk membuat pilihan, tidak menjamin optimum global. SAH (surface area heuristic) memperkirakan biaya traversal dan intersection berdasarkan area batas node. Pada asumsi distribusi ray ideal tertentu yang melewati parent, peluang relatif anak ditembus diperkirakan rasio luas permukaan.

Untuk box berdimensi a,b,c:

```math
A=2(ab+bc+ca)
```

Misalkan parent mempunyai luas A_P, child kiri/kanan luas A_L, A_R, jumlah primitive N_L,N_R. Dengan biaya traversal C_T dan biaya primitive C_I:

```math
C_{\mathrm{split}}=C_T+C_I\left(
\frac{A_L}{A_P}N_L+\frac{A_R}{A_P}N_R\right)
```

Biaya leaf adalah $C_I(N_L+N_R)$. Hitung kandidat split, pilih biaya lebih kecil jika memenuhi batas konstruksi. Rasio luas tidak perlu berjumlah 1 karena satu ray dapat menyentuh kedua anak.

Contoh parent area 100; kiri area 30 dan 3 primitive; kanan area 60 dan 5 primitive; C_T=1, C_I=1. Biaya split:

```math
1+0.3(3)+0.6(5)=4.9
```

Leaf biaya 8; model lebih menyukai split. Kandidat lain area 60 dan 70 dengan 4 primitive tiap anak memberi biaya 1+2.4+2.8=6.2, kurang baik daripada 4.9.

Area parent nol (misalnya bounds runtuh menjadi garis) membuat pembagian tidak sah. Pilih fallback leaf atau split jumlah yang tetap maju. SAH tidak memprediksi waktu dalam mikrodetik: konstanta, ray distribution, memory traffic, SIMD dan ukuran leaf perlu diukur. Build quality juga tradeoff dengan waktu konstruksi; scene dinamis dapat refit bounds bila topologi tetap, tetapi kualitas dapat menurun.

## GEV06.09 — Batas robust dan CPU tracer

Tracer CPU minimal menghasilkan hit atau miss, bukan render global illumination. Python di bawah membentuk BVH median untuk sphere, menguji slab dengan kasus paralel, dan menelusuri near-first. Oracle brute force serta oracle analitik terpisah digunakan untuk memverifikasi hasil. Algoritme bukan PBRT dan sengaja kecil.

Model input: sphere positif, pusat integer grid kecil, arah bukan nol, koordinat dan operasi berhingga, interval t positif. Jika hit tepat sama, ID terkecil menang. Intersection t_max inklusif sehingga leaf lain dengan t sama tetap dapat dipertimbangkan.

<!-- python-test: gev06-bvh-oracle -->
```python
from dataclasses import dataclass
from random import Random
from math import sqrt, inf, copysign, isclose
@dataclass(frozen=True)
class Sphere:
    id: int
    c: tuple
    r: float
    def bounds(self):
        return (tuple(x-self.r for x in self.c),
                tuple(x+self.r for x in self.c))
def combine(bounds):
    return (tuple(min(b[0][i] for b in bounds) for i in range(3)),
            tuple(max(b[1][i] for b in bounds) for i in range(3)))
def slab(o,d,b,hi):
    lo=0.
    for i in range(3):
        x,v,l,h=o[i],d[i],b[0][i],b[1][i]
        if v==0:
            if not l<=x<=h:return None
        else:
            s,t=sorted(((l-x)/v,(h-x)/v))
            lo,hi=max(lo,s),min(hi,t)
            if lo>hi:return None
    return lo
def intersect(o,d,s,hi):
    m=[x-y for x,y in zip(o,s.c)]
    a=sum(v*v for v in d)
    b=2*sum(x*v for x,v in zip(m,d))
    c=sum(x*x for x in m)-s.r*s.r
    D=b*b-4*a*c
    if D<0:return None
    q=-.5*(b+copysign(sqrt(D),b))
    rr=[-b/(2*a)] if q==0 else sorted([q/a,c/q])
    t=next((x for x in rr if 0<x<=hi),None)
    return (t,s.id) if t is not None else None
@dataclass
class Node:
    bounds: tuple
    items: tuple=()
    children: tuple=()
def build(items):
    if not items:return None
    b=combine([s.bounds() for s in items])
    if len(items)<=2:return Node(b,tuple(items))
    spans=[max(s.c[i] for s in items)-min(s.c[i] for s in items)
           for i in range(3)]
    axis=max(range(3),key=lambda i:spans[i])
    seq=sorted(items,key=lambda s:(s.c[axis],s.id))
    n=len(seq)//2
    return Node(b,children=(build(seq[:n]),build(seq[n:])))
def trace(node,o,d,stats):
    if node is None:return None
    best=None
    stack=[node]
    while stack:
        n=stack.pop()
        hi=best[0] if best else inf
        stats["boxes"]+=1
        if slab(o,d,n.bounds,hi) is None:continue
        for s in n.items:
            stats["primitives"]+=1
            hit=intersect(o,d,s,hi)
            if hit is not None and (best is None or hit<best):
                best=hit
                hi=hit[0]
        # Count ordering tests in box instrumentation too.
        order=[]
        for child in n.children:
            stats["boxes"]+=1
            enter=slab(o,d,child.bounds,hi)
            if enter is not None:order.append((enter,child))
        order.sort(key=lambda pair:pair[0],reverse=True)
        stack.extend(child for _,child in order)
    return best
def brute(ss,o,d):
    hits=[h for s in ss if (h:=intersect(o,d,s,inf)) is not None]
    return min(hits) if hits else None
def oracle_x(ss,o):
    # For d=(1,0,0), solve circle cross-section independently.
    hits=[]
    for s in ss:
        k=s.r*s.r-(o[1]-s.c[1])**2-(o[2]-s.c[2])**2
        if k<0:continue
        dx=sqrt(k)
        for x in (s.c[0]-dx,s.c[0]+dx):
            t=x-o[0]
            if t>0:hits.append((t,s.id))
    return min(hits) if hits else None
def match(a,b):
    if a is None or b is None:return a is None and b is None
    return a[1]==b[1] and isclose(a[0],b[0],rel_tol=1e-11,abs_tol=1e-11)
scene=[Sphere(i,(5*i,0,0),1.) for i in range(24)]
tree=build(scene)
stats={"boxes":0,"primitives":0}
assert trace(tree,(-3,0,0),(1,0,0),stats)==(2.,0)
assert stats["primitives"]<len(scene)
assert trace(None,(0,0,0),(1,0,0),stats) is None
same=build([Sphere(8,(0,0,0),1),Sphere(2,(0,0,0),1),
            Sphere(4,(0,0,0),1)])
assert trace(same,(-2,0,0),(1,0,0),stats)==(1,2)
rng=Random(103)
for i in range(250):
    o=(rng.randint(-5,125),rng.choice([0,.5,2]),0)
    d=(1,0,0)
    a=trace(tree,o,d,stats)
    assert match(a,brute(scene,o,d))
    assert match(a,oracle_x(scene,o))
for _ in range(150):
    o=(rng.uniform(-5,125),rng.uniform(-3,3),rng.uniform(-2,2))
    d=(rng.uniform(.1,1),rng.uniform(-.2,.2),rng.uniform(-.2,.2))
    assert match(trace(tree,o,d,stats),brute(scene,o,d))
```

Tes pertama hanya menunjukkan pruning pada scene terpisah sederhana. 250 ray axial diperiksa juga dengan rumus cross-section terpisah; 150 ray nonaxial dibandingkan brute force menggunakan intersector yang sama untuk menguji traversal. Tidak ada klaim bahwa 400 ray membuktikan error bounds semua scene atau performa GPU. Oracle analitik juga floating-point, bukan aritmetika exact rasional.

**Audit lanjutan:** uji scale ekstrem, NaN/Inf rejection, direction nol, degenerate triangles, ray parallel pada tepi box, origin di dalam, tangent, shared edges dan interval yang sangat pendek. Toleransi hit harus mempertimbangkan skala. Untuk produksi, bandingkan hasil BVH dengan baseline independent atau precision lebih tinggi, dan kumpulkan jumlah box/primitive serta waktu per workload secara terpisah.

Sumber K53 PBRT4 §7.3 Bounding Volume Hierarchies, khususnya §7.3.1–7.3.4 (construction, SAH, HLBVH, compact traversal), §6.1.2 Ray–Bounds Intersections, §6.8 Managing Rounding Error. https://pbr-book.org/4ed/Primitives_and_Intersection_Acceleration/Bounding_Volume_Hierarchies . Fixture memakai model median/stack orisinal, bukan kode PBRT atau SAH builder.


## Latihan bertahap

**L1.** Apa BVH?

**L2.** Apakah child box boleh overlap?

**L3.** Pada primitive subdivision sederhana primitive disimpan berapa kali?

**L4.** Parent bounds harus bagaimana?

**L5.** Cara median split?

**L6.** Centroid identik seluruhnya; fallback?

**L7.** BVH 1 primitive per leaf, N=5, node?

**L8.** N=1, node?

**L9.** N=10, internal?

**L10.** Root kosong?

**L11.** Box node miss, perlu test primitive subtree?

**L12.** Jika box hit, primitive pasti hit?

**L13.** Closest hit t_best=3, child entry=4?

**L14.** Child entry=3, tie ID?

**L15.** Any hit visibilitas perlu closest?

**L16.** Mengapa near-first?

**L17.** Apakah leaf pertama yang ditemui pasti closest?

**L18.** Worst-case traversal?

**L19.** Pohon median seimbang menjamin O(log N) ray?

**L20.** Flattened array mengubah geometri hit?

**L21.** SAH kepanjangan?

**L22.** Luas box 1×2×3?

**L23.** Luas box 2×2×2?

**L24.** Parent 100, child30: rasio?

**L25.** Parent 100, child 60 dan 70: rasio jumlah?

**L26.** Biaya leaf 8, CI=2?

**L27.** CT=1, CI=1, AL/AP=.3, NL3, AR/AP=.6, NR5?

**L28.** CT=1, CI=1, rasio .6/.7, NL=NR=4?

**L29.** Manakah split 4.9 atau 6.2?

**L30.** Area parent nol?

**L31.** Apakah SAH cost waktu mikrodetik?

**L32.** Refit mengubah apa?

**L33.** Apakah refit selalu menjaga kualitas?

**L34.** Mengapa compare brute force?

**L35.** Jika brute force dan tracer memakai intersector sama, kesalahan shared dapat terdeteksi?

**L36.** Oracle axial sphere memakai apa?

**L37.** Tie t sama, siapa menang di fixture?

**L38.** Stats boxes menghitung apa?

**L39.** Apakah fixture mengukur GPU?

**L40.** Apa yang perlu diuji sebelum production?

## Evaluasi mandiri

**E1.** Buktikan total node biner penuh untuk N leaf.

**E2.** Tunjukkan invariant parent bounding box.

**E3.** Mengapa pruning box tidak boleh false-negative?

**E4.** Jika t_best=4 dan child entry=4 tetapi ID leaf lebih kecil, bagaimana?

**E5.** Parent area 200, child area 60/90 dan count 4/5, CT=2 CI=3. Hitung biaya split dan leaf.

**E6.** Parent area 60, kandidat A area 20/30 count 3/3, kandidat B 35/40 count 2/4, CT=1 CI=1. Pilih.

**E7.** Mengapa split dengan sedikit primitive tiap child masih bisa buruk?

**E8.** Apa dampak scene semua sphere pusat sama?

**E9.** Rancang oracle independen untuk ray x-axis dan sphere.

**E10.** Apa perbedaan klaim outcome fixture dengan benchmark?

## Solusi latihan

**L1.** Pohon bounds untuk mengelompokkan primitive.

**L2.** Ya.

**L3.** Sekali pada leaf.

**L4.** Melingkupi bounds semua anak.

**L5.** Pilih sumbu centroid, urutkan lalu bagi jumlah tengah.

**L6.** Leaf atau split jumlah yang tetap maju.

**L7.** 9.

**L8.** 1.

**L9.** 9.

**L10.** Immediate miss.

**L11.** Tidak jika bounds dan test konservatif.

**L12.** Tidak.

**L13.** Boleh skip.

**L14.** Tetap periksa jika t sama diterima.

**L15.** Tidak; blocker sah apa pun cukup.

**L16.** Memperoleh batas t_best kecil lebih cepat.

**L17.** Tidak.

**L18.** O(N) pada overlap buruk.

**L19.** Tidak.

**L20.** Tidak bila traversal ekuivalen.

**L21.** Surface area heuristic.

**L22.** 2(2+6+3)=22.

**L23.** 24.

**L24.** 0.3.

**L25.** 1.3, mungkin karena overlap/dua hit.

**L26.** 16.

**L27.** 4.9.

**L28.** 6.2.

**L29.** 4.9 menurut SAH.

**L30.** Fallback karena rasio tidak terdefinisi.

**L31.** Tidak; model biaya.

**L32.** Bounds dari geometri terkini, topologi tetap.

**L33.** Tidak.

**L34.** Menguji kesetaraan closest hit, terutama pruning.

**L35.** Tidak seluruhnya; perlu oracle independen.

**L36.** Cross-section y,z dan solusi x.

**L37.** ID terkecil.

**L38.** Uji box saat pop dan uji tambahan untuk ordering.

**L39.** Tidak.

**L40.** Batas numerik, degenerasi, hit tepi, ray interval, scene beragam dan profil runtime.

## Solusi evaluasi

**E1.** I internal punya dua edge keluar, jadi 2I=I+N-1; I=N-1; total 2N-1.

**E2.** Union bounds komponenwise min seluruh low dan max seluruh high mencakup setiap child.

**E3.** Hit primitive adalah titik ray di dalam bounds; jika box melaporkan miss palsu maka seluruh subtree termasuk hit valid dibuang.

**E4.** Jangan prune kesetaraan jika tie-break mengizinkan ID lebih kecil.

**E5.** 2+3(0.3×4+0.45×5)=12.35; leaf=27.

**E6.** A:1+1+1.5=3.5. B:1+70/60+160/60≈4.833; A.

**E7.** Bounds overlap besar atau menempati area besar, jadi banyak ray memeriksa keduanya.

**E8.** Median masih berakhir karena count, tapi overlap besar dan pruning lemah.

**E9.** Hitung k=R²-(oy-cy)²-(oz-cz)²; jika k≥0, x=cx±sqrt(k), t=x-ox; pilih positif terkecil.

**E10.** Fixture memastikan hit sesuai oracle domain sampel serta pruning satu kasus; benchmark harus mengukur waktu dan workload, bukan menganggap jumlah box selalu mencerminkan waktu.

