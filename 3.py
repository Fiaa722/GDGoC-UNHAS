print("Percabangan")

try:
    angka = float(input("Masukkan sebuah angka (positif, negatif, atau nol): "))
except ValueError:
    print("Input tidak valid. Harap masukkan angka.")
    exit()

print(f"\nAnda memasukkan angka: {angka}")

if angka > 0:
    print("Hasil: Angka yang Anda masukkan adalah Bilangan Positif.")
elif angka < 0:
    print("Hasil: Angka yang Anda masukkan adalah Bilangan Negatif.")
else:
    print("Hasil: Angka yang Anda masukkan adalah Nol.")
    
