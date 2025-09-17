#keuangan
# bisa tambah uang
# pengeluaran ada jumlah dan pengeluaran dan ada kategorinya juga
# current saldonya
# rekap

ssaldo = 0
transaksi = []

def tambah_uang(jumlah, ket="Pemasukan"):
    global saldo
    saldo += jumlah
    transaksi.append({"Tipe": "pemasukan", "jumlah" : jumlah, "keterangan": ket})

def keluarakan_uang(jumlah, kategori):
    global saldo
    if jumlah > saldo:
        print("Saldo tidak cukup")
        return
    saldo -= jumlah
    transaksi.append({"tipe": "pengeluaran", "jumlah": jumlah, "keterangan": kategori})

def lihat_saldo():
    print(f"Saldo saat ini: Rp{saldo}")

def rekap_transaksi():
    print("\n📒 Rekap Transaksi:")
    if not transaksi:
        print("Belum ada transaksi.")
    else:
        for i, t in enumerate(transaksi, start=1):
            tipe = t["tipe"].capitalize()
            jumlah = t["jumlah"]
            ket = t["keterangan"]
            print(f"{i}. {tipe} - Rp{jumlah} ({ket})")