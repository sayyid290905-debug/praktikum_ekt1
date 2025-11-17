# Contoh Set di Python

# Membuat set
angka = {1, 2, 3, 4, 5}

print("\nData Set Awal:")
print(f"Isi Set          : {', '.join(map(str, sorted(angka)))}")

# Menambah elemen baru
angka.add(6)
print(f"Setelah Ditambah : {', '.join(map(str, sorted(angka)))}")

# Menghapus elemen
angka.remove(3)
print(f"Setelah Dihapus  : {', '.join(map(str, sorted(angka)))}")

# Operasi himpunan
ganjil = {1, 3, 5, 7, 9}
genap = {2, 4, 6, 8, 10}

print("\nOperasi Himpunan:")
print(f"Irisan   (∩) : {', '.join(map(str, sorted(ganjil & genap))) or '-'}")
print(f"Gabungan (∪) : {', '.join(map(str, sorted(ganjil | genap)))}")
print(f"Selisih  (-) : {', '.join(map(str, sorted(ganjil - genap)))}\n")