from datetime import datetime

nasabah_list = []
next_rekening = 1


def generate_rekening():
    global next_rekening
    rek = str(next_rekening).zfill(3)
    next_rekening += 1
    return rek


def hanya_huruf(teks):
    return teks.replace(" ", "").isalpha()


def hanya_angka(teks):
    return teks.isdigit()


def waktu():
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


def cetak_struk(jenis, nominal, saldo_akhir, keterangan=""):
    # Desain Baru: Struk Transaksi
    print("\n================= STRUK TRANSAKSI ================")
    print(f"| Waktu       : {waktu().ljust(20)}                  |")
    print(f"| Jenis       : {jenis.ljust(20)}                  |")
    print(f"| Nominal     : Rp {str(nominal).ljust(20)}               |")
    print(f"| Keterangan  : {keterangan.ljust(20)}             |")
    print(f"| Saldo Akhir : Rp {str(saldo_akhir).ljust(20)}             |")
    print("--------------------------------------------------\n")


def admin_menu():
    while True:
        # Desain Baru: Menu Admin
        print("\n========================================")
        print("|        ⭐ MENU ADMIN BANK ⭐        |")
        print("========================================")
        print("> 1. Tampilkan Semua Nasabah")
        print("> 2. Tambah Nasabah")
        print("> 3. Hapus Nasabah")
        print("> 4. Cari Nasabah")
        print("> 5. Buka Blokir Akun")
        print("> 6. Edit Data Pribadi Nasabah")
        print("> 7. Lihat Riwayat Nasabah")
        print("> 8. Edit Saldo (ADMIN)")
        print("> 0. Logout")
        print("----------------------------------------")

        pilihan = input("Ketik nomor opsi di sini: ")

        if pilihan == "1":
            tampilkan_semua()
        elif pilihan == "2":
            tambah_nasabah()
        elif pilihan == "3":
            hapus_nasabah()
        elif pilihan == "4":
            cari_nasabah()
        elif pilihan == "5":
            buka_blokir_akun()
        elif pilihan == "6":
            edit_data_pribadi_admin()
        elif pilihan == "7":
            admin_lihat_riwayat()
        elif pilihan == "8":
            edit_saldo()
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid!")


def tampilkan_semua():
    # Desain Baru: Tampilkan Semua Nasabah
    print("\n================= DATA SEMUA NASABAH ==================")
    if not nasabah_list:
        print("| Belum ada nasabah terdaftar.                      |")
        print("-----------------------------------------------------")
        return

    for n in nasabah_list:
        print("-----------------------------------------------------")
        print(f"| Nama             : {n['nama'].ljust(20)}        |")
        print(f"| Tempat Lahir     : {n['tempat_lahir'].ljust(20)}        |")
        print(f"| Tanggal Lahir    : {n['tanggal_lahir'].ljust(20)}        |")
        print(f"| No Rekening      : {n['rekening'].ljust(20)}        |")
        print(f"| No Telepon       : {n['telepon'].ljust(20)}        |")
        print(f"| Alamat           : {n['alamat'].ljust(20)}        |")
        print(f"| Saldo            : Rp {str(n['saldo']).ljust(20)}     |")
        print(f"| Tarik Hari Ini   : Rp {str(n['tarik_harian']).ljust(20)}    |")
        print(f"| Setor Hari Ini   : Rp {str(n['setor_harian']).ljust(20)}    |")
        print(f"| Transfer Hari Ini: Rp {str(n['transfer_harian']).ljust(20)}    |")
        print(f"| Tanggal Tarik    : {n['tanggal_tarik'].ljust(20)}        |")
        print(f"| Tanggal Setor    : {n['tanggal_setor'].ljust(20)}        |")
        print(f"| Tanggal Transfer : {n['tanggal_transfer'].ljust(20)}        |")
        status_blokir = 'Diblokir' if n['blokir'] else 'Aktif'
        print(f"| Status Blokir    : {status_blokir.ljust(20)}        |")
    print("=====================================================")


def tambah_nasabah():
    # Desain Baru: Tambah Nasabah
    print("\n================= TAMBAH NASABAH =================")

    while True:
        try:
            nama = input("Nama: ")

            if all(char == " " for char in nama):
                print("Nama tidak boleh kosong")
                continue

            if not all(char.isalpha() or char == " " for char in nama):
                print("Nama harus berupa huruf")
                continue

            break

        except ValueError:
            print("Inputan tidak valid!")

    while True:
        try:
            tempat_lahir = input("Tempat lahir: ").strip()

            if not tempat_lahir:
                print("Error: Input tidak boleh kosong.")
                continue

            if not tempat_lahir.replace(" ", "").isalpha():
                print("Error: Tempat lahir hanya boleh berisi huruf dan spasi.")
                continue

            break

        except ValueError:
            print("Terjadi error yang tidak terduga. Silakan coba lagi.")

    while True:
        try:
            tanggal_lahir = input("Tanggal lahir (dd-mm-yyyy): ").strip()

            if len(tanggal_lahir) != 10:
                print("Error: Format tanggal harus dd-mm-yyyy.")
                continue

            hari, bulan, tahun = tanggal_lahir.split("-")

            if not (hari.isdigit() and bulan.isdigit() and tahun.isdigit()):
                print("Error: Tanggal, bulan, dan tahun harus angka.")
                continue

            tgl = datetime.strptime(tanggal_lahir, "%d-%m-%Y")

            hari_ini = datetime.now()
            umur = hari_ini.year - tgl.year - (
                (hari_ini.month, hari_ini.day) < (tgl.month, tgl.day)
            )

            if umur < 17:
                print("Minimal umur untuk membuat akun bank adalah 17 tahun.")
                continue

            break

        except ValueError:
            print("Error: Tanggal tidak valid. Pastikan format benar dan tanggal sesuai.")

    while True:
        telepon = input("Masukkan nomor telepon: ")

        try:
            int(telepon)
        except ValueError:
            print("Nomor telepon hanya boleh berisi angka!")
            continue

        if len(telepon) < 12:
            print("Nomor telepon minimal 12 digit!")
            continue

        if len(telepon) > 13:
            print("Nomor telepon maksimal 13 digit!")
            continue
        break

    alamat = input("Alamat: ").strip()

    while True:
        pin = input("Buat PIN (4 digit): ")
        try:
            int(pin)
            if len(pin) != 4:
                print("PIN harus terdiri dari 4 digit.")
            else:
                break
        except ValueError:
            print("PIN hanya boleh berisi angka.")

    print("PIN berhasil dibuat!")

    rekening_baru = generate_rekening()

    nasabah_list.append({
        "nama": nama,
        "tempat_lahir": tempat_lahir,
        "tanggal_lahir": tanggal_lahir,
        "rekening": rekening_baru,
        "telepon": telepon,
        "alamat": alamat,
        "pin": pin,
        "saldo": 0,
        "riwayat": [],
        "tarik_harian": 0,
        "tanggal_tarik": "",
        "setor_harian": 0,
        "tanggal_setor": "",
        "transfer_harian": 0,
        "tanggal_transfer": "",
        "blokir": False,
        "gagal_pin": 0
    })

    print("------------------------------------------")
    print("Nasabah berhasil ditambahkan!")
    print(f"Nomor Rekening: {rekening_baru}")
    print("==========================================")


def buka_blokir_akun():
    # Desain Baru: Buka Blokir
    print("\n================= BUKA BLOKIR AKUN ==================")
    rek = input("Masukkan nomor rekening yang ingin dibuka blokirnya: ")

    for n in nasabah_list:
        if n["rekening"] == rek:

            if not n["blokir"]:
                print("Akun ini sudah dibuka dari blokir.")
                print("-----------------------------------------------------")
                return

            n["blokir"] = False
            n["gagal_pin"] = 0

            print(f"Akun {rek} berhasil dibuka blokirnya.")
            print("-----------------------------------------------------")
            return

    print("Rekening tidak ditemukan.")
    print("-----------------------------------------------------")


def hapus_nasabah():
    # Desain Baru: Hapus Nasabah
    print("\n================= HAPUS NASABAH =================")
    if not nasabah_list:
        print("Belum ada nasabah terdaftar.")
        print("-------------------------------------------------")
        return

    while True:
        rek = input("Masukkan Nomor Rekening: ").strip()
        try:
            int(rek)
            if not len(rek):
                print("Nomor rekening tidak boleh kosong.")
                continue
            break
        except ValueError:
            print("Nomor rekening hanya boleh berisi angka.")

    for n in nasabah_list:
        if n["rekening"] == rek:
            nasabah_list.remove(n)
            print("Nasabah berhasil dihapus.")
            print("-------------------------------------------------")
            return

    print("Rekening tidak ditemukan.")
    print("-------------------------------------------------")


def cari_nasabah():
    # Desain Baru: Cari Nasabah
    print("\n================= CARI NASABAH ==================")
    if not nasabah_list:
        print("Belum ada nasabah terdaftar.")
        print("-------------------------------------------------")
        return

    rek = input("Masukkan Nomor Rekening akun yang ingin dicari: ")

    for n in nasabah_list:
        if n["rekening"] == rek:
            print("----------------- DATA DITEMUKAN -----------------")
            print(f"| Nama    : {n['nama'].ljust(20)}           |")
            print(f"| Telepon : {n['telepon'].ljust(20)}           |")
            print(f"| Alamat  : {n['alamat'].ljust(20)}           |")
            print(f"| Saldo   : Rp {str(n['saldo']).ljust(20)}      |")
            print(f"| PIN     : {n['pin'].ljust(20)}           |")
            status = 'Diblokir' if n['blokir'] else 'Aktif'
            print(f"| Status  : {status.ljust(20)}           |")
            print("==================================================")
            return

    print("Nasabah tidak ditemukan.")
    print("-------------------------------------------------")


def edit_saldo():
    # Desain Baru: Edit Saldo
    print("\n================= EDIT SALDO (ADMIN) =================")
    if not nasabah_list:
        print("Belum ada nasabah terdaftar.")
        print("------------------------------------------------------")
        return

    while True:
        rek = input("Masukkan Nomor Rekening: ").strip()
        try:
            int(rek)
            if not len(rek):
                print("Nomor rekening tidak boleh kosong.")
                continue
            break
        except ValueError:
            print("Nomor rekening hanya boleh berisi angka.")

    for n in nasabah_list:
        if n["rekening"] == rek:
            print(f"Saldo saat ini: Rp {str(n['saldo'])}")

            while True:
                jumlah = input("Masukkan jumlah saldo yang ingin ditambahkan: ")
                try:
                    angka = int(jumlah)
                    if angka < 50000:
                        print("Jumlah saldo yang ditambahkan harus minimal 50.000.")
                    else:
                        break
                except ValueError:
                    print("Input harus berupa angka.")

            jumlah = int(jumlah)
            n["saldo"] += jumlah

            n["riwayat"].append(
                (waktu(), "ADMIN TAMBAH_SALDO", jumlah, f"Admin menambah saldo nasabah {rek}")
            )

            print(f"Saldo berhasil diperbarui! Saldo baru: Rp {str(n['saldo'])}")
            print("------------------------------------------------------")
            return

    print("Rekening tidak ditemukan.")
    print("------------------------------------------------------")


def edit_data_pribadi_admin():
    # Desain Baru: Edit Data Pribadi
    print("\n================= EDIT DATA PRIBADI NASABAH =================")
    rek = input("Masukkan nomor rekening nasabah yang ingin diedit: ")

    for n in nasabah_list:
        if n["rekening"] == rek:
            print("-----------------------------------------------------------")
            print(f"Data Sekarang: Nama={n['nama']}, Telepon={n['telepon']}, Alamat={n['alamat']}")
            print("Kosongkan jika tidak ingin mengubah apa-apa.")

            new_nama = input("Nama baru: ").strip()
            if new_nama:
                if not all(ch.isalpha() or ch == " " for ch in new_nama):
                    print("Nama harus berupa huruf/spasi. Perubahan dibatalkan.")
                    print("=====================================================")
                    return
                n["nama"] = new_nama

            new_tempat = input("Tempat lahir baru: ").strip()
            if new_tempat:
                if not new_tempat.replace(" ", "").isalpha():
                    print("Tempat lahir harus huruf/spasi. Perubahan dibatalkan.")
                    print("=====================================================")
                    return
                n["tempat_lahir"] = new_tempat

            new_tanggal = input("Tanggal lahir baru (dd-mm-yyyy): ").strip()
            if new_tanggal:
                try:
                    if len(new_tanggal) != 10:
                        print("Format tanggal salah. Perubahan dibatalkan.")
                        print("=====================================================")
                        return
                    d, m, y = new_tanggal.split("-")
                    if not (d.isdigit() and m.isdigit() and y.isdigit()):
                        print("Tanggal harus angka. Perubahan dibatalkan.")
                        print("=====================================================")
                        return
                    datetime.strptime(new_tanggal, "%d-%m-%Y")

                    tgl = datetime.strptime(new_tanggal, "%d-%m-%Y")
                    hari_ini = datetime.now()
                    umur = hari_ini.year - tgl.year - ((hari_ini.month, hari_ini.day) < (tgl.month, tgl.day))
                    if umur < 17:
                        print("Umur harus minimal 17 tahun. Perubahan dibatalkan.")
                        print("=====================================================")
                        return
                    n["tanggal_lahir"] = new_tanggal
                except ValueError:
                    print("Tanggal tidak valid. Perubahan dibatalkan.")
                    print("=====================================================")
                    return

            new_telepon = input("No telepon baru: ").strip()
            if new_telepon:
                if not new_telepon.isdigit() or not (12 <= len(new_telepon) <= 13):
                    print("Nomor telepon tidak valid. Perubahan dibatalkan.")
                    print("=====================================================")
                    return
                n["telepon"] = new_telepon

            new_alamat = input("Alamat baru: ").strip()
            if new_alamat:
                n["alamat"] = new_alamat

            print("Data nasabah berhasil diperbarui.")
            print("=====================================================")
            return

    print("Rekening tidak ditemukan.")
    print("-----------------------------------------------------------")


def admin_lihat_riwayat():
    # Desain Baru: Lihat Riwayat (Admin)
    print("\n================= LIHAT RIWAYAT NASABAH (ADMIN) =================")
    while True:
        rek = input("Masukkan Nomor Rekening: ").strip()
        try:
            int(rek)
            if not len(rek):
                print("Nomor rekening tidak boleh kosong.")
                continue
            break
        except ValueError:
            print("Nomor rekening hanya boleh berisi angka.")

    for n in nasabah_list:
        if n["rekening"] == rek:
            print(f"--- Riwayat transaksi untuk {n['nama']} (Rek {rek}): -------------------")
            if not n["riwayat"]:
                print("Belum ada riwayat transaksi.")
                print("=================================================================")
                return
            for r in n["riwayat"]:
                print("-----------------------------------------------------------------")
                print(f"| Waktu      : {r[0].ljust(20)}                        |")
                print(f"| Jenis      : {r[1].ljust(20)}                        |")
                print(f"| Nominal    : Rp {str(r[2]).ljust(20)}                    |")
                print(f"| Keterangan : {r[3].ljust(20)}                        |")
            print("=================================================================")
            return

    print("Rekening tidak ditemukan.")
    print("-----------------------------------------------------------------")


def menu_user(user):
    while True:
        # Desain Baru: Menu User
        print("\n========================================")
        print("|             MENU USER              |")
        print(f"| Akun: {user['nama'][:15].ljust(15)} | Rek: {user['rekening']} |")
        print("========================================")
        print("> 1. Profil Saya")
        print("> 2. Cek Saldo")
        print("> 3. Ubah PIN")
        print("> 4. Setor Tunai")
        print("> 5. Tarik Tunai")
        print("> 6. Transfer Bank Lain")
        print("> 7. Riwayat Transaksi")
        print("> 0. Logout")
        print("----------------------------------------")

        pilihan = input("Ketik nomor opsi di sini: ")

        if pilihan == "1":
            profil_user(user)
        elif pilihan == "2":
            cek_saldo(user)
        elif pilihan == "3":
            ubah_pin(user)
        elif pilihan == "4":
            setor_tunai(user)
        elif pilihan == "5":
            tarik_tunai(user)
        elif pilihan == "6":
            transfer_bank_lain(user)
        elif pilihan == "7":
            tampilkan_riwayat(user)
        elif pilihan == "0":
            print("Terimakasih telah menggunakan layanan BANK MISKIN BERSATU ")
            break
        else:
            print("Pilihan tidak valid!")


def profil_user(user):
    # Desain Baru: Profil Saya
    print("\n================= PROFIL SAYA =================")
    print(f"| Nama         : {user['nama'].ljust(20)}       |")
    print(f"| Tempat Lahir : {user['tempat_lahir'].ljust(20)}       |")
    print(f"| Tanggal Lah  : {user['tanggal_lahir'].ljust(20)}       |")
    print(f"| Rekening     : {user['rekening'].ljust(20)}       |")
    print(f"| Telepon      : {user['telepon'].ljust(20)}       |")
    print(f"| Alamat       : {user['alamat'].ljust(20)}       |")
    print("-------------------------------------------------")


def cek_saldo(user):
    # Desain Baru: Cek Saldo
    print("\n================= CEK SALDO =================")
    print(f"| Saldo Anda: Rp {str(user['saldo']).ljust(20)}     |")
    print("---------------------------------------------")


def ubah_pin(user):
    # Desain Baru: Ubah PIN
    print("\n================= UBAH PIN =================")
    while True:
        pin = input("Buat PIN Baru (4 digit): ")
        try:
            int(pin)
            if len(pin) != 4:
                print("PIN harus terdiri dari 4 digit.")
            else:
                break
        except ValueError:
            print("PIN hanya boleh berisi angka.")

    user["pin"] = pin
    print("PIN berhasil diperbarui!")
    print("--------------------------------------------")

biaya_transfer = 2000

setor_min = 50000
setor_max_per_tx = 15000000
setor_max_per_day = 30000000

tarik_min = 50000
tarik_max_per_tx = 5000000
tarik_max_per_day = 20000000

transfer_min = 50000
transfer_max_per_tx = 10000000
transfer_max_per_day = 25000000

def setor_tunai(user):
    # Desain Baru: Setor Tunai
    print("\n================= SETOR TUNAI =================")
    today = datetime.now().strftime("%d-%m-%Y")

    if user["tanggal_setor"] != today:
        user["setor_harian"] = 0
        user["tanggal_setor"] = today

    while True:
        jumlah = input("Masukkan jumlah saldo yang ingin di setor: ")
        if not hanya_angka(jumlah):
            print("Input harus berupa angka.")
            continue

        jumlah_int = int(jumlah)

        if jumlah_int < setor_min:
            print(f"Jumlah saldo yang di setor harus minimal Rp {setor_min}.")
            continue

        if jumlah_int > setor_max_per_tx:
            print(f"Jumlah per transaksi maksimal Rp {setor_max_per_tx}.")
            continue

        if user["setor_harian"] + jumlah_int > setor_max_per_day:
            print(f"Gagal! Limit setor harian Rp {setor_max_per_day}.")
            print(f"Total yang sudah disetor hari ini: Rp {user['setor_harian']}.")
            continue

        break

    user["saldo"] += jumlah_int
    user["setor_harian"] += jumlah_int

    user["riwayat"].append(
        (waktu(), "SETOR TUNAI", jumlah_int, "Setor uang tunai")
    )
    print(f"Setor tunai berhasil! Saldo baru: Rp {str(user['saldo'])}")
    print("-----------------------------------------------")
    cetak_struk("SETOR TUNAI", jumlah_int, user["saldo"], "Setor tunai ke rekening sendiri")


def tarik_tunai(user):
    # Desain Baru: Tarik Tunai
    print("\n================= TARIK TUNAI =================")
    today = datetime.now().strftime("%d-%m-%Y")

    if user["tanggal_tarik"] != today:
        user["tarik_harian"] = 0
        user["tanggal_tarik"] = today

    while True:
        jumlah = input("Masukkan jumlah saldo yang ingin ditarik: ")
        if not hanya_angka(jumlah):
            print("Input harus berupa angka.")
            continue

        angka = int(jumlah)

        if angka < tarik_min:
            print(f"Jumlah saldo minimal penarikan: Rp {tarik_min}.")
            continue

        if angka > tarik_max_per_tx:
            print(f"Jumlah per transaksi maksimal Rp {tarik_max_per_tx}.")
            continue

        if user["tarik_harian"] + angka > tarik_max_per_day:
            print(f"Gagal! Limit tarik tunai harian Rp {tarik_max_per_day}.")
            print(f"Total yang sudah ditarik hari ini: Rp {user['tarik_harian']}.")
            continue

        if angka > user["saldo"]:
            print("Saldo tidak mencukupi!")
            continue

        break

    user["saldo"] -= angka
    user["tarik_harian"] += angka

    user["riwayat"].append(
        (waktu(), "TARIK TUNAI", angka, "Tarik uang tunai")
    )

    print(f"Penarikan berhasil! Sisa saldo: Rp {str(user['saldo'])}")
    print("-----------------------------------------------")
    cetak_struk("TARIK TUNAI", angka, user["saldo"], "Penarikan tunai")


def transfer_bank_lain(user):
    # Desain Baru: Transfer Bank Lain
    print("\n================= TRANSFER BANK LAIN =================")
    today = datetime.now().strftime("%d-%m-%Y")

    if user["tanggal_transfer"] != today:
        user["transfer_harian"] = 0
        user["tanggal_transfer"] = today

    bank_tujuan = input("Nama bank tujuan: ")

    while True:
        norek_tujuan = input("Masukkan Nomor Rekening bank tujuan: ")
        if not norek_tujuan.isdigit():
            print("Nomor Rekening hanya boleh angka!")
            continue
        break

    while True:
        jumlah = input("Masukkan jumlah saldo yang ingin di transfer: ")
        if not hanya_angka(jumlah):
            print("Input harus berupa angka.")
            continue

        jumlah_int = int(jumlah)

        if jumlah_int < transfer_min:
            print(f"Jumlah minimal transfer adalah Rp {transfer_min}.")
            continue

        if jumlah_int > transfer_max_per_tx:
            print(f"Jumlah per transaksi maksimal Rp {transfer_max_per_tx}.")
            continue

        if user["transfer_harian"] + jumlah_int > transfer_max_per_day:
            print(f"Gagal! Limit transfer harian Rp {transfer_max_per_day}.")
            print(f"Total yang sudah ditransfer hari ini: Rp {user['transfer_harian']}.")
            continue

        total_debit = jumlah_int + biaya_transfer
        if user["saldo"] - total_debit < 50000:
            print("Gagal! Saldo tidak mencukupi (sisa min Rp 50.000).")
            print(f"Saldo Anda: Rp {user['saldo']}, kebutuhan: Rp {total_debit} + sisa min Rp 50.000.")
            continue
        break

    user["saldo"] -= total_debit
    user["transfer_harian"] += jumlah_int

    user["riwayat"].append(
        (waktu(), "TRANSFER BANK LAIN", jumlah_int, f"Ke bank {bank_tujuan} rek {norek_tujuan} | Biaya Rp {biaya_transfer}")
    )

    print("Transfer berhasil!")
    print(f"Biaya transfer: Rp {biaya_transfer}.")
    print(f"Sisa saldo: Rp {str(user['saldo'])}")
    print("------------------------------------------------------")

    cetak_struk(
        "TRANSFER BANK LAIN",
        jumlah_int,
        user["saldo"],
        f"Transfer ke {bank_tujuan} | Rek {norek_tujuan} | Biaya Rp {biaya_transfer}"
    )


def tampilkan_riwayat(user):
    # Desain Baru: Riwayat Transaksi
    print("\n================= RIWAYAT TRANSAKSI ==================")
    if len(user["riwayat"]) == 0:
        print("Belum ada riwayat transaksi.")
        print("------------------------------------------------------")
        return

    for r in user["riwayat"]:
        print("------------------------------------------------------")
        print(f"| Waktu      : {r[0].ljust(20)}                  |")
        print(f"| Jenis      : {r[1].ljust(20)}                  |")
        print(f"| Nominal    : Rp {str(r[2]).ljust(20)}               |")
        print(f"| Keterangan : {r[3].ljust(20)}               |")
    print("======================================================")

def login_user():
    # Desain Baru: Login User
    print("\n================= LOGIN USER =================")
    if not nasabah_list:
        print("Belum ada nasabah terdaftar.")
        print("----------------------------------------------")
        return

    rek = input("Masukkan Nomor Rekening: ").strip()

    user_ditemukan = None
    for user in nasabah_list:
        if user["rekening"] == rek:
            user_ditemukan = user
            break

    if not user_ditemukan:
        print("Nomor Rekening tidak ditemukan.")
        print("----------------------------------------------")
        return

    if user_ditemukan["blokir"]:
        print("Akun ini telah DIBLOKIR! Hubungi admin.")
        print("----------------------------------------------")
        return

    percobaan = 0
    while percobaan < 3:
        pin = input("Masukkan PIN (4 digit): ")

        if not pin.isdigit() or len(pin) != 4:
            print("PIN harus 4 digit angka.")
            percobaan += 1
            user_ditemukan["gagal_pin"] += 1
            continue

        if user_ditemukan["pin"] == pin:
            print("Login berhasil!")
            print("----------------------------------------------")
            user_ditemukan["gagal_pin"] = 0
            return menu_user(user_ditemukan)

        print("PIN salah!")
        percobaan += 1
        user_ditemukan["gagal_pin"] += 1

        if user_ditemukan["gagal_pin"] >= 3:
            user_ditemukan["blokir"] = True
            print("===============================================")
            print("!!! AKUN DIBLOKIR !!!")
            print("Anda salah memasukkan PIN sebanyak 3 kali.")
            print("Silakan hubungi admin untuk membuka blokir akun Anda.")
            print("===============================================")
            return

    if not user_ditemukan["blokir"]:
        print("Login gagal setelah 3 percobaan salah PIN.")
        print("----------------------------------------------")


def menu_awal():
    while True:
        # Desain Baru: Menu Awal (Main Menu)
        print("\n========================================")
        print("|        ☆ BANK MISKIN BERSATU ☆       |")
        print("========================================")
        print("> 1. Tentang Bank")
        print("> 2. Login")
        print("> 3. Bantuan")
        print("> 4. Keluar")
        print("----------------------------------------")

        pilihan = input("Ketik nomor opsi di sini: ")

        if pilihan == "00":
            login_admin()
        elif pilihan == "1":
            tentang_bank()
        elif pilihan == "2":
            login_user()
        elif pilihan == "3":
            bantuan()
        elif pilihan == "4":
            print("Terimakasih telah menggunakan layanan BANK MISKIN BERSATU ")
            break
        else:
            print("Pilihan tidak valid!")


def login_admin():
    # Desain Baru: Login Admin
    print("\n================= LOGIN ADMIN =================")
    username = input("Username: ")
    password = input("Password: ")

    if username == "admin" and password == "123":
        print("Login admin berhasil!")
        print("-----------------------------------------------")
        admin_menu()
    else:
        print("Login admin gagal!")
        print("-----------------------------------------------")


def tentang_bank():
    # Desain Baru: Tentang Bank
    print("\n================= TENTANG BANK =================")
    print("| Bank ini menyediakan simulasi nasabah        |")
    print("| dan transaksi perbankan sederhana.           |")
    print("------------------------------------------------")


def bantuan():
    # Desain Baru: Bantuan
    print("\n================= BANTUAN =================")
    print("| Informasi Lebih Lanjut Hubungi:         |")
    print("|           0123456789                  |")
    print("-------------------------------------------")


menu_awal()