from keuangan import tambah_uang, keluarakan_uang, lihat_saldo, rekap_transaksi

while True:
    print("\n=== Menu Keuangan ===")
    print("1. tambah uang")
    print("2. pengeluaran")
    print("3. lihat saldo")
    print("4. rekap transaksi")
    print("5. keluar")

    pilih = input("Pilih menu 1-5 : ")

    if pilih == "1":
        jumlah = int (input("masukkan pemasuukan : "))
        ket = input ("keterangan pemasukan: ")
        tambah_uang(jumlah, ket)

    elif pilih == "2":
        jumlah = int (input("masukkan pengeluaran : "))
        kategori = input("keterangan pengeluaran: ")
        keluarakan_uang(jumlah, kategori)

    elif pilih == "3":
        lihat_saldo()

    elif pilih == "4":
        rekap_transaksi()

    elif pilih == "5":
        print("Selesai, Terima kasih")

    else:
        print("menu tidak valid!")