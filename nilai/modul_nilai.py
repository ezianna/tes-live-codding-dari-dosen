#quick konversi nilai
# E 0-50
# D 51 - 60
# C 61 - 70
# B 71 - 80
# A 81-90
# A+ 91-100
# > 100 tidak valid
# < 0 tidak valid
# nilai.py

def konversi_nilai(nilai):
    if nilai < 0:
        return "❌ Tidak valid"
    elif nilai <= 50:
        return "E"
    elif nilai <= 60:
        return "D"
    elif nilai <= 70:
        return "C"
    elif nilai <= 80:
        return "B"
    elif nilai <= 90:
        return "A"
    elif nilai <= 100:
        return "A+"
    else:
        return "❌ Tidak valid"
