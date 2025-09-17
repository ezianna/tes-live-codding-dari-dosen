#ayam 15000
#lele 10000
#nasi 5000
#esteh 3000
# total
# pajak 10*

menu = {
    "ayam": 15000,
    "lele": 10000,
    "nasi": 5000,
    "esteh": 3000
}

# Simpan pesanan
pesanan = {}

print("=== Warung Sederhana ===")
print("Menu:")
for m, h in menu.items():
    print(f"- {m} : Rp{h}")

#input
while True:
    item = input("pesan (ketik 'selesai' jika sudah): "). lower()
    if item == "selesai":
        break
    if item in menu:
        jumlah = int(input(f"Berapa porsi {item}?"))
        if item in pesanan:
            pesanan[item] += jumlah
        else:
            pesanan[item] = jumlah
    else:
        print("Menu tidak ada!")

#hitung
print("Struk Pembelian")
subtotal = 0
for item, jumlah in pesanan.items():
    harga = menu[item] * jumlah
    subtotal += harga
    print(f"{item} x {jumlah} = Rp{harga}")

pajak = int(subtotal *0.10)
total = subtotal + pajak

print ("-------------------")
print (f"subtotal : Rp{subtotal}")
print (f"pajak 10% : Rp{pajak}")
print(f" TOTAL : Rp {total}")