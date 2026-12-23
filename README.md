# uts_pemrogramandasar_1a
pendidikan informatika
# Proyek Mini Aplikasi Sekuensial Python: Kasir & Pemecah Kembalian Cerdas (Araya Bakery)

Repositori ini berisi source code tugas Ujian Tengah Semester (UTS) mata kuliah Pemrograman Dasar. Program ini merupakan aplikasi kasir berbasis konsol (Command Line Interface) yang dibangun menggunakan konsep pemrograman sekuensial murni (Topik A–G) tanpa menggunakan percabangan (`if-else`), perulangan (`for`/`while`), maupun fungsi buatan sendiri (`def`).

## Identitas Mahasiswa
Nama Lengkap : Shofia Rahmi
NIM : 260305014
Program Studi : Pendidikan Informatika
Mata Kuliah : Pemrograman Dasar
Dosen Pengampu : Heri Kuswanto, M.Pd.

## Spesifikasi & Fitur Program
1. Identitas Kasir & Toko: Menampilkan nama toko (Araya Bakery) beserta nama dan NIM kasir di awal program.
2. Input Data Transaksi: Menerima masukan nama pembeli (`str`), harga (`float`) dan jumlah (`int`) untuk 2 produk (Birthday Cake dan Pastry), status keanggotaan (`ya`/`tidak`), serta nominal uang tunai (`float`).
3. Perhitungan Otomatis (Murni Operator):
   Menghitung total per produk, `Subtotal`, `PPN 11%`, dan `Total` pembayaran.
 Mengevaluasi kelayakan voucher belanja menggunakan ekspresi logika Boolean (`total >= 100000 and status_member`).
 Menghitung uang kembalian dan memecahnya ke dalam lembar pecahan Rp50.000, Rp20.000, Rp10.000, Rp5.000, Rp2.000, dan Rp1.000 menggunakan operator pembagian bulat (`//`) dan sisa bagi (`%`).
4. Output Terformat: Menampilkan struk ringkas di terminal menggunakan *f-string* dengan pemisah ribuan (`:,.0f`).

## Struktur File
* `uts_pi1a_260305014_ShofiaRahmi.py` — File utama kode sumber program Python.
* `README.md` — Dokumentasi identitas, deskripsi, dan panduan penggunaan program.

## Cara Menjalankan Program
1. Pastikan Python 3 sudah terpasang di perangkat Anda (cek dengan perintah `python --version`).
2. Unduh file `uts_pi1a_ShofiaRahmi.py` atau *clone* repositori ini:
   3. Buka folder proyek di Visual Studio Code atau terminal/Command Prompt.
4. Jalankan program dengan perintah berikut:
python uts_pi1a_ShofiaRahmi.py
5. Ikuti instruksi di layar dengan memasukkan nama pembeli, harga satuan, jumlah beli, status member (ya/tidak), dan uang tunai pembayaran.

Contoh Tampilan Eksekusi (Output Terminal)

========== Selamat Datang di ==========
            ~'Araya Bakery'~           
     Kasir: Shofia Rahmi (260305014)   
Nama Pembeli : Putri
Harga Birthday Cake (Rp) : 45000
Jumlah Birthday Cake: 3
Harga Pastry (Rp)        : 25000
Jumlah Pastry: 4
Member? (ya/tidak)       : ya
Uang Tunai (Rp)          : 300000

Subtotal: Rp235,000 | PPN 11%: Rp25,850 | Total: Rp260,850
Pembeli : Putri | Dapat Voucher: True
Kembalian : Rp39,150 -> 50rb: 0, 20rb: 1, 10rb: 1, 5rb: 1, 2rb: 2, 1rb: 0, sisa: Rp150
        Terima Kasih Telah Berbelanja
