# Bab 13.1 A — Testing, debugging dan kontribusi Mesa

Bab terakhir menghubungkan teori driver dengan kebiasaan engineering yang diperlukan sebelum membawa perubahan ke upstream. Tujuannya bukan mengumpulkan klaim "lulus" sebanyak mungkin, melainkan menghasilkan bukti yang dapat diulang pada scope yang dinyatakan.

## MDE13.01 — Exact source build dengan Meson/Ninja dan staging

*Build* berarti mengubah program sumber menjadi artefak. Meson mengonfigurasi dependency dan menghasilkan build files; Ninja menjalankan dependency graph yang dihasilkan. Mesa menggunakan build options untuk menentukan driver, platform, tools dan test yang diperlukan.

Baseline buku adalah Mesa commit 96cb43121031992b85767f9c1be8f3f48e22b1d2 dari release mesa-26.2.4. Jangan memakai label latest untuk reproduksi. Rekam commit, status dirty, dependencies, compiler, Meson dan Ninja version, OS/kernel, target architecture.

Contoh prosedur manual Linux pada checkout terpisah yang sah:

```text
git rev-parse HEAD
git status --short
meson --version
ninja --version
cc --version
meson setup build-study -Dbuildtype=debugoptimized -Dbuild-tests=true -Dvulkan-drivers=amd,swrast --prefix="$PWD/stage-study"
meson compile -C build-study
meson test -C build-study --list
meson install -C build-study
```

Perintah bersifat ilustratif, belum dijalankan. Prasyarat build harus dipenuhi berdasarkan dokumentasi/sistem; jangan memasang paket global tanpa keputusan pemilik mesin. Opsi dalam pinned meson.options mengizinkan amd dan swrast sebagai vulkan-drivers, build-tests sebagai boolean. Driver lainnya dan dependency default mungkin ikut terbangun; periksa configuration summary. Gunakan checkout/build directory terpisah, dan prefix lokal stage-study, bukan install system dengan sudo.

Staging berarti menyiapkan hasil instalasi di lokasi terisolasi untuk audit dan pengujian. Meson juga mendukung DESTDIR untuk staging sesuai prefix. Jalur artefak dapat berbeda berdasarkan multiarch/libdir. Jangan mengasumsikan manifest ICD tertentu terletak pada direktori yang sama di setiap distro. Cari manifest yang dihasilkan dan periksa library_path, architecture, serta dynamic dependencies.

**Landasan pengetahuan.** Build berhasil membuktikan konfigurasi kompilasi tertentu; bukan bukti driver itu dipilih loader, dipakai hardware, atau conformance. Naskah tidak melakukan build Mesa aktual.

## MDE13.02 — Minimal reproduction dan environment variables

*Reproducer* adalah input dan prosedur terkecil yang masih memperlihatkan masalah. Jangan memulai debug dengan aplikasi jutaan baris jika satu compute dispatch cukup menunjukkan mismatch.

Susun reproducer secara bertahap: pin expected/actual, kurangi resource, kurangi shader, kurangi ukuran workload, buang dependency yang tidak perlu. Ulangi hasil pada setiap pengurangan. Jangan menghapus syarat yang sebenarnya menyebabkan gejala.

Environment variable memengaruhi perilaku loader/driver untuk satu proses atau environment tertentu. Pinned docs/envvars.rst menjelaskan VK_DRIVER_FILES untuk memilih manifest ICD tertentu, menggantikan VK_ICD_FILENAMES deprecated. DRI_PRIME dapat memilih GPU dengan aturan yang berbeda antara OpenGL/Vulkan; MESA_VK_DEVICE_SELECT_DEBUG membantu diagnosis pemilihan device. RADV_DEBUG memiliki flag seperti checkir, jika LLVM path dan konfigurasi relevan. Jangan mengaktifkan flag spekulatif yang mengubah synchronization hanya agar reproducer lulus.

Contoh alur manual, bukan run aktual:

```text
VK_DRIVER_FILES="/absolute/path/to/staged-driver.json" vulkaninfo --summary
VK_DRIVER_FILES="/absolute/path/to/staged-driver.json" ./minimal-repro
```

Ganti path dengan artefak yang benar. vulkaninfo harus tersedia. Periksa device/driver identity dan manifest; sekadar setting variable belum membuktikan library yang diuji. Jangan mengubah loader system-wide. Simpan output stdout/stderr serta exit status.

## MDE13.03 — Mesa shader dan NIR unit tests

Unit test memeriksa kontrak komponen tertentu. Pada Mesa, NIR adalah intermediate representation shader yang memiliki optimisasi/lowering dan validator. Unit test memungkinkan menguji perubahan IR tanpa harus menjalankan GPU untuk setiap kasus.

Pinned src/compiler/nir/meson.build mendaftarkan nir_tests dengan suite ['compiler','nir'] dan protocol gtest; nir_algebraic_parser memakai script Python. src/compiler/nir/tests/dce_tests.cpp memiliki regression return_before_loop untuk nir_opt_dce dan memanggil nir_validate_shader. Kasus jump_before_constant_if menguji dead control-flow removal dan validator. Source actual ini menunjukkan bahwa test harus membedakan behavior pass serta IR invariants, bukan hanya berhasil membuat object.

Contoh latihan original: eliminasi dead value pada toy SSA yang memiliki pure expressions dan output. Jika a=3, b=a+2, c=99, output=b, maka c tidak memiliki pengguna dan boleh dihapus jika pure. a tetap diperlukan oleh b.

<!-- python-test: mde13-toy-dce-oracle -->
```python
defs={"a":(),"b":("a",),"c":()}
effects={"b"}
def live(roots):
    needed=set()
    work=list(roots)
    while work:
        name=work.pop()
        if name in needed:
            continue
        needed.add(name)
        work.extend(defs[name])
    return needed
assert live(effects)=={"a","b"}
assert "c" not in live(effects)
assert live({"b","c"})=={"a","b","c"}
```

Model tidak memproses CFG, phi nodes, memory effects atau actual NIR. Untuk pass nyata, periksa side effect, metadata invalidation, dominance, type dan control flow, serta run validator. Jangan menyalin toy algorithm ke NIR tanpa memahami aturan.

Perintah ilustratif setelah build/tests tersedia:

```text
meson test -C build-study --list
meson test -C build-study --suite nir --print-errorlogs
```

Daftar test aktual menentukan target yang tersedia. NIR tests dapat berjalan tanpa actual shader execution sesuai scope tertentu; beberapa ACO/RADV tests memiliki konfigurasi tersendiri. Pinned meson.options menyatakan build-radv-tests dan build-aco-tests terpisah. Lulus test shader IR tidak membuktikan pixel benar pada hardware.

## MDE13.04 — CTS dEQP selection, version dan conformance distinction

CTS berarti Conformance Test Suite. dEQP adalah framework drawElements Quality Program yang menjadi dasar VK-GL-CTS. Khronos repository menyediakan Vulkan tests melalui external/vulkancts.

Gunakan revision CTS tetap. Contoh source yang dibaca: tag vulkan-cts-1.4.4.0, README utama dan external/vulkancts/README.md, serta mustpass/main/vk-default.txt. README pinned menjelaskan dependencies fetch, CMake out-of-source, build deqp-vk, dan parameter mustpass. File vk-default.txt adalah daftar sublist test suite seperti api, binding-model, compute, renderpasses, synchronization dan lainnya. Jangan menyamakan satu file sublist dengan semua CTS.

Prosedur pembelajaran, belum dijalankan:

1. Checkout tag/version CTS yang benar; rekam resolved commit dan dependencies.
2. Baca README pinned; siapkan build sesuai platform.
3. Build deqp-vk sesuai target yang disediakan.
4. Untuk reproduksi awal, pilih case tepat dari test log atau suite listing pada build terkait.
5. Jalankan pada manifest/device yang terverifikasi; simpan command dan log QPA.

Untuk conformance run, README pinned mensyaratkan caselist mustpass dan opsi log tertentu. Ikuti juga prosedur Khronos submission yang berlaku. Menjalankan beberapa test, bahkan banyak test, bukan klaim conformance resmi. Conformance membutuhkan scope implementasi yang relevan dan proses resmi; jangan mengiklankan status Khronos tanpa otorisasi/bukti.

Model contoh status: 80 selected, 75 PASS, 3 FAIL, 2 NOT_SUPPORTED. Jangan laporkan 100% lulus. PASS selected = 75/80; status lain tetap dipisahkan. NOT_SUPPORTED dapat memiliki makna berbeda menurut feature/case dan aturan test campaign.

<!-- python-test: mde13-cts-ledger -->
```python
from collections import Counter
statuses=["PASS"]*75+["FAIL"]*3+["NOT_SUPPORTED"]*2
counts=Counter(statuses)
assert len(statuses)==80
assert counts=={"PASS":75,"FAIL":3,"NOT_SUPPORTED":2}
assert counts["PASS"]/len(statuses)==0.9375
```

Tidak ada CTS binary dijalankan, dan model angka dibuat untuk mengajarkan ledger.

## MDE13.05 — Driver hang atau misrendering: safe debugging

Misrendering adalah output visual yang tidak sesuai hasil yang diharapkan; hang adalah tidak tercapainya progress yang wajar. Keduanya perlu reproduksi hati-hati. Jangan sengaja membuat GPU hang untuk melihat reset, menjalankan raw packet yang tidak dipahami, mematikan watchdog, atau mengganti firmware.

Untuk misrendering:

- Mulai dari shader/resource kecil dan known-answer output.
- Periksa Vulkan valid usage dan synchronization terlebih dahulu.
- Rekam format, layout, colorspace, command state dan shader binary hash.
- Jika aman, bandingkan software path atau driver lain untuk isolasi; perbedaan bukan langsung bukti salah satu driver bermasalah tanpa oracle.
- Pisahkan source shader, NIR lowering, backend compilation, command state, resource layout serta presentation.

Untuk hang/device lost: hentikan pekerjaan baru, catat log aplikasi/kernel yang dapat dibaca secara sah, waktu/gejala, revision dan device. Recovery sesuai mekanisme resmi driver/platform. Jangan mengulang workload yang membuat sistem tidak stabil tanpa izin dan environment terisolasi.

Pinned docs/envvars.rst mendokumentasikan beberapa RADV debug flags; gunakan hanya yang sesuai diagnosis, dukungan build dan perangkat. Debug dump/capture dapat memuat data shader/resource yang sensitif. Jangan mengunggah dump tanpa meninjau isi serta izin.

## MDE13.06 — Regression bisect

*Regression* berarti perilaku yang sebelumnya benar menjadi salah. *Bisect* berarti membelah ruang pencarian; git bisect memakai status known good dan bad untuk mempersempit kandidat commit.

Contoh urutan manual pada checkout sementara, bukan branch kerja utama:

```text
git bisect start
git bisect bad BAD_COMMIT
git bisect good GOOD_COMMIT
# Build and run exact safe reproducer, mark good/bad/skip.
git bisect reset
```

GOOD_COMMIT dan BAD_COMMIT harus diganti dengan SHA yang benar. Pastikan revision ordering sesuai ancestry dan reproducer stabil. Jangan menyebut build failure sebagai bug behavior kecuali itulah masalah yang sedang ditelusuri. Jika commit tidak dapat diuji, gunakan skip dan catat batas. Setelah kandidat ditemukan, verifikasi parent/candidate dan bila perlu revert/fix pada branch eksperimen.

<!-- python-test: mde13-bisect-model -->
```python
# Model monotonik: revision >= 11 bad, 0..17 range.
good,bad=0,17
checks=0
while bad-good>1:
    m=(good+bad)//2
    checks+=1
    if m>=11:
        bad=m
    else:
        good=m
assert (good,bad)==(10,11) and checks<=5
```

Model mengasumsikan satu perubahan monotonik. Actual history memiliki merge, multiple bugs/fixes dan flaky runs. Bisect output adalah kandidat causal evidence; baca patch dan konfirmasi dengan regression tests.

## MDE13.07 — Test matrix dan platform evidence

Matrix adalah susunan kondisi yang ingin diuji. Driver berbeda dalam GPU generation, compiler backend, feature flags, kernel, loader, WSI backend, optimization build dan resource limits. Matrix membantu membatasi klaim.

Contoh synthetic evidence table:

| Target | Workload | Status |
|---|---|---|
| CPU NIR unit test | dead value | PASS model |
| RADV hardware | shader readback | NOT RUN |
| Lavapipe | selected compute | NOT RUN |
| Wayland | acquire/present | NOT RUN |
| Vulkan CTS | mustpass | NOT RUN |

PASS model hanya berlaku pada toy algorithm. NOT RUN bukan SKIP dan bukan PASS. SKIP harus memiliki alasan; FAIL perlu log; blocked berarti dependency/environment belum tersedia. Catat exact revision, config, command, expected/actual result, timestamp, exit status, asset/shader hash serta siapa atau alat yang menjalankan.

Jika matrix memiliki 3 GPU × 2 kernel × 2 WSI × 2 build, kombinasi penuh 24. Tidak selalu perlu menguji semua kombinasi untuk setiap patch, tetapi pilih scope berdasarkan risiko serta kebijakan project dan nyatakan yang belum diuji. Hardware family yang tidak didukung tidak boleh dinyatakan tested.

<!-- python-test: mde13-matrix-model -->
```python
from itertools import product
matrix=list(product(("gpuA","gpuB","gpuC"),("k1","k2"),
                    ("x11","wayland"),("debug","release")))
assert len(matrix)==24
tested={matrix[0],matrix[7]}
assert len(tested)==2 and len(set(matrix)-tested)==22
```

Model matrix tidak memilih hardware atau melakukan test.

## MDE13.08 — Upstream patch/issue process, style dan tests

Patch adalah perubahan sumber yang terfokus. Upstream berarti repository utama proyek sumber. Mesa menggunakan GitLab merge requests; pinned docs/submittingpatches.rst menjelaskan persiapan patch, review dan testing, termasuk bisectability. Kebijakan dapat berubah: baca dokumentasi official terbaru sebelum berkontribusi.

Workflow belajar:

1. Cari issue/reproducer yang benar-benar dipahami.
2. Verifikasi apakah masalah tetap ada pada revision relevan.
3. Buat branch terpisah dari baseline yang dipilih.
4. Perbaiki penyebab terkecil, ikuti gaya lokal file, dan tambahkan regression test bila memungkinkan.
5. Pastikan commit coherent, pesan menjelaskan masalah dan alasan perbaikan, bukan hanya daftar file.
6. Jalankan test yang sesuai dan catat yang tidak dapat dijalankan.
7. Tinjau diff sendiri, kemudian siapkan MR dengan reproduksi, expected/actual, scope dan bukti.

Jika menggunakan bantuan AI, developer harus memeriksa dan memahami patch serta mematuhi kebijakan proyek yang berlaku, disclosure bila diwajibkan, dan licensing. Tidak ada issue, patch, MR, atau komunikasi ke maintainers yang dilakukan dalam naskah ini. Pengguna sendiri menilai kesiapan dan mengirim kontribusi bila terotorisasi.

## MDE13.09 — Review dan responsible release evidence

Review berarti pemeriksaan ulang oleh pembaca yang memahami konteks. Bukti release harus menjelaskan revision yang divalidasi, bukan menyamakan HEAD yang menambahkan dokumen dengan production revision yang diuji.

Template ledger engineering:

- Candidate implementation commit dan exact build/configuration.
- Test ID, command, tool/kernel/driver versions, target device, expected outcome.
- Actual outcome, result status, logs/hash yang tersedia, limitations.
- Reviewer, defect/reproduction, perbaikan, rerun dan perubahan coverage scope.
- Release decision berdasarkan gate yang dinyatakan, bukan hype angka.

Contoh: patch NIR mengubah dead-code elimination. Test unit CPU lulus; actual shader readback pada satu GPU belum dilakukan. Status unit gate PASS, GPU gate NOT RUN. Jangan mencatat "driver validated" secara universal. Jika perubahan hanya dokumentasi, jangan menaikkan hasil production verification tanpa alasan.

Perhatikan informasi sensitif pada logs/captures, termasuk file paths, shader komersial, scene assets dan identifiers. Bagikan artefak yang diperlukan dan sudah disetujui. Kebenaran, performa dan compatibility adalah klaim berbeda; masing-masing membutuhkan evidence yang berbeda.

<!-- python-test: mde13-release-gate-model -->
```python
gates={"source_audit":"PASS","unit_model":"PASS","gpu":"NOT RUN"}
def ready(required):
    return all(gates.get(k)=="PASS" for k in required)
assert ready(("source_audit","unit_model"))
assert not ready(("unit_model","gpu"))
assert not ready(("cts",))
```

**Penutup epistemologi.** Selesai membaca kurikulum tidak otomatis berarti menjadi maintainer Mesa. Kemampuan nyata dibangun dari membaca source, membuat reproducer, menguji patch, memahami feedback, dan memperbaiki kesalahan. Model yang lulus menunjukkan model berfungsi pada domain yang ditulis. Build, driver runtime, CTS dan upstream review memerlukan bukti tersendiri. Jangan merendahkan pencapaian belajar, tetapi jangan menggantikannya dengan sertifikat yang tidak pernah diperoleh.


## Latihan (45 soal)

1. Apa Meson?
2. Apa Ninja?
3. Kenapa pin SHA?
4. Apa staging?
5. Apakah berhasil build membuktikan driver dipakai?
6. Apa minimal reproducer?
7. Apa VK_DRIVER_FILES?
8. Apakah env variable membuktikan ICD terpilih?
9. Kenapa jangan ubah system-wide?
10. Apa log yang dicatat?
11. NIR unit test memeriksa apa?
12. Apakah nir_tests terdaftar gtest?
13. Apa fungsi nir_validate_shader?
14. Toy a→b output b, c dead: mana live?
15. Apakah DCE boleh menghapus semua instruction tanpa user?
16. CTS berarti apa?
17. Apa dEQP?
18. Apa mustpass?
19. 75 PASS dari80 selected?
20. Selected cases lulus berarti Khronos conformance?
21. Apa misrendering?
22. Apa langkah awal hang?
23. Boleh mematikan watchdog untuk eksperimen belajar?
24. Apa risiko capture?
25. Apakah cross-driver mismatch otomatis bukti salah satu bug?
26. Apa regression?
27. Apa git bisect?
28. Build failure saat mencari bug rendering: mark bad?
29. Model good10 bad11 berakhir?
30. Bisect kandidat berarti sebab terbukti?
31. Matrix 3×2×2×2 berapa?
32. 2 dari24 tested, sisanya?
33. NOT RUN sama dengan PASS?
34. Apa SKIP?
35. Satu hardware tested membuktikan semua?
36. Di mana Mesa MR menurut docs pinned?
37. Apa patch bisectable?
38. Apa isi pesan commit?
39. Bantuan AI menghapus kewajiban memahami patch?
40. Apakah naskah membuka MR?
41. Apa production SHA?
42. HEAD dokumentasi sama production evidence?
43. Unit PASS GPU NOT RUN, release GPU gate?
44. Kenapa log hash berguna?
45. Apa batas pencapaian domain ini?

## Evaluasi (10 soal)

1. Butuh build Mesa eksperimen tanpa ganti system driver. Rancang langkah.
2. App besar misrenders. Cara mengecilkan?
3. Model output c punya b→a dan c→b; d dead pure. Yang live?
4. 300 CTS selected:290 PASS,5 FAIL,5 NOT_SUPPORTED. Lapor?
5. GPU hang pada mesin kerja. Tindakan?
6. Good dan bad berbeda tetapi reproduksi flaky. Bisect aman?
7. 2 device ×3 kernel ×2 backend=berapa? 4 diuji?
8. Patch memperbaiki NIR dan mengubah 20 file unrelated. Saran review?
9. Production commit A diuji, commit B hanya ledger. Klaim baseline?
10. Unit tests PASS dan actual CTS tidak dijalankan, apa status kesiapan?

## Kunci latihan

1. Build configurator/generator.
2. Eksekutor build graph.
3. Reproduksi source tepat.
4. Menyiapkan artefak di lokasi terisolasi.
5. Tidak.
6. Kasus kecil yang tetap memperlihatkan gejala.
7. Environment variable loader untuk manifest driver tertentu.
8. Tidak, verifikasi identity.
9. Menghindari efek samping sistem lain.
10. Command, stdout/stderr, exit status dan environment relevan.
11. IR/pass dan invariant pada scope kasus.
12. Ya pada source pinned.
13. Memeriksa invariant shader IR yang dipersyaratkan.
14. a dan b.
15. Tidak jika memiliki efek yang perlu dipertahankan.
16. Conformance Test Suite.
17. Framework test graphics asal VK-GL-CTS.
18. Daftar caselist wajib sesuai suite/version.
19. 93,75% selected.
20. Tidak.
21. Output tidak sesuai oracle/kontrak.
22. Hentikan submit baru, kumpulkan bukti aman.
23. Tidak.
24. Dapat memuat aset dan data sensitif.
25. Tidak tanpa oracle.
26. Perilaku yang sebelumnya benar menjadi salah.
27. Mencari kandidat perubahan dengan good/bad.
28. Tidak otomatis; skip bila tidak dapat diuji.
29. Kandidat 11.
30. Belum; review patch dan uji konfirmasi.
31. 24.
32. 22 belum diuji.
33. Tidak.
34. Test sengaja dilewati dengan alasan tepat.
35. Tidak.
36. GitLab freedesktop.org Mesa.
37. Commit yang dapat diuji secara coherent saat ditelusuri.
38. Alasan masalah dan perubahan terfokus.
39. Tidak.
40. Tidak.
41. Revision implementasi yang benar-benar divalidasi.
42. Tidak otomatis.
43. Belum terpenuhi.
44. Memastikan provenance/integritas artefak.
45. Source-grounded learning + model; bukan build/runtime/conformance/upstream aktual.

## Kunci evaluasi

1. Checkout exact commit; konfigurasi Meson/Ninja di build directory terpisah, prefix staging, compile,test,install lokal, pilih manifest per-process dan verifikasi identity.
2. Pin oracle/gejala, kurangi shader/resource/workload satu per satu dan reproduksi setelah tiap perubahan.
3. a,b,c, d boleh dibuang hanya jika pure dan tak diperlukan.
4. 290/300 PASS=96,67%, 5 FAIL, 5 NOT_SUPPORTED; bukan conformance.
5. Hentikan workload, simpan bukti yang sah, jangan paksa hang/reset atau ubah watchdog; recovery sesuai sistem.
6. Tidak langsung; stabilkan reproducer, ulangi run atau skip sesuai aturan.
7. 12 kombinasi; 8 tidak diuji.
8. Pisah perbaikan terfokus dan test reproduksi dari refactor tak terkait; pertahankan commit coherent.
9. A revision validated; B menyimpan bukti, bukan production revision baru yang diuji.
10. Unit scope lulus, CTS NOT RUN; tidak boleh mengklaim conformance atau complete runtime validation.

## Kredit dan batas sumber

- K57 Mesa [official source tree 96cb43121031992b85767f9c1be8f3f48e22b1d2](https://gitlab.freedesktop.org/mesa/mesa/-/tree/96cb43121031992b85767f9c1be8f3f48e22b1d2), actual source transport mirror chaotic-cx/mesa-mirror: docs/meson.rst blob f2ba9e4772c6d35c7554abd26c6515793a4fc525 (build/install/prefix/DESTDIR/compiler configuration); meson.options 93a60e3047b91efb89394fddacacf927009f26d6 (vulkan-drivers, build-tests, build-radv-tests, build-aco-tests); docs/envvars.rst 068bd192bb268636afe2a2d53a36cba5da1e8a8b (VK_DRIVER_FILES, DRI_PRIME, MESA_VK_DEVICE_SELECT_DEBUG, RADV_DEBUG); src/compiler/nir/meson.build 1218a50144d969e4603632a2cdacd128d61445df (nir_tests, nir_algebraic_parser); src/compiler/nir/tests/dce_tests.cpp f54d6735938e3f752fcea5a7eec7e1a725282a95 (return_before_loop, jump_before_constant_if); docs/submittingpatches.rst 187ed200e08495009444f1e883011e8809aafcab (testing, bisectable patches, submitting GitLab MR); docs/ci/index.rst d0a46f4cf216fdac80d0001e2372769014cd2b39. Official docs moving [Mesa CI](https://docs.mesa3d.org/ci/index.html), [Submitting Patches](https://docs.mesa3d.org/submittingpatches.html).
- K60 [Khronos VK-GL-CTS vulkan-cts-1.4.4.0](https://github.com/KhronosGroup/VK-GL-CTS/tree/vulkan-cts-1.4.4.0), README.md blob 2d885cef1063ac415d591b17194b2fe3ffe6f1f4 (selected targets and conformance distinction), external/vulkancts/README.md 425182eee325b234419c489f41bd5cc4b279b5c1 (requirements, build, running CTS/mustpass flags), external/vulkancts/mustpass/main/vk-default.txt c2cd931f5e5c94c7aabd0e5c027a4c026b04a351 (sublist families). Tag read as explicit scope; no CTS run or certification.
- Semua model, kasus dan pertanyaan baru. Build commands dan diagnostics manual belum dijalankan. Tidak ada build Mesa, NIR test execution, dEQP/CTS campaign, driver/hardware test atau kontribusi upstream yang diklaim.
