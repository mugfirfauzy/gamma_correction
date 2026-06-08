
import math

print("=" * 50)
print("      GAMMA CORRECTION GRADE CALCULATOR")
print("=" * 50)

gamma = float(input("Gamma (contoh 0.75)            : "))
x_min = float(input("Nilai terendah kelas           : "))
x_max = float(input("Nilai tertinggi kelas          : "))
y_min = float(input("Target nilai minimum (75)      : "))
y_max = float(input("Target nilai maksimum (100)    : "))

print()
print("Masukkan nilai siswa satu per satu.")
print("Tekan ENTER kosong untuk selesai.")
print()

while True:
    text = input("Nilai siswa : ").strip()

    if text == "":
        break

    x = float(text)

    if x < x_min:
        x = x_min
    if x > x_max:
        x = x_max

    ratio = (x - x_min) / (x_max - x_min)

    y = y_min + (y_max - y_min) * (ratio ** gamma)

    print(f" -> Posisi dalam kelas : {ratio:.4f}")
    print(f" -> Nilai hasil        : {y:.2f}")
    print("-" * 40)

print("Selesai.")
