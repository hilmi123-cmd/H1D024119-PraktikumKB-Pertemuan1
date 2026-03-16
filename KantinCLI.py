import pandas as pd
from colorama import Fore, Style, init
import datetime

init(autoreset=True)

daftar_menu = [
    {"ID": 1, "Nama": "Nasi Goreng Ayam", "Harga": 25000},
    {"ID": 2, "Nama": "Mie Ayam Pangsit", "Harga": 18000},
    {"ID": 3, "Nama": "Ayam Geprek Pedas", "Harga": 20000},
    {"ID": 4, "Nama": "Es Teh Manis", "Harga": 5000}
]

def main():
    print(f"{Fore.CYAN}{Style.BRIGHT}=== WELCOME TO SMART KANTIN ==={Style.RESET_ALL}")
    
    df_menu = pd.DataFrame(daftar_menu)
    print(df_menu.to_string(index=False))
    print("-" * 35)

    try:
        pilihan_id = int(input(f"{Fore.YELLOW}Masukkan ID Makanan: "))
        jumlah = int(input(f"{Fore.YELLOW}Mau beli berapa porsi? "))

        pesanan = None
        for item in daftar_menu:
            if item["ID"] == pilihan_id:
                pesanan = item
                break

        if pesanan:
            total_harga = pesanan["Harga"] * jumlah
            
            print(f"\nMemproses pesanan: {pesanan['Nama']}...")
            
            if total_harga >= 50000:
                diskon = 0.1 * total_harga
                total_akhir = total_harga - diskon
                status_promo = f"{Fore.GREEN}Dapat Diskon 10%!"
            else:
                total_akhir = total_harga
                status_promo = "Harga Normal"

            waktu = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"\n{Fore.MAGENTA}--- STRUK PEMBAYARAN ({waktu}) ---")
            print(f"Item        : {pesanan['Nama']} x{jumlah}")
            print(f"Total Awal  : Rp{total_harga}")
            print(f"Promo       : {status_promo}")
            print(f"{Fore.WHITE}{Style.BRIGHT}Total Bayar : Rp{total_akhir}")
            print(f"{Fore.MAGENTA}----------------------------------")
        else:
            print(f"{Fore.RED}Maaf, ID menu tidak ditemukan.")

    except ValueError:
        print(f"{Fore.RED}Input Error! Gunakan angka saja untuk ID dan Jumlah.")

if __name__ == "__main__":
    main()