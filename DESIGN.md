# Konsep 2FA bravoduck.tech

Reading this as: aplikasi web authenticator 2FA untuk pemakaian pribadi mas, dalam bahasa visual Saweria yang sama dengan proyek Temp Mail mas, dial ENERGY 2 / RHYTHM 2 / MOTION 2.

## Arah desain dan alasan tiap keputusan (R-31)

- Warna dasar krem #FFFEF9 dan tinta #141414: identitas Saweria dari design tokens Temp Mail yang sudah mas setujui, kontras tinta di atas krem dan semua pastel di atas 7:1.
- Kartu pastel bergiliran (biru #BDE6F2, kuning #FFDA5C, peach #F6D9AE, mint #A9E7C6, langit #AACFF3, hijau pucat #C7F0D4): membedakan satu akun dari akun lain saat memindai daftar dengan cepat, bukan dekorasi.
- Border 2.5px solid tinta, radius 12px, bayangan offset 6px 6px 0 tinta tanpa blur: ciri neo-brutalism Saweria, elevasi dibaca dari offset tegas.
- Tipografi: Nunito 800/900 untuk judul karena geometris bulat dan ramah, cocok dengan identitas Saweria dan beda dari sans generik. Space Mono untuk isi dan kode karena angka kode harus berjarak sama agar tidak bergeser saat berubah dan mudah dibaca per grup.
- Stiker aksen merah #B42318 di atas putih: merah stiker Saweria yang digelapkan agar lolos kontras AA untuk teks kecil.
- Tata letak satu kolom terpusat, lebar maks 1120px: tugas layar ini satu, yaitu menemukan kode dan menyalinnya. Bukan dasbor bersidebar.
- Marquee atas: pengumuman berjalan khas Saweria yang isinya fakta nyata aplikasi ini, yaitu kode dihitung lokal dan secret tidak dikirim ke server.
- Gerakan MOTION 2: marquee berjalan, kartu masuk berjenjang, lembar modal naik dari bawah di HP dan dialog tengah di layar besar, bilah hitung mundur bergerak linear mengikuti sisa waktu kode, tombol tenggelam saat ditekan. Semua gerakan berhenti pada prefers-reduced-motion.

## Responsif (wajib mas: mobile Android dan iOS, tablet, PC)

Empat state dari isi, bukan daftar perangkat:
- Di bawah 560px: satu kolom, hero bertumpuk, toolbar bertumpuk penuh, kode tetap besar, modal menjadi lembar bawah setinggi maks 92dvh.
- 560 sampai 899px: kartu akun dua kolom, hero membagi teks dan pengatur waktu, toolbar sebaris membungkus.
- 900 sampai 1199px: wadah 880px, kartu dua kolom lebih lega, hero horizontal.
- 1200px ke atas: wadah 1120px, kartu tiga kolom.

Aturan lain: target sentuh minimal 48px dengan jarak antar target, padding bawah aman env(safe-area-inset-bottom) untuk iPhone, tidak ada lebar tetap yang melewati viewport, tidak ada gulir horizontal, teks memakai clamp() agar mengalir antar lebar.

## Fungsi

- Kode TOTP dihitung di browser memakai Web Crypto (HMAC SHA-1, SHA-256, SHA-512), periode 30 atau 60 detik, 6 atau 8 digit.
- Secret hanya disimpan di localStorage browser ini. Tidak ada server, tidak ada akun, tidak ada sinkron, connect-src 'none' di CSP mengunci jaringan dari halaman.
- Tambah akun manual atau tempel tautan otpauth://, ubah, hapus dengan konfirmasi, cari akun, salin kode sekali ketuk, ekspor dan impor cadangan JSON dengan peringatan bahwa berkas ekspor berisi secret mentah.
- Satu akun Demo berlabel jelas DEMO memakai secret contoh umum JBSWY3DPEHPK3PXP agar mas bisa melihat cara kerja tanpa memasukkan secret asli dulu. Bisa dihapus.
- Keadaan kosong, galat isian, dan galat impor semuanya punya tampilan dan pesan sendiri.

## Batas jujur

Ini konsep yang berfungsi penuh di sisi klien, bukan pengganti aplikasi authenticator dengan brankas terenkripsi. localStorage tidak terenkripsi, jadi hanya pakai di perangkat pribadi mas. Tidak ada pemindaian QR kamera pada versi konsep ini, jalur masuknya adalah tempel tautan otpauth atau ketik secret.

## v2, konsep 2fa.live (permintaan mas 2026-11-05 09:40 WIB)

- Alur utama diganti mengikuti 2fa.live: kotak Secret Key besar di paling atas, tempel secret dan kode langsung muncul tanpa tombol kirim, satu secret per baris untuk banyak token sekaligus, salin sekali ketuk, hitung mundur per token, tanpa daftar.
- Kartu generator memakai kuning #FFDA5C sebagai titik fokus tunggal karena di sinilah tugas utama halaman terjadi. Akun tersimpan v1 turun menjadi bagian kedua di bawahnya.
- Token hasil generator TIDAK disimpan (beda dari akun tersimpan): hilang saat halaman ditutup atau dimuat ulang. Ini meniru sifat sekali pakai 2fa.live dan lebih aman.
- Yang SENGAJA tidak ditiru dari 2fa.live: menurut uji perbandingan Android Headlines (diakses 2026-11-05), 2fa.live mengirim secret ke endpoint server saat meminta kode dan halamannya padat iklan penjual akun. Versi ini tetap menghitung lokal dengan Web Crypto dan CSP tanpa jaringan, tanpa iklan. Konsep tampilannya diambil, kelemahan keamanannya tidak.
- Tiap token generator bisa disimpan ke Akun tersimpan lewat tombolnya, yang membuka formulir tambah akun dengan secret dan nama yang sudah terisi.

## v5, kamera QR opsional (permintaan mas 2026-11-05 09:52 WIB)

- Tombol Pindai QR di kartu generator membuka lembar pindai (bottom sheet di HP, dialog tengah di tablet dan PC, pola modal yang sama dengan formulir akun). Bingkai kuning di atas video menandai area arah QR, alas gelap tipis di luar bingkai membantu fokus visual.
- Pembaca QR memakai jsQR 1.4.0 (Apache-2.0, SHA-256 berkas bc40c8a15196236b2314db0856f72ca0b49980cd5413b8c852a7349f5fee0859 dari paket npm resmi via jsDelivr), dilayani dari domain sendiri di /jsqr.js dan hanya dimuat saat tombol pindai atau unggah ditekan. Alasan memilih jsQR daripada BarcodeDetector bawaan browser: BarcodeDetector tidak tersedia di Safari iOS, sedangkan jsQR murni JavaScript sehingga perilakunya sama di Android, iOS, tablet, dan PC.
- Kamera diminta dengan facingMode environment dulu, jatuh ke kamera apa pun bila ditolak. Izin ditolak, kamera tidak ada, atau browser tanpa getUserMedia semuanya jatuh ke jalur Unggah gambar QR dengan pesan yang jelas, bukan halaman mati. Permissions-Policy worker diganti camera=(self), CSP menambah script-src 'self', img-src blob:, dan media-src blob: untuk keperluan pindai saja. connect-src tetap terkunci.
- Hasil pindai otpauth atau secret murni masuk sebagai baris baru di kotak generator dan tokennya langsung dibuat. Tombol Simpan ke akun tersimpan yang sudah ada meneruskan sisanya. Kamera berhenti total (semua track stop) saat QR terbaca, dibatalkan, Escape ditekan, atau latar diketuk.
- Uji lokal sebelum deploy: jsQR di Node berhasil membaca QR uji berisi otpauth GitHub dengan secret contoh. Kamera perangkat keras tidak bisa diuji dari VM Nana, jadi uji terima kamera dilakukan mas di HP-nya, jalur unggah gambar diuji end-to-end di browser.

## v10, rebuild saklar bahasa (permintaan mas 2026-11-05 10:14 WIB)

Saklar ID/EN tidak lagi memakai pola pil hitam dengan segmen terang di dalamnya. Pola itu diganti segmented control profesional: rel putih dengan border tinta 2px dan bayangan offset kecil khas bahasa visual proyek, dua segmen sama lebar, label berhuruf kapital dengan letter-spacing tipis, dan segmen aktif memakai kuning generator sebagai penanda pilihan. Keadaan hover hanya muncul pada segmen yang tidak aktif. Ukuran luar dipertahankan setara chip status di header, dan perilaku fungsi tidak berubah: pilihan tersimpan, halaman langsung berganti bahasa, aria-pressed tetap menjadi sumber keadaan aktif.

## v11, latar halaman gaya Saweria (permintaan mas 2026-11-05 10:18 WIB)

Latar krem #FFFEF9 terbaca putih polos pada tangkapan layar mas, jadi latar halaman diganti perlakuan khas Saweria: dasar kuning hangat #FFEFB0, pola titik tinta sangat tipis (5 persen, raster 22px), dan tiga aksen cahaya pastel lembut yang mengambang tetap mengikuti bahasa kartu (biru di kiri atas, peach di kanan atas, mint di kanan bawah). Variabel --cream tidak diubah karena dipakai juga sebagai warna teks terang di atas tinta dan latar dialog. Kartu generator kuning #FFDA5C tetap lebih jenuh daripada latar sehingga hierarki fokus tidak berubah, dan teks tinta di atas latar baru tetap kontras tinggi.

## v12, popup tengah beranimasi, blur, dan kunci gulir (permintaan mas 2026-11-05 10:24 WIB)

Ketiga dialog (akun, hapus, pindai QR) tidak lagi memakai lembar bawah di layar kecil. Semua popup kini muncul dari tengah di semua ukuran layar: dialog membesar halus dari skala 0,94 sambil memudar masuk (0,28 detik, kurva cubic-bezier lembut), dan menutup dengan animasi kebalikannya (0,19 detik) yang dijalankan lewat kelas closing sebelum atribut hidden dipasang, termasuk untuk jalur Batal, tombol simpan/hapus, klik latar, dan Escape. Latar di belakang popup diburamkan backdrop-filter blur 6px plus saturasi ringan (dengan awalan -webkit- untuk Safari iOS) dan digelapkan 45 persen, ikut beranimasi masuk dan keluar. Selama popup terbuka halaman dikunci tidak bisa digulir dengan teknik position fixed pada body yang menyimpan posisi gulir dan memberi kompensasi lebar scrollbar, teknik yang juga bekerja di Safari iOS yang tidak mematuhi overflow hidden pada body; posisi gulir dipulihkan persis saat popup terakhir ditutup. Pengguna prefers-reduced-motion tetap dilayani aturan global yang memangkas animasi.

## v14, label tombol generator kosong di mobile (laporan mas 2026-11-05 17:47 WIB)

Tangkapan layar HP mas menunjukkan tiga tombol pertama generator tampil sebagai tombol putih kosong dan hanya tombol keempat yang berteks. Akar masalahnya kaskade CSS: aturan penukar label di blok media (<=899px) dan aturan grid dua kolom di blok media (<=559px) ditulis lebih awal di berkas dengan kekhususan yang sama dengan aturan dasar .gen-actions dan .lbl-short yang berada di bagian generator sesudahnya, sehingga aturan dasar yang muncul belakangan selalu menang. Akibatnya di mobile label panjang disembunyikan aturan media, label pendek tetap disembunyikan aturan dasar, dan wadah tombol kembali ke flex sehingga tombol melebar penuh bertumpuk. Perbaikannya menaikkan kekhususan aturan media (.gen-actions .lbl-long, .gen-actions .lbl-short, .generator .gen-actions) agar urutan berkas tidak lagi menentukan hasil. Pelajaran permanen untuk berkas ini: aturan media yang menyasar selektor dari bagian generator wajib memakai kekhususan lebih tinggi, karena bagian generator berada sesudah blok media.

## v15, fokus tinta dan keyboard mobile tidak menyembul (laporan mas 2026-11-05 17:51 WIB)

Dua perbaikan dari tangkapan layar popup di HP mas. Pertama, cincin fokus biru #2F6FED diganti warna tinta tema: variabel --focus kini #141414, sehingga keadaan fokus di semua kontrol tampil sebagai garis tinta yang menyatu dengan bahasa border proyek, bukan warna asing. Kedua, keyboard tidak lagi langsung muncul saat popup dibuka di perangkat sentuh: semua fokus otomatis (kolom pertama dialog, kolom layanan pada tambah/ubah/simpan-dari-generator, dan fokus kembali ke kotak secret setelah Bersihkan) dilewatkan helper focusIfDesktop yang hanya berjalan untuk penunjuk presisi (pointer: fine, mouse/trackpad). Di perangkat sentuh, fokus berpindah ke wadah dialog itu sendiri (tabindex -1, tanpa garis fokus) sehingga konteks aksesibilitas tetap berpindah tanpa memanggil keyboard; pengguna mengetuk kolomnya sendiri saat siap mengetik. Pola ini sama dengan yang pernah mas tetapkan di proyek Kopi Kenangan pada 2026-10-23.

## v16, judul dan deskripsi SEO tetap English (permintaan mas 2026-11-07 05:35 WIB)

Judul SEO diganti persis menjadi "2FA Auth - Two Factor Authenticator" dan meta description diganti ke English: "Generate 2FA codes computed entirely in your browser. Secrets are never sent to a server." Keduanya dikunci tetap English walau saklar bahasa ID/EN di dalam halaman diganti: nilai docTitle dan docDesc di kamus id maupun en kini sama-sama English, dan fungsi ganti bahasa menulis ulang title serta meta description dari kamus itu, jadi hasilnya tidak pernah kembali ke Bahasa Indonesia. Ditambah tag Open Graph (type website, url kanonis https://2fa.bravoduck.tech/, title dan description yang sama) dan Twitter card summary dengan title dan description yang sama, agar hasil bagikan tautan konsisten dengan hasil pencarian. Isi halaman selain metadata tidak berubah.

## v17, contoh nama layanan dan nama akun yang masuk akal (permintaan mas 2026-11-07 11:58 WIB)

Dari tangkapan layar dialog Tambah akun di HP mas: pasangan contoh lama (layanan GitHub, akun mas@contoh.com) tidak mengajar pengguna apa hubungan kedua kolom itu, dan domain contoh.com terasa abstrak. Contoh diganti menjadi pasangan yang saling menjelaskan: nama layanan "Contoh: Google" dan nama akun "Contoh: budi.santoso@gmail.com", yaitu alamat Gmail realistis yang memang merupakan akun pada layanan Google. Versi English memakai pasangan yang sama ("Example: Google", "Example: budi.santoso@gmail.com"). Diganti di tiga tempat sekaligus agar tidak ada permukaan yang tertinggal: placeholder statis HTML, kamus id, dan kamus en. Contoh secret Base32 tidak berubah.

## v18, notifikasi toast dibangun ulang (permintaan mas 2026-11-07 20:09 WIB)

Tangkapan layar HP mas menunjukkan toast galat QR tampil sebagai balok hitam polos bertulis rata tengah yang menumpuk menutupi batas kartu generator dan judul bagian berikutnya: sempit sehingga pesan panjang pecah lima baris lebih, tanpa ikon, tanpa beda sukses dan galat, dan hilang dalam 2,3 detik yang terlalu singkat untuk pesan sepanjang itu. Toast dibangun ulang mengikuti bahasa kartu proyek sendiri (alasan tiap keputusan: toast adalah permukaan proyek, jadi bahasanya harus bahasa proyek, bukan balok generik). Bentuknya kini bar notifikasi bawah: di layar kecil membentang dengan margin 16px, di layar 640px ke atas bar tengah selebar maksimal 560px. Permukaannya krem #FFFEF9 dengan border tinta 2,5px, radius 12px, dan bayangan offset 5px khas kartu. Di kiri ada chip ikon persegi 34px berborder tinta yang membedakan tipe lewat warna dan glif sekaligus (centang di atas mint untuk sukses, tanda seru di atas merah muda #FFD9D2 untuk galat, huruf i di atas biru langit untuk info), teksnya rata kiri agar pesan panjang terbaca sebagai paragraf pendek, dan ada tombol tutup × berlabel aksesibel di kanan (kunci kamus baru dismissToast di id dan en). Perilaku: toast tidak lagi saling menimpa, melainkan antre dan tampil bergantian; durasi tampil mengikuti kebutuhan baca (sukses/info mulai 2,8 detik, galat 4,6 detik, bertambah mengikuti panjang pesan, maks 7 detik); kursor yang melayang di atas toast menjeda hitung mundurnya; animasi masuk dan keluarnya geser naik dan memudar yang mengikuti aturan prefers-reduced-motion global. Semua pemanggil toast kini menyatakan tipenya secara eksplisit (14 titik). Logika antrean, tipe, durasi, jeda hover, dan tombol tutup diuji 15/15 lewat harness DOM stub sebelum deploy; kontras teks tinta di atas semua warna chip dan permukaan diuji lolos AA (11,34:1 sampai 18,24:1). Dials proyek tidak berubah: ENERGY 2 / RHYTHM 2 / MOTION 2, toast adalah satu-satunya elemen bergerak di luar marquee dan dialog.

## v19, badge Penting! di kartu Keamanan dan Privasi (permintaan mas 2026-11-15 15:10 WIB)

Mas meminta kartu Keamanan dan Privasi diberi badge "Penting!" (English: "Important!"), dan menegaskan konsepnya sama seperti badge DEMO. Karena itu badge ini tidak memakai gaya baru sama sekali: elemennya memakai kelas .sticker yang persis sama dengan stiker DEMO di kartu akun (latar putih, border merah 2px, teks merah, radius 6px, miring -2 derajat, menempel menimpa tepi kanan atas kartu). Satu-satunya penyesuaian teknis: kartu security kini position:relative agar stiker punya jangkar yang sama seperti kartu akun. Teks badge masuk kamus sebagai kunci secBadge ("Penting!" / "Important!") dan diganti lewat mekanisme data-i18n yang sama dengan teks lain, jadi badge selalu sepasang bahasa dengan judul kartunya. Alasan badge ini lolos uji tujuan: kartu ini memuat batas jujur yang wajib dibaca sebelum pengguna memercayakan secret-nya (penyimpanan lokal tidak terenkripsi, penghapusan data situs menghapus akun secara permanen), jadi penanda "baca ini" di kartunya adalah fungsi, bukan dekorasi.
