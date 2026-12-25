# Bab 4.1 A — Perubahan keadaan, efek dan kendali

Pada bab sebelumnya kita melihat bagaimana ekspresi menghasilkan nilai dan bagaimana pengikatan nama bekerja. Sekarang kita akan mengizinkan program mengubah keadaan yang digunakan oleh langkah berikutnya.

Tujuan kita adalah dapat memprediksi nilai, keadaan dan urutan kejadian dalam program kecil, lalu menjelaskan mengapa rancangan bahasa harus menentukan ketiganya.

## PLD04.01 — Store dan lokasi

### Tiga hal yang berbeda

*Store* berarti tempat penyimpanan. Dalam model semantik, store bukan harus berupa RAM fisik. Ia adalah fungsi parsial berhingga dari lokasi abstrak menuju nilai.

Tulis $\rho$ untuk environment, yakni pemetaan nama ke nilai, dan $\sigma$ untuk store.

```math
\rho:\mathrm{Name}\rightharpoonup\mathrm{Value},
\qquad
\sigma:\mathrm{Loc}\rightharpoonup\mathrm{Value}.
```

Simbol panah parsial menyatakan tidak semua nama atau lokasi harus memiliki pasangan.

Lokasi $\ell$ adalah identitas abstrak sel penyimpanan. Nilai referensi menunjuk lokasi, bukan otomatis isi sel. Kita dapat mempunyai $\rho(r)=\ell_0$ dan $\sigma(\ell_0)=5$.

Ekspresi `r` menghasilkan referensi. Ekspresi `read(r)` menghasilkan 5.

### Membawa keadaan ke langkah berikut

Dalam bahasa kecil kita, evaluasi yang normal memiliki bentuk:

```math
\langle e,\rho,\sigma\rangle\Downarrow(v,\sigma').
```

Dibaca: ekspresi $e$ pada environment dan store awal menghasilkan nilai $v$ serta store akhir $\sigma'$.

Operasi alokasi `new(7)` memilih lokasi segar $\ell$ yang belum terdapat di store, kemudian menghasilkan referensi $\ell$ dan memperluas store dengan pasangan $\ell\mapsto7$.

Lokasi segar bukan berarti nomor alamat tertentu seperti 100. Dua pilihan nomor yang berbeda tetapi mempertahankan identitas dan hubungan referensi bisa merepresentasikan keadaan abstrak yang sama.

Kita sengaja tidak menyediakan deallocation, pointer arithmetic atau konkurensi dalam model ini. Lokasi akan tetap valid selama eksekusi model.

## PLD04.02 — Mutasi dan pembaruan keadaan

*Mutation* berasal dari Latin *mutare*, mengubah. Mutasi dalam bab ini mengganti nilai pada lokasi yang sudah ada.

Misalkan store awal berisi $\ell_0\mapsto9$.

```text
r = reference(l0)
old = read(r)
write(r, 14)
new = read(r)
```

Nilai `old` adalah 9 dan `new` adalah 14. Nama `r` tetap terkait dengan lokasi yang sama.

Notasi pembaruan store:

```math
\sigma_1=\sigma[\ell_0\mapsto14].
```

Untuk lokasi lain, nilainya tidak berubah.

Perbedaan pengikatan ulang dan mutasi terlihat ketika seseorang masih memegang referensi lama. `r = new(14)` dapat mengganti ikatan r dalam bahasa yang mengizinkannya, tanpa mengubah isi sel sebelumnya. `write(r,14)` mengubah sel yang ditunjuk r.

### Mengapa substitusi tidak lagi cukup?

Dalam bahasa murni, mengganti suatu ekspresi dengan nilai yang dihasilkannya dapat sah di bawah syarat kesetaraan yang tepat.

Tetapi jika `next()` menaikkan penghitung dan mengembalikan nilai barunya, dua kemunculan `next()` tidak boleh serta-merta dihitung sekali saja.

Dari keadaan penghitung 0, `next() + next()` menghasilkan 1 + 2 = 3 pada evaluasi kiri-ke-kanan, dengan penghitung akhir 2. Menyimpan hasil pertama lalu menggunakannya dua kali menghasilkan 2 dan penghitung akhir 1. Program berubah.

## PLD04.03 — Aliasing dan identitas objek

Dua referensi adalah alias dalam model sel kita apabila keduanya menunjuk lokasi yang sama.

Misalkan `a` menunjuk $\ell_3$ dan `b` juga menunjuk $\ell_3$. Jika awalnya isi sel 20 dan kita menulis 31 melalui `b`, pembacaan melalui `a` juga menghasilkan 31.

Sebaliknya, apabila `a` dan `b` menunjuk dua lokasi berbeda dengan isi sama-sama 20, kesamaan nilai awal tidak berarti mutasi diteruskan dari satu sel ke yang lain.

| Bentuk | Makna |
|---|---|
| lokasi sama | alias |
| lokasi berbeda, isi sama | nilai sel kebetulan sama |
| lokasi berbeda, isi berbeda | dua sel berbeda dengan pembacaan berbeda |

Dalam bahasa dengan struktur objek, menyalin referensi bukan menyalin seluruh objek. Menyalin wadah luar juga belum menjamin bahwa seluruh subobjeknya terpisah.

### Enkapsulasi dan alias

*Encapsulation* berasal dari gagasan memasukkan sesuatu ke dalam kapsul. Suatu API dapat menyembunyikan lokasi internal dengan hanya menyediakan operasi baca dan mutasi terbatas.

Namun jika API mengembalikan referensi mentah ke sel internal, pemanggil bisa menyimpan alias. Menyembunyikan nama internal tidak otomatis menghapus jalur akses lainnya.

Kontrak yang lebih kuat harus menyatakan apakah pelanggan menerima nilai salinan, akses baca saja, atau referensi yang boleh mengubah keadaan.

## PLD04.04 — Efek dan urutan evaluasi

Efek adalah dampak komputasi yang relevan di luar nilai hasil sederhana. Mutasi, output, input, dan perpindahan kendali dapat menjadi efek.

Urutan evaluasi harus dibedakan dari prioritas operator. Prioritas menentukan struktur pohon ekspresi. Urutan evaluasi menentukan subekspresi yang dikerjakan terlebih dahulu.

### Contoh yang membedakan urutan

Tetapkan fungsi `take()` yang membaca isi penghitung, lalu menambahnya satu, kemudian mengembalikan isi lama.

Dari penghitung 2, `take() - take()` pada evaluasi kiri-ke-kanan menghasilkan $2-3=-1$. Store akhir berisi 4.

Pada aturan kanan-ke-kiri, operand kanan memperoleh 2 dan operand kiri memperoleh 3. Hasilnya $3-2=1$, store akhir tetap 4.

Kesamaan store akhir tidak membuktikan kesamaan hasil. Bahkan jika hasil sama, jejak output dapat berbeda.

Dalam model kiri-ke-kanan, evaluasi operasi biner menggunakan store keluaran kiri sebagai store masukan kanan:

```math
\frac{\langle e_1,\rho,\sigma_0\rangle\Downarrow(v_1,\sigma_1)
\qquad
\langle e_2,\rho,\sigma_1\rangle\Downarrow(v_2,\sigma_2)}
{\langle e_1+e_2,\rho,\sigma_0\rangle\Downarrow(v_1+v_2,\sigma_2)}.
```

Aturan itu berlaku untuk penyelesaian normal dengan operand bilangan. Kita akan menambahkan jalur exception terpisah.

Apabila subekspresi kiri menimbulkan exception, aturan normal tidak dapat diterapkan. Dalam model kita, bagian kanan tidak dievaluasi.

## PLD04.05 — Sequencing dan komposisi keadaan

*Sequence* berakar pada Latin *sequi*, mengikuti. Sequencing menyatakan satu tindakan mendahului tindakan lain.

Model kita mempunyai ekspresi `seq(a,b)`, yang pertama mengevaluasi a, mengabaikan nilai normalnya, lalu mengevaluasi b dalam store hasil a. Nilai akhir adalah hasil b.

```math
\frac{\langle a,\rho,\sigma\rangle\Downarrow(v_a,\sigma_1)
\qquad
\langle b,\rho,\sigma_1\rangle\Downarrow(v_b,\sigma_2)}
{\langle \mathrm{seq}(a,b),\rho,\sigma\rangle\Downarrow(v_b,\sigma_2)}.
```

Pada model ini, `write` menghasilkan nilai unit, yaitu satu nilai khusus sebagai tanda bahwa operasi tidak mengembalikan informasi selain penyelesaian normal. Ini bukan angka nol, referensi null, maupun exception.

Untuk tiga tindakan yang berakhir normal, `seq(seq(a,b),c)` dan `seq(a,seq(b,c))` membawa store melalui urutan a, b, c yang sama.

Pengelompokan ulang di atas berbeda dengan pertukaran urutan. `seq(write(r,3),write(r,4))` berakhir pada 4; pertukaran kedua write berakhir pada 3.

Pada model dengan exception yang merambat tanpa handler di dalam sequence, pengelompokan ulang juga mempertahankan prefiks tindakan sebelum kegagalan. Tambahan bahasa seperti blok cleanup atau handler terlokalisasi perlu dianalisis tersendiri.

## PLD04.06 — Exception, handler dan perambatan kendali

*Exception* berasal dari Latin *excipere*, mengambil keluar. Exception adalah bentuk perpindahan kendali yang melewati jalur hasil normal.

Kita perlu membedakan tiga keadaan:

- Evaluasi selesai dengan nilai biasa.
- Evaluasi berhenti secara exceptional dengan nilai kesalahan.
- Evaluasi tidak selesai, misalnya karena loop tanpa akhir.

Jangan menggunakan hasil kosong untuk menyamakan ketiganya.

Dalam model effectful kita, outcome exceptional ditulis:

```math
\langle e,\rho,\sigma\rangle\Downarrow\mathrm{Raise}(q,\sigma').
```

Store akhir mungkin berbeda dari store awal. Melempar exception bukan perintah rollback.

Contoh:

```text
try:
    write(r, 8)
    raise("invalid")
    write(r, 90)
catch q:
    read(r)
```

Dengan isi awal 2, handler memperoleh nilai 8. Penulisan terakhir tidak dijalankan. Penulisan pertama tetap berlaku.

Exception dicari oleh handler yang cocok dan aktif sesuai aturan bahasa; ia tidak selalu ditangkap oleh handler statis paling dekat dalam teks. Dalam model sederhana kita, handler menangkap semua token exception, dan exception yang muncul dalam handler dapat merambat keluar.

Nilai exception adalah data yang dibawa ke handler. Handler sendiri menentukan tindakan pemulihan yang dilakukan.

Penting pula membedakan cleanup (*finally*, misalnya) dari penangkapan exception dan transaksi. Cleanup mengerjakan tindakan tertentu pada jalan keluar yang ditetapkan. Transaksi mempunyai kontrak rollback atau commit tersendiri. Tidak semua efek eksternal dapat dibatalkan.

## PLD04.07 — Continuation dan perbedaannya dari exception

*Continuation* berasal dari kata *continue*, meneruskan. Ia mewakili bagian komputasi yang masih perlu dilakukan setelah suatu hasil antara tersedia.

Untuk ekspresi $3\times(7+4)$, ketika komputasi berada pada bagian dalam yang menghasilkan 11, sisa tugasnya mengalikan hasil tersebut dengan 3.

Sisa tugas itu dapat dimodelkan sebagai fungsi $k$:

```math
k(v)=3v.
```

Jika hasil pada bagian dalam adalah 11, maka $k(11)=33$.

### Continuation-passing style

Alih-alih selalu mengembalikan hasil kepada pemanggil, fungsi dapat menerima argumen tambahan k yang menentukan apa yang akan dilakukan terhadap hasil. Gaya ini dinamakan CPS (*continuation-passing style*).

Contoh ilustratif:

```text
double_cps(x, k):
    k(2*x)

double_cps(5, value => value + 7)
```

Hasil akhir 17. Fungsi meneruskan 10 ke komputasi yang menambah 7.

CPS secara eksplisit menyampaikan sisa komputasi. Ini tidak membuktikan bahwa sebuah bahasa host memiliki primitive yang dapat menangkap seluruh call stack.

Ada bahasa yang menyediakan continuation sebagai nilai yang bisa dipanggil kembali. Cakupan yang ditangkap, apakah satu kali atau berkali-kali, serta dampaknya terhadap cleanup semuanya bergantung pada kontrak bahasa.

Exception biasa melepaskan jalur normal dan memindahkan kendali ke handler. Ia tidak dengan sendirinya memungkinkan kelanjutan dari titik yang ditinggalkan.

Continuation juga tidak otomatis menyalin store. Memanggil kembali suatu continuation dapat melihat keadaan yang telah berubah bila store dibagi. Menyimpan kontrol dan menyimpan seluruh keadaan adalah dua kemampuan berbeda.

## PLD04.08 — Kontrak efek dan batas klaim kemurnian

Kontrak efek memberi informasi tentang tindakan yang mungkin dilakukan suatu komputasi. Kita dapat mendefinisikan label pendek:

- R: membaca store.
- W: memperbarui store.
- A: alokasi.
- E: perpindahan exceptional.
- O: output.

Untuk komposisi sequence, perkiraan konservatif himpunan efeknya dapat diambil sebagai gabungan:

```math
\mathrm{Eff}(\mathrm{seq}(a,b))
\subseteq\mathrm{Eff}(a)\cup\mathrm{Eff}(b).
```

Di sini kita mengasumsikan Eff adalah himpunan efek yang mungkin terjadi untuk komputasi pada keadaan legal. Jika a pasti melempar, efek b mungkin tidak terjadi. Gabungan tetap perkiraan atas yang sah, asalkan tidak ada label efek tambahan dari sequence itu sendiri.

Bukti efek juga perlu menyatakan lingkup pengamatan: apakah alokasi dapat diamati, apakah urutan log penting, dan apakah pembacaan mutable state diizinkan.

Fungsi yang hanya membaca store tidak otomatis referentially transparent. Pemanggilan dengan argumen sama dapat memberi nilai berbeda jika store berubah.

Fungsi yang tidak melakukan mutasi juga belum tentu berhenti atau bebas exception. Himpunan efek yang tidak mengandung W hanya membatasi mutasi dalam model yang didefinisikan.

### Model evaluator kecil

Pengujian berikut mengimplementasikan bagian inti model. Store berupa dictionary yang disalin saat ada perubahan. Referensi memiliki identitas nomor lokasi; bukan pointer mesin.

Exception memuat token dan store saat terjadi. Kita menggunakan exception host sebagai sarana implementasi hasil exceptional bahasa model, bukan menyatakan semua desain exception harus mengikuti Python.

<!-- python-test: pld04-store-exception-order -->
```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Ref:
    index: int

class Raised(Exception):
    def __init__(self, token, store):
        self.token = token
        self.store = store

UNIT = ("unit",)

def run(expr, env, store):
    tag, *args = expr
    if tag == "lit":
        return args[0], store
    if tag == "var":
        return env[args[0]], store
    if tag == "new":
        value, s = run(args[0], env, store)
        loc = Ref(len(s))
        assert loc not in s
        return loc, {**s, loc: value}
    if tag == "read":
        loc, s = run(args[0], env, store)
        return s[loc], s
    if tag == "write":
        loc, s = run(args[0], env, store)
        value, s = run(args[1], env, s)
        assert loc in s
        return UNIT, {**s, loc: value}
    if tag == "seq":
        _, s = run(args[0], env, store)
        return run(args[1], env, s)
    if tag == "sub":
        a, s = run(args[0], env, store)
        b, s = run(args[1], env, s)
        return a - b, s
    if tag == "take":
        loc = env[args[0]]
        n = store[loc]
        return n, {**store, loc: n + 1}
    if tag == "raise":
        raise Raised(args[0], store)
    if tag == "try":
        try:
            return run(args[0], env, store)
        except Raised as err:
            return run(args[1], {**env, "error": err.token}, err.store)
    raise ValueError("unknown syntax")

r, s0 = run(("new", ("lit", 2)), {}, {})
env = {"r": r, "alias": r}
result, s1 = run(("sub", ("take", "r"), ("take", "alias")), env, s0)
assert result == -1 and s1[r] == 4 and s0[r] == 2
program = ("try",
           ("seq", ("write", ("var", "r"), ("lit", 8)),
            ("seq", ("raise", "invalid"),
             ("write", ("var", "r"), ("lit", 90)))),
           ("read", ("var", "alias")))
assert run(program, env, s0) == (8, {r: 8})
other, s2 = run(("new", ("lit", 2)), env, s0)
assert other != r and len(s2) == 2
assert run(("try", ("raise", "note"), ("var", "error")), env, s2) == ("note", s2)

def double_cps(x, k):
    return k(2 * x)

assert double_cps(5, lambda v: v + 7) == 17
```

Kode ini hanya menerima AST yang valid secara struktur, dan tidak melakukan pemeriksaan tipe untuk seluruh input. Kesalahan dictionary atau assertion host bukan exception bahasa model. Pemisahan ini sengaja dibuat jelas; bab berikutnya memperkenalkan pembuktian jenis operasi melalui tipe.


## Latihan bertahap

Gunakan model sel, urutan kiri-ke-kanan dan exception di atas.

1. Apa perbedaan environment dan store?
2. Jika $\rho(x)=\ell$ dan $\sigma(\ell)=17$, apa hasil x?
3. Pada keadaan soal 2, apa hasil read(x)?
4. Apakah alokasi dua kali dengan isi 17 memberikan lokasi yang sama?
5. Apa arti lokasi segar?
6. Store mempunyai a:3 dan b:7. Tulis a menjadi 11; tentukan store akhir.
7. Apakah penulisan ke a mengubah b pada soal 6?
8. Jika nilai lama disalin dari a sebelum penulisan, apakah nilai salinan mengikuti perubahan?
9. Bedakan rebinding dan mutation.
10. Dari satu lokasi berisi 0, dua increment menghasilkan isi akhir berapa?
11. a dan b menunjuk sel sama berisi 6. Write melalui a menjadi 10; read b berapa?
12. a dan b menunjuk sel berbeda berisi 6. Write melalui a menjadi 10; read b berapa?
13. Apakah dua referensi yang menunjukkan isi sama harus merupakan alias?
14. Mengapa menyembunyikan nama bidang tidak cukup mencegah akses melalui alias?
15. Sebutkan cara API mengembalikan informasi tanpa memberi mutasi langsung terhadap sel.
16. take dari 9 mengembalikan nilai lama. Apa hasil pertama dan store baru?
17. Hitung take() - take() dari 9, kiri-ke-kanan.
18. Hitung ekspresi soal 17 pada urutan kanan-ke-kiri.
19. Apakah store akhir kedua urutan sama?
20. Sebutkan satu efek nonmutasi.
21. Hitung seq(write(r,12),read(r)) dari r berisi 4.
22. Hitung nilai dan store seq(write(r,3),write(r,9)).
23. Tukar kedua tindakan soal 22. Apa yang berubah?
24. Apakah unit sama dengan bilangan 0?
25. Mengapa pengelompokan ulang sequence normal sah dalam model ini?
26. Dari r berisi 2, eval seq(raise(q),write(r,5)). Apa outcome?
27. Dari keadaan sama, eval seq(write(r,5),raise(q)). Apa outcome?
28. Handler membaca r pada exception soal 27. Berapa hasil?
29. Apakah handler otomatis membatalkan write terdahulu?
30. Apa perbedaan exception dengan nonterminasi?
31. Tentukan continuation yang tersisa di $7+(2\times3)$ ketika bagian perkalian selesai.
32. Hitung k(11) untuk $k(v)=v-4$.
33. Fungsi triple_cps meneruskan 3x ke k. Hitung triple_cps(4, k) dengan $k(v)=v+1$.
34. Apakah CPS pada Python membuktikan Python dapat menangkap seluruh continuation?
35. Apakah exception biasa dapat dilanjutkan otomatis dari titik yang gagal?
36. Sebutkan label efek untuk membaca, memperbarui, dan alokasi.
37. Fungsi membuat output tanpa mutation store. Apakah ia pasti murni?
38. Mengapa fungsi pembaca mutable store dapat menghasilkan nilai berbeda pada argumen sama?
39. Jika a selalu raise, bolehkah gabungan efek seq(a,b) masih memuat W dari b dalam perkiraan konservatif?
40. Apakah tiadanya label W menjamin terminasi?

## Pembahasan latihan

1. Environment menghubungkan nama dengan nilai; store menghubungkan lokasi dengan nilai isi.
2. Referensi $\ell$.
3. 17.
4. Tidak. Setiap alokasi memilih lokasi baru.
5. Identitas lokasi yang belum ada dalam domain store saat itu.
6. a:11, b:7.
7. Tidak, keduanya lokasi berbeda.
8. Tidak. Salinan angka lama tetap 3.
9. Rebinding mengubah pasangan nama dan nilai; mutasi mengubah isi lokasi.
10. 2.
11. 10, karena keduanya menunjuk sel yang sama.
12. 6.
13. Tidak; kesamaan isi tidak membuktikan kesamaan lokasi.
14. Ada kemungkinan akses melalui nilai referensi lain yang mencapai lokasi tersebut.
15. Misalnya mengembalikan salinan bilangan atau menyediakan operasi pembacaan.
16. Hasil 9, store baru 10.
17. $9-10=-1$.
18. $10-9=1$.
19. Ya, nilainya 11 pada keduanya.
20. Output, input, atau perpindahan exceptional.
21. Hasil 12 dan isi r 12.
22. Nilai unit, isi r 9.
23. Nilai masih unit, isi r menjadi 3.
24. Tidak. Unit adalah satu nilai tersendiri.
25. Urutan aktual a, b, c sama; setiap store hasil tindakan menjadi masukan tindakan berikutnya.
26. Raise(q) dengan isi r tetap 2.
27. Raise(q) dengan isi r 5.
28. 5.
29. Tidak, rollback memerlukan kontrak terpisah.
30. Exception menghasilkan outcome exceptional yang dapat ditangani; nonterminasi tidak menghasilkan penyelesaian dalam model ini.
31. $k(v)=7+v$.
32. $11-4=7$.
33. $3(4)+1=13$.
34. Tidak. CPS eksplisit dapat ditulis memakai fungsi biasa tanpa primitive menangkap kontrol host.
35. Tidak. Handler merupakan jalur pengganti, bukan otomatis resume.
36. R, W, A berturut-turut.
37. Tidak. Output adalah efek yang dapat diamati.
38. Isi store yang dibaca dapat berubah di antara pemanggilan.
39. Ya. Itu perkiraan atas, bukan pernyataan W pasti terjadi.
40. Tidak; fungsi tak bermutasipun dapat tidak selesai.

## Evaluasi mandiri

Setiap soal 4 poin, target 32 dari 40.

1. Environment p dan q menunjuk sel 0; r menunjuk sel 1. Kedua sel awal berisi 5. Jalankan write(q,8), lalu read(p) dan read(r). Nyatakan store akhir dan alasan.
2. Bedakan dua skenario: mengganti nama p menjadi referensi baru berisi 11, dan menulis 11 ke sel lama. Pada awalnya q alias p. Jelaskan nilai read(q).
3. Fungsi step mengembalikan isi lama dan menambahnya 2. Dari penghitung 4 hitung step()-step() untuk kedua urutan evaluasi. Nyatakan store akhir.
4. Buat argumen mengapa mengganti kedua panggilan dalam soal 3 dengan satu hasil bersama melanggar kontrak.
5. Buktikan aturan seq(seq(a,b),c) setara dengan seq(a,seq(b,c)) bila semua tindakan selesai normal dan tidak ada mekanisme lain yang mengamati pengelompokan.
6. Dari r=10, jalankan try seq(write(r,15),seq(raise("bad"),write(r,18))) catch read(r). Tentukan nilai, store, dan tindakan yang dilewati.
7. Jika handler soal 6 justru raise("new"), apa outcome? Apakah penulisan sebelumnya dibatalkan?
8. Pada ekspresi $(8+6)\times 2$, modelkan continuation bagi hasil penjumlahan. Jelaskan mengapa menyimpan continuation tidak otomatis menyimpan snapshot store.
9. Buat kontrak efek konservatif untuk seq(write(r,6),read(r)), dan untuk seq(raise(q),read(r)). Bedakan efek yang mungkin dari pasti.
10. Sebuah API memberi pemanggil referensi internal yang mutable. Jelaskan bagaimana alias melanggar harapan bahwa hanya metode API boleh mengubah objek, dan usulkan dua rancangan berbeda.

## Pembahasan evaluasi

**1.** Mutasi q mengubah lokasi 0 menjadi 8. Karena p dan q alias, pembacaan p menghasilkan 8. Pembacaan r menghasilkan 5. Store akhir berisi 0:8 dan 1:5.

**2.** Pada rebinding, p menunjuk sel baru; q masih membaca isi lama. Pada mutasi, p dan q tetap menunjuk sel lama yang telah berisi 11; q membaca 11.

**3.** Kiri dahulu: hasil kiri 4, kanan 6, sel akhir 8. Selisih -2. Kanan dahulu: hasil kanan 4, kiri 6, sel akhir 8. Selisih 2.

**4.** Satu panggilan menghasilkan 4 dan isi akhir 6. Menggunakan nilai 4 dua kali menghasilkan 0, sedangkan dua panggilan menghasilkan -2 dan isi akhir 8 menurut urutan kiri-ke-kanan. Jadi baik hasil maupun store salah.

**5.** Definisikan store hasil a sebagai $\sigma_1$, hasil b dari $\sigma_1$ sebagai $\sigma_2$, dan hasil c dari $\sigma_2$ sebagai $(v_c,\sigma_3)$. Kedua pengelompokan menghasilkan urutan keadaan tersebut dan nilai akhir $v_c$. Tidak ada tindakan tambahan dalam definisi seq.

**6.** Write pertama dijalankan, isi menjadi 15. Raise meneruskan store itu ke handler; write kedua dilewati. Handler membaca 15, hasil normal 15 dan isi akhir tetap 15.

**7.** Outcome Raise("new") dengan isi r tetap 15. Handler tidak menangkap exception yang dilempar oleh dirinya sendiri pada aturan model; exception merambat keluar. Tidak ada rollback.

**8.** $k(v)=2v$ dan $k(14)=28$. Continuation menentukan sisa aktivitas. Jika aktivitas itu membaca sel mutable, nilainya dapat berasal dari store saat pemanggilan kembali. Snapshot memerlukan mekanisme lain.

**9.** Pertama: $\{W,R\}$, keduanya terjadi pada penyelesaian normal yang diberikan. Kedua: $\{E,R\}$ merupakan perkiraan konservatif berdasarkan gabungan label; pada evaluator yang didefinisikan, hanya E terjadi karena bagian kedua dilewati.

**10.** Referensi yang keluar menjadi jalur kedua ke sel internal. Pemanggil dapat mengubahnya tanpa memanggil metode yang memeriksa invariant. API bisa mengembalikan salinan nilai, atau menawarkan operasi baca dan mutasi terkontrol tanpa menyerahkan referensi mutable. Keduanya memiliki konsekuensi penggunaan yang harus didokumentasikan.

## Jejak sumber dan batas

- Shriram Krishnamurthi, [Programming Languages: Application and Interpretation, 3.2.5](https://www.plai.org/3/5/plai-v325.pdf), printed pp42–45 (evaluasi operand dan kondisi), 88–91 (state, private dan alias), 204–210 (pengendalian yang tersisa, CPS, continuation). Bagian yang disebut dibaca untuk konsep, bukan seluruh buku.
- Robert Nystrom, [Crafting Interpreters, Ch8 Statements and State](https://www.craftinginterpreters.com/statements-and-state.html), §8.1 awal pembedaan statement/ekspresi dan efek; [Ch10 Functions](https://www.craftinginterpreters.com/functions.html), §10.1 awal aplikasi. Model sel eksplisit dalam bab ini berbeda dari implementasi Lox.
- *Software Foundations, Programming Language Foundations*, [References](https://softwarefoundations.cis.upenn.edu/plf-current/References.html), bagian pembuka Definitions, Syntax, Types, dan Values. Sumber menyediakan model referensi mutable dengan store eksplisit; kontrak efek, aturan outcome exceptional dan contoh evaluator bab ini merupakan pengembangan pembelajaran orisinal.

Naskah membatasi model pada store sel berhingga tanpa deallocation, evaluasi sekuensial, dan handler sederhana. Tidak mengklaim implementasi capture continuation umum, transaksi atomik, effect handler algebraik, atau bukti sistem tipe lengkap bagi bahasa effectful. Pengujian kode hanya memeriksa kasus yang dinyatakan.
