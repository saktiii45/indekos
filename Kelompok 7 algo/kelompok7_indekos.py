import pandas as pd
import os

# =====================================================================
# BAGIAN 1: PENGATURAN DAN DATA AWAL
# =====================================================================


PEMISAH_CSV = ','

DAFTAR_TABEL = ['profil', 'kamar', 'reservasi', 'pembayaran', 'tata_tertib']

KOLOM_TABEL = {
    'profil': ['username', 'password', 'nama', 'no_hp', 'peran'],
    'kamar': ['kode', 'nomor', 'tipe', 'harga', 'status'],
    'reservasi': ['penghuni_id', 'kode_kamar', 'tgl_masuk', 'durasi_bulan', 'total_bayar', 'status'],
    'pembayaran': ['reservasi_id', 'nominal', 'tanggal', 'status'],
}

KOLOM_ANGKA_CSV = ['id', 'harga', 'durasi_bulan', 'total_bayar',
                   'nominal', 'reservasi_id', 'penghuni_id']

STATUS_RESERVASI = ['menunggu', 'aktif', 'selesai', 'batal']

DATA_AWAL_KOST = {
    'profil': [
        {'id': 1, 'username': 'admin', 'password': 'admin123',
         'nama': 'Administrator', 'no_hp': '-', 'peran': 'admin'}
    ],
    'kamar': [
        {'id': 1, 'kode': 'KMR001', 'nomor': 'A1', 'tipe': 'Standar', 'harga': 600000, 'status': 'tersedia'},
        {'id': 2, 'kode': 'KMR002', 'nomor': 'A2', 'tipe': 'Standar', 'harga': 600000, 'status': 'tersedia'},
        {'id': 3, 'kode': 'KMR003', 'nomor': 'B1', 'tipe': 'Deluxe', 'harga': 900000, 'status': 'tersedia'},
    ],
    'reservasi': [],
    'pembayaran': [],
    'tata_tertib': [
        'Jam malam pukul 22.00 WIB.',
        'Dilarang membawa tamu lawan jenis ke dalam kamar.',
        'Jaga kebersihan kamar dan area bersama.',
        'Pembayaran paling lambat tanggal 10 setiap bulan.',
        'Dilarang merokok di dalam kamar.',
        'Dilarang mengganggu kenyamanan penghuni lain.',
    ],
}


# =====================================================================
# BAGIAN 2: FILE CSV
# =====================================================================


# [FILE CSV]
def muat_data():
    data_hasil = {}

    for nama_tabel in DAFTAR_TABEL:
        nama_file_csv = 'kost_' + nama_tabel + '.csv'

        file_csv = open(nama_file_csv, 'a', encoding='utf-8')
        file_csv.close()

        file_csv = open(nama_file_csv, 'r', encoding='utf-8')
        isi_file = file_csv.read()
        file_csv.close()

        if isi_file == '':
            data_hasil[nama_tabel] = DATA_AWAL_KOST[nama_tabel]
        else:

            tabel_pandas = pd.read_csv(nama_file_csv, sep=PEMISAH_CSV,
                                       dtype=str, keep_default_na=False)

            if nama_tabel == 'tata_tertib':
                data_hasil[nama_tabel] = tabel_pandas['aturan'].tolist()
            else:
                for nama_kolom in KOLOM_ANGKA_CSV:
                    if nama_kolom in tabel_pandas.columns:
                        tabel_pandas[nama_kolom] = tabel_pandas[nama_kolom].astype(int)
                data_hasil[nama_tabel] = tabel_pandas.to_dict('records')

    return data_hasil


# [FILE CSV]
def simpan_data():
    for nama_tabel in DAFTAR_TABEL:
        nama_file_csv = 'kost_' + nama_tabel + '.csv'

        if nama_tabel == 'tata_tertib':
            tabel_pandas = pd.DataFrame({'aturan': data_kost[nama_tabel]})
        else:
            daftar_kolom = ['id'] + KOLOM_TABEL[nama_tabel]
            tabel_pandas = pd.DataFrame(data_kost[nama_tabel], columns=daftar_kolom)

        tabel_pandas.to_csv(nama_file_csv, sep=PEMISAH_CSV, index=False, encoding='utf-8')


data_kost = muat_data()
simpan_data()


# =====================================================================
# BAGIAN 3: ALAT BANTU UMUM
# =====================================================================


# [TAMPILAN]
def bersihkan_layar():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')


# [TAMPILAN]
def jeda():
    input('\n  Tekan Enter untuk lanjut...')


# [TAMPILAN]
def format_rupiah(angka):
    teks_angka = '{:,}'.format(angka)
    teks_angka = teks_angka.replace(',', '.')
    return 'Rp ' + teks_angka


# [INPUT]
def minta_teks(pertanyaan, nilai_lama=None):
    while True:
        isi_input = input('  ' + pertanyaan + ': ').strip()
        if PEMISAH_CSV in isi_input:
            print('  Tidak boleh memakai tanda koma (,).')
        elif isi_input == '' and nilai_lama is None:
            print('  Tidak boleh kosong.')
        elif isi_input == '':
            return nilai_lama
        else:
            return isi_input


# [INPUT]
def minta_angka(pertanyaan, nilai_lama=None):
    while True:
        isi_input = input('  ' + pertanyaan + ': ').strip()
        if isi_input == '' and nilai_lama is not None:
            return nilai_lama
        if not isi_input.isdigit():
            print('  Masukkan angka bulat positif.')
        elif int(isi_input) == 0:
            print('  Angka harus lebih dari 0.')
        else:
            return int(isi_input)


# [PENCARIAN & FILTER]
def buat_tabel(nama_tabel):
    return pd.DataFrame(data_kost[nama_tabel], columns=['id'] + KOLOM_TABEL[nama_tabel])


# [PENCARIAN & FILTER]
def cari_by_id(nama_tabel, id_dicari):
    for data_baris in data_kost[nama_tabel]:
        if data_baris['id'] == id_dicari:
            return data_baris
    return None


# [HITUNG & OTOMATIS]
def buat_id_baru(nama_tabel):
    tabel = buat_tabel(nama_tabel)
    if tabel.empty:
        return 1
    return int(tabel['id'].max()) + 1


# [TAMPILAN]
def lihat_data(nama_tabel, daftar_data):
    if len(daftar_data) == 0:
        print('  (data kosong)')
        return

    daftar_kolom_tampil = []
    for nama_kolom in ['id'] + KOLOM_TABEL[nama_tabel]:
        if nama_kolom != 'password':
            daftar_kolom_tampil.append(nama_kolom)

    tabel_pandas = pd.DataFrame(daftar_data, columns=daftar_kolom_tampil)
    print(tabel_pandas.to_string(index=False))


# [VALIDASI]
def boleh_dihapus(nama_tabel, data_baris, id_akun_login):
    if nama_tabel == 'profil':
        if data_baris['id'] == id_akun_login:
            print('  Tidak dapat menghapus akun yang sedang login.')
            return False
        for data_reservasi in data_kost['reservasi']:
            if data_reservasi['penghuni_id'] == data_baris['id']:
                print('  Penghuni ini masih punya data reservasi, tidak dapat dihapus.')
                return False

    if nama_tabel == 'kamar':
        for data_reservasi in data_kost['reservasi']:
            if data_reservasi['kode_kamar'] == data_baris['kode']:
                print('  Kamar ini masih punya data reservasi, tidak dapat dihapus.')
                return False

    if nama_tabel == 'reservasi':
        for data_pembayaran in data_kost['pembayaran']:
            if data_pembayaran['reservasi_id'] == data_baris['id'] and data_pembayaran['nominal'] > 0:
                print('  Reservasi ini sudah punya pembayaran, hapus pembayarannya dulu.')
                return False

    return True


# [HAPUS DATA]
def hapus_data(nama_tabel, id_akun_login, peran):
    id_dicari = minta_angka('ID yang dihapus')
    data_ditemukan = cari_by_id(nama_tabel, id_dicari)

    if data_ditemukan is not None and nama_tabel == 'profil':
        if data_ditemukan['peran'] != peran:
            data_ditemukan = None
    if data_ditemukan is None:
        print('  ID tidak ditemukan.')
        return

    if not boleh_dihapus(nama_tabel, data_ditemukan, id_akun_login):
        return

    jawaban_yakin = input('  Yakin hapus? (y/t): ').strip().lower()
    if jawaban_yakin != 'y':
        return

    daftar_baru = []
    for data_baris in data_kost[nama_tabel]:
        if data_baris['id'] != id_dicari:
            daftar_baru.append(data_baris)
    data_kost[nama_tabel] = daftar_baru

    if nama_tabel == 'reservasi':
        daftar_pembayaran_baru = []
        for data_pembayaran in data_kost['pembayaran']:
            if data_pembayaran['reservasi_id'] != id_dicari:
                daftar_pembayaran_baru.append(data_pembayaran)
        data_kost['pembayaran'] = daftar_pembayaran_baru
        perbarui_status_kamar()
    if nama_tabel == 'pembayaran':
        perbarui_status_pembayaran(data_ditemukan['reservasi_id'])
    simpan_data()
    print('  Data berhasil dihapus.')


# =====================================================================
# BAGIAN 4: PROFIL DAN LOGIN
# =====================================================================


# [PENCARIAN & FILTER]
def filter_profil(peran):
    tabel = buat_tabel('profil')
    return tabel[tabel['peran'] == peran].to_dict('records')


# [VALIDASI]
def username_dobel(username_cek, id_sendiri):
    tabel = buat_tabel('profil')
    return bool(((tabel['username'] == username_cek) & (tabel['id'] != id_sendiri)).any())


# [PENCARIAN & FILTER]
def cari_nama_penghuni(penghuni_id):
    data_profil = cari_by_id('profil', penghuni_id)
    if data_profil is None:
        return '-'
    return data_profil['nama']


# [TAMBAH DATA]
def tambah_profil(peran):
    data_baru = {'id': buat_id_baru('profil')}

    while True:
        username_baru = minta_teks('username')
        if username_dobel(username_baru, 0):
            print('  Username sudah dipakai.')
        else:
            break
    data_baru['username'] = username_baru
    data_baru['password'] = minta_teks('password')
    data_baru['nama'] = minta_teks('nama')

    if peran == 'penghuni':
        data_baru['no_hp'] = minta_teks('no_hp')
    else:
        data_baru['no_hp'] = '-'
    data_baru['peran'] = peran

    data_kost['profil'].append(data_baru)
    simpan_data()
    print('  Akun berhasil dibuat dengan ID ' + str(data_baru['id']) + '.')


# [UBAH DATA]
def ubah_profil_oleh_admin(peran):
    id_dicari = minta_angka('ID yang diubah')
    data_ditemukan = cari_by_id('profil', id_dicari)
    if data_ditemukan is None or data_ditemukan['peran'] != peran:
        print('  ID tidak ditemukan.')
        return

    print('  (Tekan Enter jika tidak ingin mengubah)')
    while True:
        username_baru = minta_teks('username [' + data_ditemukan['username'] + ']',
                                   data_ditemukan['username'])
        if username_dobel(username_baru, id_dicari):
            print('  Username sudah dipakai.')
        else:
            break
    password_baru = minta_teks('password [(disembunyikan)]', data_ditemukan['password'])
    nama_baru = minta_teks('nama [' + data_ditemukan['nama'] + ']', data_ditemukan['nama'])
    no_hp_baru = data_ditemukan['no_hp']
    if peran == 'penghuni':
        no_hp_baru = minta_teks('no_hp [' + data_ditemukan['no_hp'] + ']', data_ditemukan['no_hp'])

    data_ditemukan['username'] = username_baru
    data_ditemukan['password'] = password_baru
    data_ditemukan['nama'] = nama_baru
    data_ditemukan['no_hp'] = no_hp_baru
    simpan_data()
    print('  Data berhasil diubah.')


# [UBAH DATA]
def ubah_profil_sendiri(akun_login):
    print('\n=== UBAH PROFIL ===')
    print('  Username : ' + akun_login['username'])
    print('  Nama     : ' + akun_login['nama'])

    password_input = input('  Masukkan password untuk konfirmasi: ').strip()
    if password_input != akun_login['password']:
        print('  Password salah. Profil tidak diubah.')
        return

    print('  (Tekan Enter jika tidak ingin mengubah)')
    while True:
        username_baru = minta_teks('username baru [' + akun_login['username'] + ']',
                                   akun_login['username'])
        if username_dobel(username_baru, akun_login['id']):
            print('  Username sudah dipakai.')
        else:
            break
    nama_baru = minta_teks('nama baru [' + akun_login['nama'] + ']', akun_login['nama'])
    password_baru = minta_teks('password baru [(disembunyikan)]', akun_login['password'])

    akun_login['username'] = username_baru
    akun_login['nama'] = nama_baru
    akun_login['password'] = password_baru
    simpan_data()
    print('  Profil berhasil diubah.')
    print('  Gunakan username dan password terbaru saat login berikutnya.')


# [MENU & LOGIN]
def login():
    username_input = minta_teks('Username')
    password_input = minta_teks('Password')

    for data_akun in data_kost['profil']:
        if data_akun['username'] == username_input and data_akun['password'] == password_input:
            print('Login berhasil. Selamat datang, ' + data_akun['nama'] + '!')
            return data_akun, data_akun['peran']

    print('Username atau password salah.')
    return None, ''


# [TAMBAH DATA]
def register():
    print('\n=== REGISTER PENGHUNI ===')
    tambah_profil('penghuni')
    print('  Silakan login.')


# =====================================================================
# BAGIAN 5: KAMAR
# =====================================================================


# [PENCARIAN & FILTER]
def cari_kamar_by_kode(kode_kamar):
    for data_kamar in data_kost['kamar']:
        if data_kamar['kode'] == kode_kamar:
            return data_kamar
    return None


# [VALIDASI]
def nomor_kamar_dobel(nomor_cek, id_sendiri):
    tabel = buat_tabel('kamar')
    return bool(((tabel['nomor'] == nomor_cek) & (tabel['id'] != id_sendiri)).any())


# [HITUNG & OTOMATIS]
def buat_kode_kamar():
    angka_terbesar = 0
    for data_kamar in data_kost['kamar']:
        angka_kode = int(data_kamar['kode'][3:])
        if angka_kode > angka_terbesar:
            angka_terbesar = angka_kode
    angka_baru = angka_terbesar + 1
    return 'KMR' + str(angka_baru).zfill(3)


# [HITUNG & OTOMATIS]
def perbarui_status_kamar():
    for data_kamar in data_kost['kamar']:
        data_kamar['status'] = 'tersedia'

    for data_reservasi in data_kost['reservasi']:
        if data_reservasi['status'] == 'menunggu' or data_reservasi['status'] == 'aktif':
            data_kamar = cari_kamar_by_kode(data_reservasi['kode_kamar'])
            if data_kamar is not None:
                data_kamar['status'] = 'terisi'


# [TAMBAH DATA]
def tambah_kamar():
    data_baru = {'id': buat_id_baru('kamar')}

    while True:
        nomor_baru = minta_teks('nomor kamar').upper()
        if nomor_kamar_dobel(nomor_baru, 0):
            print('  Nomor kamar sudah ada, pakai nomor lain.')
        else:
            break

    data_baru['kode'] = buat_kode_kamar()
    data_baru['nomor'] = nomor_baru
    data_baru['tipe'] = minta_teks('tipe')
    data_baru['harga'] = minta_angka('harga per bulan')
    data_baru['status'] = 'tersedia'

    data_kost['kamar'].append(data_baru)
    simpan_data()
    print('  Kamar berhasil ditambahkan dengan kode ' + data_baru['kode'] + '.')


# [UBAH DATA]
def ubah_kamar():
    id_dicari = minta_angka('ID yang diubah')
    data_ditemukan = cari_by_id('kamar', id_dicari)
    if data_ditemukan is None:
        print('  ID tidak ditemukan.')
        return

    print('  Kode kamar : ' + data_ditemukan['kode'] + ' (tidak dapat diubah)')
    print('  (Tekan Enter jika tidak ingin mengubah)')
    while True:
        nomor_baru = minta_teks('nomor [' + data_ditemukan['nomor'] + ']',
                                data_ditemukan['nomor']).upper()
        if nomor_kamar_dobel(nomor_baru, id_dicari):
            print('  Nomor kamar sudah ada, pakai nomor lain.')
        else:
            break
    tipe_baru = minta_teks('tipe [' + data_ditemukan['tipe'] + ']', data_ditemukan['tipe'])
    harga_baru = minta_angka('harga [' + str(data_ditemukan['harga']) + ']', data_ditemukan['harga'])

    data_ditemukan['nomor'] = nomor_baru
    data_ditemukan['tipe'] = tipe_baru
    data_ditemukan['harga'] = harga_baru
    simpan_data()
    print('  Data berhasil diubah.')


# =====================================================================
# BAGIAN 6: RESERVASI
# =====================================================================


# [INPUT]
def minta_status_reservasi(nilai_lama):
    while True:
        isi_input = input('  status (menunggu/aktif/selesai/batal) [' + nilai_lama + ']: ').strip().lower()
        if isi_input == '':
            return nilai_lama
        if isi_input in STATUS_RESERVASI:
            return isi_input
        print('  Status tidak valid.')


# [HITUNG & OTOMATIS]
def hitung_total_bayar(kode_kamar, durasi_bulan):
    data_kamar = cari_kamar_by_kode(kode_kamar)
    if data_kamar is None:
        return 0
    return data_kamar['harga'] * durasi_bulan


# [VALIDASI]
def cek_reservasi(data_cek, id_sendiri):
    data_profil = cari_by_id('profil', data_cek['penghuni_id'])
    if data_profil is None or data_profil['peran'] != 'penghuni':
        print('  ID penghuni tidak ditemukan.')
        return False

    if cari_kamar_by_kode(data_cek['kode_kamar']) is None:
        print('  Kode kamar tidak ditemukan.')
        return False

    if data_cek['status'] == 'menunggu' or data_cek['status'] == 'aktif':
        for reservasi_lain in data_kost['reservasi']:
            bukan_diri_sendiri = (reservasi_lain['id'] != id_sendiri)
            kamar_sama = (reservasi_lain['kode_kamar'] == data_cek['kode_kamar'])
            if bukan_diri_sendiri and kamar_sama:
                if reservasi_lain['status'] == 'menunggu' or reservasi_lain['status'] == 'aktif':
                    print('  Kamar sudah dipesan/ditempati.')
                    return False

    if data_cek['total_bayar'] < hitung_sudah_dibayar(id_sendiri):
        print('  Total bayar baru lebih kecil dari pembayaran yang sudah masuk.')
        return False

    return True


# [TAMPILAN]
def tampilkan_detail_reservasi(data_reservasi):
    data_kamar = cari_kamar_by_kode(data_reservasi['kode_kamar'])
    sudah_dibayar = hitung_sudah_dibayar(data_reservasi['id'])
    sisa_tagihan = data_reservasi['total_bayar'] - sudah_dibayar

    print('\n=== DETAIL RESERVASI ===')
    print('  ID reservasi    : ' + str(data_reservasi['id']))
    print('  Penghuni        : ' + cari_nama_penghuni(data_reservasi['penghuni_id'])
          + ' (ID ' + str(data_reservasi['penghuni_id']) + ')')
    print('  Kode kamar      : ' + data_reservasi['kode_kamar'])
    print('  Nomor kamar     : ' + data_kamar['nomor'])
    print('  Tipe kamar      : ' + data_kamar['tipe'])
    print('  Tanggal masuk   : ' + data_reservasi['tgl_masuk'])
    print('  Durasi          : ' + str(data_reservasi['durasi_bulan']) + ' bulan')
    print('  Harga per bulan : ' + format_rupiah(data_kamar['harga']))
    print('  Total bayar     : ' + format_rupiah(data_reservasi['total_bayar']))
    print('  Sudah dibayar   : ' + format_rupiah(sudah_dibayar))
    print('  Sisa tagihan    : ' + format_rupiah(sisa_tagihan))
    print('  Status          : ' + data_reservasi['status'])


# [TAMBAH DATA]
def tambah_reservasi_admin():
    print('Daftar penghuni:')
    lihat_data('profil', filter_profil('penghuni'))
    print('Daftar kamar:')
    lihat_data('kamar', data_kost['kamar'])

    data_baru = {'id': buat_id_baru('reservasi')}
    data_baru['penghuni_id'] = minta_angka('ID penghuni')
    data_baru['kode_kamar'] = minta_teks('kode kamar (contoh KMR001)').upper()
    data_baru['tgl_masuk'] = minta_teks('tgl_masuk (DD-MM-YYYY)')
    data_baru['durasi_bulan'] = minta_angka('durasi_bulan')
    data_baru['status'] = minta_status_reservasi('menunggu')
    data_baru['total_bayar'] = hitung_total_bayar(data_baru['kode_kamar'], data_baru['durasi_bulan'])

    if not cek_reservasi(data_baru, 0):
        return
    data_kost['reservasi'].append(data_baru)
    buat_tagihan_awal(data_baru)
    perbarui_status_kamar()
    simpan_data()
    print('  Reservasi berhasil ditambahkan.')
    tampilkan_detail_reservasi(data_baru)


# [UBAH DATA]
def ubah_reservasi_admin():
    id_dicari = minta_angka('ID yang diubah')
    data_ditemukan = cari_by_id('reservasi', id_dicari)
    if data_ditemukan is None:
        print('  ID tidak ditemukan.')
        return

    print('  (Tekan Enter jika tidak ingin mengubah)')
    data_sementara = {}
    data_sementara['penghuni_id'] = minta_angka('penghuni_id [' + str(data_ditemukan['penghuni_id']) + ']',
                                                data_ditemukan['penghuni_id'])
    data_sementara['kode_kamar'] = minta_teks('kode_kamar [' + data_ditemukan['kode_kamar'] + ']',
                                              data_ditemukan['kode_kamar']).upper()
    data_sementara['tgl_masuk'] = minta_teks('tgl_masuk [' + data_ditemukan['tgl_masuk'] + ']',
                                             data_ditemukan['tgl_masuk'])
    data_sementara['durasi_bulan'] = minta_angka('durasi_bulan [' + str(data_ditemukan['durasi_bulan']) + ']',
                                                 data_ditemukan['durasi_bulan'])
    data_sementara['status'] = minta_status_reservasi(data_ditemukan['status'])
    data_sementara['total_bayar'] = hitung_total_bayar(data_sementara['kode_kamar'],
                                                       data_sementara['durasi_bulan'])

    if not cek_reservasi(data_sementara, id_dicari):
        return
    for nama_kolom in data_sementara:
        data_ditemukan[nama_kolom] = data_sementara[nama_kolom]
    perbarui_status_kamar()
    perbarui_status_pembayaran(id_dicari)
    simpan_data()
    print('  Reservasi berhasil diubah.')
    tampilkan_detail_reservasi(data_ditemukan)


# [TAMBAH DATA]
def buat_reservasi_penghuni(akun_login):
    print('Kamar tersedia:')
    tabel = buat_tabel('kamar')
    tabel = tabel[tabel['status'] == 'tersedia'].sort_values('harga')
    daftar_kamar_kosong = tabel.to_dict('records')
    lihat_data('kamar', daftar_kamar_kosong)

    data_baru = {
        'id': buat_id_baru('reservasi'),
        'penghuni_id': akun_login['id'],
        'status': 'menunggu',
    }

    data_baru['kode_kamar'] = minta_teks('kode kamar (contoh KMR001)').upper()
    data_baru['tgl_masuk'] = minta_teks('tgl_masuk (DD-MM-YYYY)')
    data_baru['durasi_bulan'] = minta_angka('durasi_bulan')
    data_baru['total_bayar'] = hitung_total_bayar(data_baru['kode_kamar'], data_baru['durasi_bulan'])

    if not cek_reservasi(data_baru, 0):
        return
    data_kost['reservasi'].append(data_baru)
    buat_tagihan_awal(data_baru)
    perbarui_status_kamar()
    simpan_data()
    print('  Reservasi dibuat, menunggu konfirmasi admin.')
    tampilkan_detail_reservasi(data_baru)


# [PENCARIAN & FILTER]
def cari_reservasi_milik(akun_login, id_dicari):
    data_ditemukan = cari_by_id('reservasi', id_dicari)
    if data_ditemukan is None:
        return None
    if data_ditemukan['penghuni_id'] != akun_login['id']:
        return None
    return data_ditemukan


# [UBAH DATA]
def ubah_reservasi_penghuni(akun_login):
    id_dicari = minta_angka('ID reservasi yang diubah')
    data_ditemukan = cari_reservasi_milik(akun_login, id_dicari)
    if data_ditemukan is None:
        print('  Reservasi tidak ditemukan.')
        return

    if data_ditemukan['status'] != 'menunggu':
        print('  Hanya reservasi berstatus menunggu yang dapat diubah.')
        return

    print('  (Tekan Enter jika tidak ingin mengubah)')
    data_sementara = {'penghuni_id': data_ditemukan['penghuni_id'], 'status': data_ditemukan['status']}
    data_sementara['kode_kamar'] = minta_teks('kode_kamar [' + data_ditemukan['kode_kamar'] + ']',
                                              data_ditemukan['kode_kamar']).upper()
    data_sementara['tgl_masuk'] = minta_teks('tgl_masuk [' + data_ditemukan['tgl_masuk'] + ']',
                                             data_ditemukan['tgl_masuk'])
    data_sementara['durasi_bulan'] = minta_angka('durasi_bulan [' + str(data_ditemukan['durasi_bulan']) + ']',
                                                 data_ditemukan['durasi_bulan'])
    data_sementara['total_bayar'] = hitung_total_bayar(data_sementara['kode_kamar'],
                                                       data_sementara['durasi_bulan'])
    if not cek_reservasi(data_sementara, id_dicari):
        return
    for nama_kolom in data_sementara:
        data_ditemukan[nama_kolom] = data_sementara[nama_kolom]
    perbarui_status_kamar()
    perbarui_status_pembayaran(id_dicari)
    simpan_data()
    print('  Reservasi diubah.')
    tampilkan_detail_reservasi(data_ditemukan)


# =====================================================================
# BAGIAN 7: PEMBAYARAN
# =====================================================================


# [HITUNG & OTOMATIS]
def hitung_sudah_dibayar(reservasi_id):
    tabel = buat_tabel('pembayaran')
    return int(tabel.loc[tabel['reservasi_id'] == reservasi_id, 'nominal'].sum())


# [HITUNG & OTOMATIS]
def perbarui_status_pembayaran(reservasi_id):
    data_reservasi = cari_by_id('reservasi', reservasi_id)
    if data_reservasi is None:
        return

    jumlah_terkumpul = 0
    for data_pembayaran in data_kost['pembayaran']:
        if data_pembayaran['reservasi_id'] == reservasi_id:
            jumlah_terkumpul = jumlah_terkumpul + data_pembayaran['nominal']
            if data_pembayaran['nominal'] == 0:
                data_pembayaran['status'] = 'belum bayar'
            elif jumlah_terkumpul >= data_reservasi['total_bayar']:
                data_pembayaran['status'] = 'lunas'
            else:
                data_pembayaran['status'] = 'cicilan'


# [HITUNG & OTOMATIS]
def buat_tagihan_awal(data_reservasi):
    if data_reservasi['status'] != 'menunggu':
        return
    data_tagihan = {
        'id': buat_id_baru('pembayaran'),
        'reservasi_id': data_reservasi['id'],
        'nominal': 0,
        'tanggal': '-',
        'status': 'belum bayar',
    }
    data_kost['pembayaran'].append(data_tagihan)


# [TAMBAH DATA]
def tambah_pembayaran():
    id_reservasi = minta_angka('ID reservasi')
    data_reservasi = cari_by_id('reservasi', id_reservasi)
    if data_reservasi is None:
        print('  ID reservasi tidak ditemukan.')
        return
    if data_reservasi['status'] == 'batal':
        print('  Reservasi ini sudah dibatalkan.')
        return

    sudah_dibayar = hitung_sudah_dibayar(id_reservasi)
    sisa_tagihan = data_reservasi['total_bayar'] - sudah_dibayar
    print('  Total bayar   : ' + format_rupiah(data_reservasi['total_bayar']))
    print('  Sudah dibayar : ' + format_rupiah(sudah_dibayar))
    print('  Sisa tagihan  : ' + format_rupiah(sisa_tagihan))
    if sisa_tagihan == 0:
        print('  Reservasi ini sudah lunas.')
        return

    nominal_baru = minta_angka('nominal')
    if nominal_baru > sisa_tagihan:
        print('  Nominal melebihi sisa tagihan.')
        return
    tanggal_baru = minta_teks('tanggal (DD-MM-YYYY)')
    data_tagihan = None
    for data_pembayaran in data_kost['pembayaran']:
        if data_pembayaran['reservasi_id'] == id_reservasi and data_pembayaran['nominal'] == 0:
            data_tagihan = data_pembayaran

    if data_tagihan is None:
        data_tagihan = {'id': buat_id_baru('pembayaran'), 'reservasi_id': id_reservasi,
                        'nominal': nominal_baru, 'tanggal': tanggal_baru, 'status': 'cicilan'}
        data_kost['pembayaran'].append(data_tagihan)
    else:
        data_tagihan['nominal'] = nominal_baru
        data_tagihan['tanggal'] = tanggal_baru

    perbarui_status_pembayaran(id_reservasi)
    simpan_data()
    print('  Pembayaran berhasil ditambahkan, status: ' + data_tagihan['status'] + '.')
    print('  Sisa tagihan sekarang: ' + format_rupiah(sisa_tagihan - nominal_baru))


# [UBAH DATA]
def ubah_pembayaran():
    id_dicari = minta_angka('ID yang diubah')
    data_ditemukan = cari_by_id('pembayaran', id_dicari)
    if data_ditemukan is None:
        print('  ID tidak ditemukan.')
        return

    data_reservasi = cari_by_id('reservasi', data_ditemukan['reservasi_id'])
    batas_nominal = data_reservasi['total_bayar'] - (hitung_sudah_dibayar(data_reservasi['id'])
                                                     - data_ditemukan['nominal'])

    print('  ID reservasi : ' + str(data_ditemukan['reservasi_id']) + ' (tidak dapat diubah)')
    print('  Nominal maksimal: ' + format_rupiah(batas_nominal))
    print('  (Tekan Enter jika tidak ingin mengubah)')
    nominal_baru = minta_angka('nominal [' + str(data_ditemukan['nominal']) + ']', data_ditemukan['nominal'])
    if nominal_baru > batas_nominal:
        print('  Nominal melebihi sisa tagihan.')
        return
    tanggal_baru = minta_teks('tanggal [' + data_ditemukan['tanggal'] + ']', data_ditemukan['tanggal'])

    data_ditemukan['nominal'] = nominal_baru
    data_ditemukan['tanggal'] = tanggal_baru
    perbarui_status_pembayaran(data_ditemukan['reservasi_id'])
    simpan_data()
    print('  Data berhasil diubah.')


# [TAMPILAN]
def lihat_pembayaran_penghuni(akun_login):
    reservasi = buat_tabel('reservasi')
    reservasi = reservasi[reservasi['penghuni_id'] == akun_login['id']]
    pembayaran = buat_tabel('pembayaran')
    pembayaran = pembayaran[pembayaran['reservasi_id'].isin(reservasi['id'])]
    daftar_reservasi_saya = reservasi.to_dict('records')
    daftar_pembayaran_saya = pembayaran.to_dict('records')

    print('\n=== PEMBAYARAN SAYA ===')
    lihat_data('pembayaran', daftar_pembayaran_saya)
    for data_reservasi in daftar_reservasi_saya:
        sudah_dibayar = hitung_sudah_dibayar(data_reservasi['id'])
        sisa_tagihan = data_reservasi['total_bayar'] - sudah_dibayar
        print('\n  Reservasi ID ' + str(data_reservasi['id']) + ' (' + data_reservasi['status'] + ')')
        print('    Total bayar   : ' + format_rupiah(data_reservasi['total_bayar']))
        print('    Sudah dibayar : ' + format_rupiah(sudah_dibayar))
        print('    Sisa tagihan  : ' + format_rupiah(sisa_tagihan))


# =====================================================================
# BAGIAN 8: LAPORAN DAN PENCARIAN
# =====================================================================


# [PENCARIAN & FILTER]
def cari_kamar_by_tipe():
    kata = minta_teks('tipe kamar yang dicari')
    tabel = buat_tabel('kamar')
    hasil = tabel[tabel['tipe'].str.contains(kata, case=False, regex=False)]
    lihat_data('kamar', hasil.sort_values('harga').to_dict('records'))


# [LAPORAN]
def laporan_kamar():
    tabel = buat_tabel('kamar')
    if tabel.empty:
        print('  (data kosong)')
        return
    print(tabel.groupby(['tipe', 'status']).size().reset_index(name='jumlah').to_string(index=False))


# [LAPORAN]
def laporan_tunggakan():
    reservasi = buat_tabel('reservasi')
    reservasi = reservasi[reservasi['status'] != 'batal']
    bayar = buat_tabel('pembayaran').groupby('reservasi_id', as_index=False)['nominal'].sum()
    gabung = reservasi.merge(bayar, how='left', left_on='id', right_on='reservasi_id')
    gabung['sudah_dibayar'] = gabung['nominal'].fillna(0).astype(int)
    gabung['sisa'] = gabung['total_bayar'] - gabung['sudah_dibayar']
    gabung = gabung[gabung['sisa'] > 0].sort_values('sisa', ascending=False)
    if gabung.empty:
        print('  Tidak ada tunggakan.')
        return
    gabung['nama'] = gabung['penghuni_id'].apply(cari_nama_penghuni)
    kolom = ['id', 'nama', 'kode_kamar', 'total_bayar', 'sudah_dibayar', 'sisa']
    print(gabung[kolom].to_string(index=False))
    print('\n  Total tunggakan: ' + format_rupiah(int(gabung['sisa'].sum())))


# =====================================================================
# BAGIAN 9: TATA TERTIB
# =====================================================================


# [TAMPILAN]
def lihat_tata_tertib():
    print('\n=== TATA TERTIB ===')
    nomor_aturan = 1
    for teks_aturan in data_kost['tata_tertib']:
        print('  ' + str(nomor_aturan) + '. ' + teks_aturan)
        nomor_aturan = nomor_aturan + 1


# =====================================================================
# BAGIAN 10: MENU
# =====================================================================


# [MENU & LOGIN]
def menu_laporan():
    while True:
        print('\n=== LAPORAN & PENCARIAN ===')
        print('1. Cari Kamar  2. Rekap Kamar  3. Tunggakan  0. Kembali')
        pilihan_menu = input('Pilih: ').strip()
        bersihkan_layar()

        if pilihan_menu == '1':
            cari_kamar_by_tipe()
        elif pilihan_menu == '2':
            laporan_kamar()
        elif pilihan_menu == '3':
            laporan_tunggakan()
        elif pilihan_menu == '0':
            return
        else:
            print('  Pilihan tidak valid.')

        jeda()


# [MENU & LOGIN]
def menu_crud(nama_tabel, judul_menu, id_akun_login, peran=''):
    while True:
        print('\n=== ' + judul_menu + ' ===')
        if nama_tabel == 'reservasi':
            print('1. Lihat  2. Tambah  3. Ubah  4. Hapus  5. Detail  0. Kembali')
        else:
            print('1. Lihat  2. Tambah  3. Ubah  4. Hapus  0. Kembali')
        pilihan_menu = input('Pilih: ').strip()
        bersihkan_layar()

        if pilihan_menu == '1':
            if nama_tabel == 'profil':
                lihat_data('profil', filter_profil(peran))
            else:
                lihat_data(nama_tabel, data_kost[nama_tabel])
        elif pilihan_menu == '2':
            if nama_tabel == 'profil':
                tambah_profil(peran)
            elif nama_tabel == 'kamar':
                tambah_kamar()
            elif nama_tabel == 'reservasi':
                tambah_reservasi_admin()
            else:
                tambah_pembayaran()
        elif pilihan_menu == '3':
            if nama_tabel == 'profil':
                ubah_profil_oleh_admin(peran)
            elif nama_tabel == 'kamar':
                ubah_kamar()
            elif nama_tabel == 'reservasi':
                ubah_reservasi_admin()
            else:
                ubah_pembayaran()
        elif pilihan_menu == '4':
            hapus_data(nama_tabel, id_akun_login, peran)
        elif pilihan_menu == '5' and nama_tabel == 'reservasi':
            id_dicari = minta_angka('ID reservasi')
            data_ditemukan = cari_by_id('reservasi', id_dicari)
            if data_ditemukan is None:
                print('  ID tidak ditemukan.')
            else:
                tampilkan_detail_reservasi(data_ditemukan)
        elif pilihan_menu == '0':
            return
        else:
            print('  Pilihan tidak valid.')

        jeda()


# [MENU & LOGIN]
def menu_admin(akun_login):
    while True:
        print('\n=== MENU ADMIN (' + akun_login['nama'] + ') ===')
        print('1. Reservasi')
        print('2. Pembayaran')
        print('3. Kamar')
        print('4. Admin')
        print('5. Penghuni')
        print('6. Lihat Tata Tertib')
        print('7. Ubah Profil Saya')
        print('8. Laporan & Pencarian')
        print('0. Logout')
        pilihan_menu = input('Pilih: ').strip()
        bersihkan_layar()

        if pilihan_menu == '1':
            menu_crud('reservasi', 'RESERVASI', akun_login['id'])
        elif pilihan_menu == '2':
            menu_crud('pembayaran', 'PEMBAYARAN', akun_login['id'])
        elif pilihan_menu == '3':
            menu_crud('kamar', 'KAMAR', akun_login['id'])
        elif pilihan_menu == '4':
            menu_crud('profil', 'ADMIN', akun_login['id'], 'admin')
        elif pilihan_menu == '5':
            menu_crud('profil', 'PENGHUNI', akun_login['id'], 'penghuni')
        elif pilihan_menu == '6':
            lihat_tata_tertib()
        elif pilihan_menu == '7':
            ubah_profil_sendiri(akun_login)
        elif pilihan_menu == '8':
            menu_laporan()
        elif pilihan_menu == '0':
            print('Logout berhasil.')
            return
        else:
            print('  Pilihan tidak valid.')

        jeda()


# [MENU & LOGIN]
def menu_reservasi_penghuni(akun_login):
    while True:
        print('\n=== RESERVASI SAYA ===')
        print('1. Lihat  2. Buat  3. Ubah  4. Detail  0. Kembali')
        pilihan_menu = input('Pilih: ').strip()
        bersihkan_layar()

        if pilihan_menu == '1':
            tabel = buat_tabel('reservasi')
            daftar_reservasi_saya = tabel[tabel['penghuni_id'] == akun_login['id']].to_dict('records')
            lihat_data('reservasi', daftar_reservasi_saya)
        elif pilihan_menu == '2':
            buat_reservasi_penghuni(akun_login)
        elif pilihan_menu == '3':
            ubah_reservasi_penghuni(akun_login)
        elif pilihan_menu == '4':
            id_dicari = minta_angka('ID reservasi')
            data_ditemukan = cari_reservasi_milik(akun_login, id_dicari)
            if data_ditemukan is None:
                print('  Reservasi tidak ditemukan.')
            else:
                tampilkan_detail_reservasi(data_ditemukan)
        elif pilihan_menu == '0':
            return
        else:
            print('  Pilihan tidak valid.')

        jeda()


# [MENU & LOGIN]
def menu_penghuni(akun_login):
    while True:
        print('\n=== MENU PENGHUNI (' + akun_login['nama'] + ') ===')
        print('1. Reservasi (Lihat/Buat/Ubah/Detail)')
        print('2. Lihat Pembayaran')
        print('3. Lihat Kamar')
        print('4. Lihat Tata Tertib')
        print('5. Ubah Profil Saya')
        print('0. Logout')
        pilihan_menu = input('Pilih: ').strip()
        bersihkan_layar()

        if pilihan_menu == '1':
            menu_reservasi_penghuni(akun_login)
        elif pilihan_menu == '2':
            lihat_pembayaran_penghuni(akun_login)
        elif pilihan_menu == '3':
            print('\n=== DAFTAR KAMAR ===')
            lihat_data('kamar', data_kost['kamar'])
        elif pilihan_menu == '4':
            lihat_tata_tertib()
        elif pilihan_menu == '5':
            ubah_profil_sendiri(akun_login)
        elif pilihan_menu == '0':
            print('Logout berhasil.')
            return
        else:
            print('  Pilihan tidak valid.')

        jeda()


# [MENU & LOGIN]
def main():
    while True:
        print('\n===== SISTEM RESERVASI KOST =====')
        print('1. Login')
        print('2. Register Penghuni')
        print('0. Keluar')
        pilihan_menu = input('Pilih: ').strip()
        bersihkan_layar()

        if pilihan_menu == '1':
            akun_login, peran_akun = login()
            if akun_login is None:
                jeda()
            elif peran_akun == 'admin':
                menu_admin(akun_login)
            else:
                menu_penghuni(akun_login)
        elif pilihan_menu == '2':
            register()
            jeda()
        elif pilihan_menu == '0':
            print('Terima kasih.')
            break
        else:
            print('Pilihan tidak valid.')
            jeda()


main()
