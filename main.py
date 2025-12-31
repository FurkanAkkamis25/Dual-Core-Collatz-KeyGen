import time

def dual_collatz_keygen(seed, length):
    """
    Çift Motorlu (Dual-Stream) Collatz Algoritması
    """
    # 1. BAŞLANGIÇ (INITIALIZATION)
    # Motor 1: Klasik başlangıç
    n1 = seed
    # Motor 2: Seed üzerinden türetilen farklı bir başlangıç (farklılaşma için)
    n2 = seed + (seed // 2) + 7 
    
    binary_key = ""
    
    # 2. DÖNGÜ (LOOP) - İstenen uzunluğa kadar
    while len(binary_key) < length:
        
        # --- Motor A (Klasik Collatz: 3n + 1) ---
        if n1 % 2 == 0:
            n1 = n1 // 2
        else:
            n1 = 3 * n1 + 1
            
        # --- Motor B (Agresif Collatz: 5n + 1) ---
        if n2 % 2 == 0:
            n2 = n2 // 2
        else:
            n2 = 5 * n2 + 1
            
        # 3. KARIŞTIRMA (XOR MIXER)
        # İki motorun sonucunu XOR kapısına sokuyoruz
        mixed_val = n1 ^ n2
        
        # 4. BİT ÇIKARMA (BIT EXTRACTION)
        # Karışık sonucun mod 2'sini alıp anahtara ekle
        bit = str(mixed_val % 2)
        binary_key += bit
        
        # 5. DÖNGÜ KIRICI (CYCLE BREAKER)
        # Eğer sayılar 1'e dönerse (4-2-1 döngüsü), seed ve mevcut uzunlukla resetle
        if n1 == 1:
            n1 = seed + len(binary_key) + 123
        if n2 == 1:
            n2 = (seed * 2) + len(binary_key) + 321

    return binary_key

def bin_to_hex(binary_str):
    """Binary dizisini Hexadecimal formata çevirir"""
    # Binary string'i integer'a çevir, sonra hex'e çevir, '0x' kısmını at ve büyük harf yap
    hex_val = hex(int(binary_str, 2))[2:].upper()
    return hex_val

# --- KULLANICI ARAYÜZÜ (CONSOLE UI) ---
def main():
    print("\n... --- Dual-Core Collatz Anahtar Üreteci (Python) ---")
    print("... --- Geliştirilmiş Çift Akışlı Algoritma ---\n")
    
    try:
        # Kullanıcıdan Girdi Alma
        seed_input = int(input("Başlangıç sayısı (Seed) girin: "))
        length_input = int(input("Üretilecek bit uzunluğunu girin (örn: 64, 128, 256): "))
        
        print("\n[*] Algoritma başlatılıyor...")
        print("[*] Motor 1 (3n+1) ve Motor 2 (5n+1) senkronize ediliyor...")
        time.sleep(1) # İşlem yapıyormuş hissi vermek için kısa bir bekleme
        
        # Algoritmayı Çalıştır
        generated_binary = dual_collatz_keygen(seed_input, length_input)
        generated_hex = bin_to_hex(generated_binary)
        
        # Çıktıları Yazdır (Arkadaşının formatıyla birebir aynı)
        print(f"\n[+] Üretilen {length_input} Bitlik Anahtar (Binary):")
        print(generated_binary)
        
        print(f"\n[+] Anahtar (Hex Formatı):")
        print(generated_hex)
        print("\n--------------------------------------------------")
        print("İşlem başarıyla tamamlandı.")
        
    except ValueError:
        print("\n[!] Hata: Lütfen geçerli bir sayı giriniz!")

if __name__ == "__main__":
    main()