nama = input("Masukkan nama kamu: ")
nilai = int(input("Masukkan nilai (0-100): "))

if nilai >= 75:
    status = "Lulus"
else:
    status = "Perlu remedial"

print(f"Halo {nama}, status kamu: {status}")

# Perulangan sederhana
for i in range(1, 4):
    print(f"Semangat belajar ke-{i}")
    
