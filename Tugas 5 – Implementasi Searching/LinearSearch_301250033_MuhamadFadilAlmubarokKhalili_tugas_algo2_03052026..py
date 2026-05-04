#nama program :Liner Search
#nim : 301250033
#nama : Muhamad Fadil Almubarok Khalili
#tanggal : 03-mei-2026
#nama file : LinearSearch_301250033_MuhamadFadilAlmubarokKhalili_tugas_algo2_03052026.py

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

data = [12, 5, 8, 20, 33, 17, 25, 40, 9, 14, 27, 31, 6, 50, 22, 18, 45, 11, 29, 35]

while True:
    clear_screen()
    print("=== Program Linear Search ===")
    print(" ")
    print("Data:", data)
    
    target_input = input("\nMasukkan angka yang dicari (atau ketik 'exit' untuk keluar): ")
    
    if target_input.lower() == 'exit':
        print("Terima kasih!")
        break

    target = int(target_input)
    ditemukan = False
    langkah = 0

    for i in range(len(data)):
        langkah += 1
        if data[i] == target:
            print(f"Data ditemukan pada index {i}")
            ditemukan = True
            break

    if not ditemukan:
        print("Data tidak ditemukan")
    
    print("Jumlah langkah:", langkah)
    input("\nTekan Enter untuk lanjut...")
