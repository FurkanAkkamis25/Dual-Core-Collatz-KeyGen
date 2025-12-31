# 🚀 Dual-Core Collatz Entropy Generator

> **Deterministik Kaos ve Çift Akışlı (Dual-Stream) Algoritma ile Yüksek Entropili Anahtar Üretimi**

![Project Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Language](https://img.shields.io/badge/Language-Python_3.x-blue)
![Algorithm](https://img.shields.io/badge/Algorithm-Dual_Collatz_XOR-orange)

## 📖 Proje Hakkında

Bu proje, matematik dünyasının ünlü **Collatz Sanrısı (3n+1)** problemini temel alarak, kriptografik amaçlı **Pseudo-Random (Sözde Rastgele)** bit dizileri üretmek için geliştirilmiştir.

Standart Collatz uygulamalarından farklı olarak, bu proje **"Dual-Stream Architecture" (Çift Akışlı Mimari)** kullanır. Birbirinden bağımsız çalışan iki farklı kaotik matematiksel motor ($3n+1$ ve $5n+1$), lojik kapılar (XOR) üzerinden çarpıştırılarak tahmin edilebilirliği (predictability) en aza indirir ve entropiyi (rastgelelik seviyesini) maksimize eder.

---

## ⚙️ Teknik Özellikler ve Farklılıklar

Bu algoritma, klasik lineer anahtar üreteçlerine kıyasla aşağıdaki geliştirmeleri içerir:

### 1. Çift Motorlu Kaos (Dual-Engine Chaos)
Standart uygulamalar tek bir sayı dizisi kullanırken, bu sistem iki paralel motor çalıştırır:
* **Engine A (Standart):** Klasik $n/2$ veya $3n+1$ kuralını uygular.
* **Engine B (Agresif):** Daha hızlı büyüme eğilimi gösteren $n/2$ veya $5n+1$ varyasyonunu uygular.

### 2. XOR Karıştırma (Bitwise Mixing)
İki motordan elde edilen değerler doğrudan kullanılmaz. Her adımda iki motorun çıktısı **XOR (Exclusive OR)** işlemine tabi tutulur. Bu, kaynaklardan biri tahmin edilse bile sonucun güvenliğini koruyan bir maskeleme katmanı oluşturur.

### 3. Dinamik Kısırdöngü Kırıcı (Smart Cycle Breaker)
Collatz dizisinin doğası gereği oluşabilecek `4-2-1` döngüsü tespit edildiğinde, sistem `Seed + Mevcut_Uzunluk` formülüyle dinamik bir "sıçrama" (jump) yaparak döngüyü kırar ve benzersiz bit üretimine devam eder.

---

## 🛠️ Algoritma Mantığı (Matematiksel Model)

Algoritma her adımda ($t$) aşağıdaki sözde kodu (pseudo-code) uygular:

1.  **Girdi:** Kullanıcıdan $Seed$ ($S$) alınır.
    * $N_1 = S$
    * $N_2 = S + (S / 2) + \text{offset}$
2.  **Dönüşüm:**
    * Eğer $N_1$ tek ise: $N_1 = 3N_1 + 1$
    * Eğer $N_2$ tek ise: $N_2 = 5N_2 + 1$ (Kaos Katsayısı Artırılmış)
3.  **Karıştırma:**
    * $M = N_1 \oplus N_2$ ($\oplus$ = XOR İşlemi)
4.  **Çıktı:**
    * $Bit = M \mod 2$

---

## 💻 Kurulum ve Kullanım

Projeyi çalıştırmak için bilgisayarınızda **Python 3.x** yüklü olması yeterlidir. Ekstra bir kütüphane kurulumu gerektirmez.

1.  Terminal veya Komut İstemi'ni açın.
2.  Dosyanın bulunduğu dizine gidin.
3.  Aşağıdaki komutu çalıştırın:

```bash
python collatz_keygen.py
