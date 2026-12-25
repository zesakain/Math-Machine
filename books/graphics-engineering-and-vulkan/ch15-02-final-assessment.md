# Bab 15.2 A — Evaluasi akhir Graphics Engineering & Vulkan

## GEV15.06 — Evaluasi lintas rendering dan API

65 soal ×3 =195 dan empat kasus ×15 =60. Total 255; target 204/255 dan 10/15 tiap kasus. Gunakan konvensi eksplisit; jangan mengklaim actual device/performance tanpa bukti.

### Soal

1. Apa beda rendering dan rekonstruksi invers?
2. Apa beda pixel fisik dan nilai sample?
3. Hitung offset pixel (2,3) pitch64, 4 byte/pixel.
4. Apa alasan tidak rata-rata sRGB encoded untuk energi?
5. Bedakan rasterization dan ray tracing.
6. Apa arti homogeneous coordinate w?
7. Bagaimana komposisi matriks column vector untuk local→world→view?
8. Apa kegunaan inverse transpose normal?
9. Apa beda perspective dan orthographic?
10. Apa rentang clip z Vulkan default?
11. Mengapa clipping sebelum divide?
12. Apa arti NDC?
13. Mengapa winding perlu konvensi koordinat?
14. Apa tanda degenerasi triangle?
15. Apa tujuan aturan shared edge?
16. Bagaimana perspective correct attribute?
17. Apa beda depth test dan visibility ray trace?
18. Apa yang diukur MSAA coverage?
19. Apa fungsi texture coordinate UV?
20. Apa beda nearest dan bilinear?
21. Mengapa mipmap mengurangi aliasing?
22. Apa beda trilinear dan anisotropic?
23. Apa beda straight dan premultiplied alpha?
24. Apa tujuan tone mapping?
25. Apa satuan flux, irradiance dan radiance?
26. Apa arti solid angle?
27. Mengapa BRDF Lambert albedo/π?
28. Apa beda dielectric dan conductor pada Fresnel?
29. Apa peran masking dan shadowing microfacet?
30. Apa batas metallic-roughness model?
31. Ray o+td, apa arti t?
32. Mengapa akar sphere perlu interval t?
33. Apa tujuan AABB slabs?
34. Bagaimana menolak arah ray nol yang di luar slab?
35. Apa fungsi BVH?
36. Apa arti SAH?
37. Mengapa self-intersection epsilon tidak universal?
38. Apa yang diintegrasikan rendering equation permukaan?
39. Apa syarat PDF pada estimator f/p?
40. Apa keuntungan importance sampling?
41. Apa tujuan MIS?
42. Mengapa Russian roulette membagi bobot dengan survival probability?
43. Apa beda noise berkurang dan estimator unbiased?
44. Apa beda workgroup dan subgroup?
45. Apa fungsi GLSL→SPIR-V?
46. Apa beda API dan driver?
47. Apa beda instance/physical/logical device?
48. Apakah header terbaru memastikan extension?
49. Apa beda feature dan limit?
50. Apa beda memory type dan heap?
51. Apa beda flush dan invalidate?
52. Apa peran descriptor?
53. Apa beda execution dan memory dependency?
54. Fence dan semaphore beda apa?
55. Apakah layout transition selalu discard isi?
56. Mengapa command pending tidak boleh reset?
57. Apa beda pipeline layout dan graphics pipeline?
58. Apa beda render pass dan dynamic rendering?
59. Apa fungsi depth/stencil dan blending?
60. Apa beda frame slot dan swapchain image index?
61. Apa yang dilakukan jika swapchain out of date?
62. Mengapa semaphore present reuse perlu bukti?
63. Apa beda GPU timestamp dan CPU wall clock?
64. Apa bukti nyata compute fixture dan apa tidak?
65. Apa tahap berikut setelah aplikasi Vulkan?

### Studi kasus

**Kasus 1 — Raster triangle.** Tetapkan convention y, edge inclusion, barycentric, projection perspective, depth. Uji dua diagonal rectangle dan degenerate.

**Kasus 2 — Transport cahaya.** Turunkan reflected Lambert, tulis MC estimator, pilih PDF cosine. Uji constant environment, nyatakan bias/variance.

**Kasus 3 — Vulkan resource/sinkronisasi.** Buat data host→compute→host. Pilih memory mask/type, descriptor, shader bounds, barrier dan fence; sertakan noncoherent route.

**Kasus 4 — Frame lifecycle.** Rancang swapchain 3 image dan 2 frames in flight. Uraikan acquire, submit, present, resize, semaphore reuse dan device lost.

### Jawaban soal

1. Rendering menghitung citra dari scene; inverse mencoba scene dari citra yang mungkin tidak unik.
2. Pixel monitor pemancar, sample nilai fungsi/discrete representation.
3. 3×64+2×4=200 byte.
4. Transfer nonlinear, rata-rata harus dihitung linear sesuai basis.
5. Raster primitive→coverage; ray tracing mencari interaksi sepanjang ray.
6. Komponen projective; pembagian w mengubah clip coords ke NDC ketika sah.
7. M_view M_world p, operasi paling kanan dahulu.
8. Menjaga normal tegak lurus terhadap tangent transform linear invertible.
9. Perspektif ukuran berubah dengan depth, orthographic tidak untuk objek searah view.
10. 0≤z_c≤w_c, sebelum perspective divide, bersama batas x/y.
11. Menghindari pembagian di luar domain dan menginterpolasi vertex baru secara sah.
12. Normalized device coordinate hasil pembagian homogeneous clip w.
13. Flip y/reflection dapat mengubah orientation dan front-face.
14. Signed area nol; barycentric division tak sah.
15. Menghindari gap/double coverage pada tepi bersama yang sesuai.
16. Rasio jumlah barycentric a_i/w_i terhadap jumlah barycentric 1/w_i.
17. Depth test memilih sample berdasarkan depth buffer; ray mencari intersection parameter sesuai adegan.
18. Coverage per sample, bukan jaminan shading tiap sample.
19. Memetakan posisi pada permukaan ke domain tekstur.
20. Nearest satu texel; bilinear weighted interpolation empat texel dalam grid 2D.
21. Mengandung representasi prefiltered footprint yang lebih besar.
22. Trilinear menginterpolasi dua mip dengan bilinear; anisotropic mempertimbangkan bentuk footprint anisotropik.
23. Premult menyimpan αC, straight menyimpan C sehingga blend equation berbeda.
24. Mengubah range luminance scene/HDR ke range display dengan kebijakan tampilan.
25. W, W/m², W/(m² sr), secara radiometric.
26. Ukuran arah pada unit sphere, steradian.
27. Integral cosθ pada hemisphere π sehingga reflected hemispherical fraction sama albedo.
28. Dielektrik dan konduktor memiliki model indeks/absorpsi berbeda; pantulan bergantung sudut dan parameter material.
29. Memodelkan facet yang terhalang oleh facet lain.
30. Pendekatan parameter material; bukan semua spektrum, geometri mikro atau transport.
31. Parameter sepanjang d; jarak fisik jika d unit.
32. Intersection di belakang asal atau di luar range tak boleh dipilih.
33. Uji interval intersection di tiap sumbu lalu irisan.
34. Tidak ada intersection; axis parallel dan origin di luar rentang.
35. Mempercepat pencarian dengan bounding hierarchy dan pruning.
36. Heuristik biaya traversal/intersection berdasar luas dan asumsi distribusi.
37. Scale scene, floating point dan error bound berbeda.
38. Incident radiance × BRDF × cosine atas arah hemisphere plus emission.
39. Positive support di mana integrand nonzero, normalisasi dan integrabilitas sesuai domain.
40. Memilih distribusi sesuai integrand untuk mengurangi variance tanpa mengubah expectation.
41. Menggabungkan strategi sampling dengan bobot yang konsisten dan PDF pada domain yang sama.
42. Menjaga expectation kontribusi yang bertahan, dalam batas model.
43. Variance/convergence dan bias berbeda, denoise dapat bias.
44. Workgroup unit dispatch/barrier shared; subgroup grouping execution yang ukuran/fiturnya bergantung implementasi.
45. Menerjemahkan shader ke representasi yang diterima environment Vulkan.
46. API kontrak; driver implementasi.
47. Konteks aplikasi, perangkat ditemukan, koneksi dengan enable feature dan queue.
48. Tidak, runtime support dan enablement.
49. Feature capability yang didukung/diaktifkan; limit batas kapasitas/range.
50. Type memberikan properties dan mengacu heap; heap kapasitas sumber daya.
51. Flush host writes menuju device domain; invalidate device writes untuk host cache setelah dependency/completion sesuai aturan.
52. Mendefinisikan resource binding/interface accessible shader.
53. Execution mengurutkan stages; memory memastikan availability/visibility untuk access tertentu.
54. Fence terutama host menerima completion; semaphore menyinkronkan operasi submission/queues menurut kontrak.
55. Tidak; UNDEFINED memungkinkan discard, transisi lain mengikuti aturan preservasi.
56. Queue masih menggunakan command/resource; perlu completion.
57. Layout descriptor/push constants interface; pipeline memuat program dan state rendering.
58. Keduanya scope attachment rendering dengan model eksplisit berbeda; feature/version check.
59. Uji visibility/area masked; gabung hasil warna sesuai aturan.
60. Identitas reuse resource per frame vs image yang diperoleh acquire.
61. Tangani status/recreate bila surface siap; resource lama tidak dibuang saat masih digunakan.
62. Submit fence tidak selalu menjamin wait present telah selesai.
63. Mengukur domain dan boundary berbeda; periksa availability, valid bits dan timestampPeriod.
64. 257 readback sesuai oracle pada software CPU ICD dengan validation callback; tidak real GPU/WSI/CTS/perf.
65. Driver architecture: loader/ICD, SPIR-V→NIR/backend, resource dan command submission, DRM dan CTS.

### Rubrik

**Kasus 1.** Gunakan convention konsisten, shared-edge rule, barycentric ratio, depth in NDC, reject area zero; independent oracle coverage and nearest-depth. Beri 5 poin definisi/kontrak, 5 penalaran, 5 uji dan batas.

**Kasus 2.** Integral cosθ=π, BRDF=a/π, outgoing radiance=aL untuk constant env. Cosine PDF cosθ/π membuat estimator konstan pada model; batas geometric optics dan sampling. Beri 5 poin definisi/kontrak, 5 penalaran, 5 uji dan batas.

**Kasus 3.** Mask + properties; valid range; flush host/invalidate device bagi noncoherent setelah sinkronisasi sesuai atom; compute SHADER_WRITE→HOST_READ, fence dan oracle. Beri 5 poin definisi/kontrak, 5 penalaran, 5 uji dan batas.

**Kasus 4.** Frame slot command/fence, acquired image index attachment dan present-completion proof, semaphores sesuai reuse boundary, handle OUT_OF_DATE/SUBOPTIMAL, jangan destroy pending; device loss cleanup/recovery sesuai kondisi. Beri 5 poin definisi/kontrak, 5 penalaran, 5 uji dan batas.

**Kredit dan batas:** K53–K56 actual sources selected; soal dan oracle original. Tidak mengklaim implementasi pbrt lengkap, GPU hardware, WSI, driver conformance, maupun produk siap pakai. Domain berikutnya Mesa/Vulkan Driver Engineering.
