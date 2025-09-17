def konversi_nilai(nilai):
    if nilai < 0:
        return "Tidak Valid"
    if nilai <= 50:
        return "E"
    if nilai <= 60:
        return "D"
    if nilai <= 70:
        return "C"
    if nilai <= 80:
        return "B"
    if nilai <= 90:
        return "A"
    if nilai <= 100:
        return "A+"
    else:
        return "Tidak Valid"
    

# Input data murid 
murid = {}

for i in range(1):
    print(f"\nMasukkan data murid ke-{i+1}")
    nama = input("Nama: ")
    uts = float(input("Nilai UTS: "))
    kuis = float(input("Nilai Kuis: "))
    uas = float(input("Nilai UAS: "))

    akhir = uts * 0.3 + kuis * 0.3 + uas * 0.4
    huruf = konversi_nilai(akhir)

    murid[nama] = {
        "UTS": uts,
        "kuis": kuis,
        "uas": uas,
        "Akhir": akhir,
        "Huruf": huruf
    }

print("\n📒 Hasil Penilaian")
for nama, data in murid.items():
    print(f"{nama} -> UTS: {data['UTS']}, Kuis: {data['kuis']}, UAS: {data['uas']}, Nilai Akhir: {data['Akhir']:.2f} ({data['Huruf']})")
