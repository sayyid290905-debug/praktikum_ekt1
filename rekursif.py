# Program Menu Sederhana
while True:
    print("\n=== MENU SEDERHANA ===")
    print("1. Tampilkan 10 bilangan pertama")
    print("2. Tampilkan bilangan genap 1-20")
    print("3. Hitung jumlah 1-100")
    print("4. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        print("\n--- 10 Bilangan Pertama ---")
        for i in range(1, 11):
            print(i, end=" ")
        print()  # buat baris baru

    elif pilihan == "2":
        print("\n--- Bilangan Genap 1-20 ---")
        for i in range(2, 21, 2):
            print(i, end=" ")
        print()

    elif pilihan == "3":
        print("\n--- Jumlah 1-100 ---")
        total = sum(range(1, 101))
        print(f"Total jumlah dari 1 sampai 100 adalah: {total}")

    elif pilihan == "4":
        print("\nTerima kasih! Program selesai.")
        break  # keluar dari looping

    else:
        print("\nPilihan tidak valid, silakan coba lagi.\n")