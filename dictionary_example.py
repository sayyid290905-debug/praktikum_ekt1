# Contoh Dictionary di Python

# Membuat dictionary
founder = {
    "Nama": "Eleven",
    "Company": "Stranger Things Company",
    "Media": "ST Foundation",
}

# Menampilkan isi dictionary
print("\nData Founder Awal:")
for key, value in founder.items():
    print(f"- {key:<8}: {value}")

# Mengakses salah satu data
print(f"\nNama Founder: {founder['Nama']}")

# Menambah data baru
founder["Tahun"] = 2017
print("\nSetelah Menambah Data:")
for key, value in founder.items():
    print(f"- {key:<8}: {value}")

# Menghapus salah satu data
founder.pop("Media")
print("\nSetelah Menghapus Data:")
for key, value in founder.items():
    print(f"- {key:<8}: {value}")
print("\n")