#nama program :benary Search
#nim : 301250033
#nama : Muhamad Fadil Almubarok Khalili
#tanggal : 03-mei-2026
#nama file : BinarySearch_301250033_MuhamadFadilAlmubarokKhalili_tugas_algo2_03052026.py

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Data Binary Search harus terurut
data = [5, 6, 8, 9, 11, 12, 14, 17, 18, 20, 22, 25, 27, 29, 31, 33, 35, 40, 45, 50]

while True:
    clear_screen()
    print("=== Program Binary Search ===")
    print(" ")
    print("Data Terurut:", data)
    
    target_input = input("\nMasukkan angka yang dicari (atau ketik 'exit' untuk keluar): ")
    
    if target_input.lower() == 'exit':
        print("Terima kasih!")
        break

    target = int(target_input)
    low = 0
    high = len(data) - 1
    langkah = 0
    ditemukan = False

    while low <= high:
        langkah += 1
        mid = (low + high) // 2
        if data[mid] == target:
            print(f"Data ditemukan pada index {mid}")
            ditemukan = True
            break
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    if not ditemukan:
        print("Data tidak ditemukan")
    
    print("Jumlah langkah:", langkah)
    input("\nTekan Enter untuk lanjut...")
