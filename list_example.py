# === Contoh Penggunaan List di Python ===

# Membuat list
cars = ["Japstyle", "Bobber", "CafeRacer", "Chopper"]

print("\n=== DATA AWAL ===")
print("Daftar Motor:", ", ".join(cars))

# Mengakses elemen tertentu
print("\nMotor Pertama:", cars[0])

# Menambah elemen baru
cars.append("Bobber (British Style)")
print("\n=== SETELAH MENAMBAH DATA ===")
print("Daftar Motor:", ", ".join(cars))

# Menghapus elemen
cars.remove("CafeRacer")
print("\n=== SETELAH MENGHAPUS DATA ===")
print("Daftar Motor:", ", ".join(cars))

# Menampilkan semua elemen menggunakan looping
print("\n=== MENAMPILKAN SEMUA MOTOR ===")
for i, car in enumerate(cars, start=1):
    print(f"{i}. {car}\n")