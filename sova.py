import datetime
import os
import platform

def baslat():
    os.system("clear")
    zaman = datetime.datetime.now().strftime("%H:%M:%S")
    print("="*50)
    print(f"      SOVA-AI CORE v1.0 | KONYA V-CLOUD 5G")
    print("="*50)
    print(f"[*] SISTEM SAATI   : {zaman}")
    print(f"[*] CIHAZ MODELI   : {platform.machine()}")
    print(f"[*] DURUM          : ONLINE")
    print("-"*50)
    print(">>> SOVA: Selam Enes! Core sistem hazir.")
    print(">>> SOVA: Su an Konya sunucusu uzerinden")
    print(">>>       tum verileri islemeye hazirim.")
    print("="*50)

if __name__ == "__main__":
    baslat()
