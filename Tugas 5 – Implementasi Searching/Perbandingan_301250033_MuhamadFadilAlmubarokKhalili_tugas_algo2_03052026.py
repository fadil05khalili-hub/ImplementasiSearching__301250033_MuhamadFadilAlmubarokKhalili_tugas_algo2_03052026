#nama program :perbandingan Linear Search dan Binary Search
#nim : 301250033
#nama : Muhamad Fadil Almubarok Khalili
#tanggal : 03-mei-2026
#nama file : Perbandingan_301250033_MuhamadFadilAlmubarokKhalili_tugas_algo2_03052026.py

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Data harus terurut agar Binary Search bisa bekerja
data = [5, 6, 8, 9, 11, 12, 14, 17, 18, 20, 22, 25, 27, 29, 31, 33, 35, 40, 45, 50]

while True:
    clear_screen()
    print("=== Perbandingan ===")
    print(" ")
    print(f"Data ({len(data)} elemen): {data}")
    
    user_input = input("\nMasukkan angka yang dicari (atau 'q' untuk keluar): ")
    
    if user_input.lower() == 'q':
        print("Program selesai. Sampai jumpa!")
        break
    
    try:
        target = int(user_input)
    except ValueError:
        print("Mohon masukkan angka yang valid!")
        input("\nTekan Enter untuk coba lagi...")
        continue

    # --- Proses Linear Search ---
    langkah_linear = 0
    idx_linear = -1
    for i in range(len(data)):
        langkah_linear += 1
        if data[i] == target:
            idx_linear = i
            break

    # --- Proses Binary Search ---
    langkah_binary = 0
    idx_binary = -1
    low = 0
    high = len(data) - 1
    
    while low <= high:
        langkah_binary += 1
        mid = (low + high) // 2
        if data[mid] == target:
            idx_binary = mid
            break
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    # --- Output Perbandingan ---
    print("-" * 45)
    if idx_linear != -1:
        print(f"Hasil: Angka {target} ditemukan pada index {idx_linear}")
    else:
        print(f"Hasil: Angka {target} TIDAK ditemukan")
    
    print("-" * 45)
    print(f"Metode           | Jumlah Langkah")
    print(f"---------------------------------------------")
    print(f"Linear Search    | {langkah_linear} langkah")
    print(f"Binary Search    | {langkah_binary} langkah")
    print("-" * 45)
    
    if langkah_binary < langkah_linear:
        print(f"Kesimpulan: Binary Search lebih cepat {langkah_linear - langkah_binary} langkah!")
    elif langkah_binary == langkah_linear:
        print("Kesimpulan: Kedua metode membutuhkan langkah yang sama.")
    
    input("\nTekan Enter untuk mencari angka lain...")
