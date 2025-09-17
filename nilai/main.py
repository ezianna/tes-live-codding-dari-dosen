#quick konversi nilai
# E 0-50
# D 51 - 60
# C 61 - 70
# B 71 - 80
# A 81-90
# A+ 91-100
# > 100 tidak valid
# < 0 tidak valid

import modul_nilai

# main.py

# --- Pakai Modul ---
import modul_nilai

print("=== Input Manual dengan Modul ===")
nama_murid = {}

for i in range(3):
    nama = input(f"Masukkan nama murid ke-{i+1}: ")
    nilai = int(input(f"Masukkan nilai {nama}: "))
    huruf = modul_nilai.konversi_nilai(nilai)
    nama_murid[nama] = (nilai, huruf)

print("\nHasil Penilaian (Modul):")
for nama, (nilai, huruf) in nama_murid.items():
    print(nama, "->", nilai, ":", huruf)


# --- Pakai Package ---
from package_nilai import konversi_nilai

print("\n=== Input Manual dengan Package ===")
nama_murid2 = {}

for i in range(3):
    nama = input(f"Masukkan nama murid ke-{i+1}: ")
    nilai = int(input(f"Masukkan nilai {nama}: "))
    huruf = konversi_nilai(nilai)
    nama_murid2[nama] = (nilai, huruf)

print("\nHasil Penilaian (Package):")
for nama, (nilai, huruf) in nama_murid2.items():
    print(nama, "->", nilai, ":", huruf)
