import sqlite3
from datetime import datetime

# --- FONKSİYONLAR ---

def veritabani_hazirla():
    conn = sqlite3.connect('butce.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS islemler (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            baslik TEXT NOT NULL,
            miktar REAL NOT NULL,
            kategori TEXT,
            tarih TEXT,
            tip TEXT
        )
    ''')
    conn.commit()
    conn.close()

def islem_ekle(baslik, miktar, kategori, tip):
    conn = sqlite3.connect('butce.db')
    cursor = conn.cursor()
    tarih = datetime.now().strftime("%d-%m-%Y %H:%M")
    cursor.execute('''
        INSERT INTO islemler (baslik, miktar, kategori, tarih, tip)
        VALUES (?, ?, ?, ?, ?)
    ''', (baslik, miktar, kategori, tarih, tip))
    conn.commit()
    conn.close()

def verileri_listele():
    conn = sqlite3.connect('butce.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM islemler")
    satirlar = cursor.fetchall()
    
    print("\n" + "="*85)
    print(f"{'ID':<4} {'İşlem Başlığı':<20} {'Miktar':<10} {'Kategori':<12} {'Tip':<8} {'Tarih':<20}")
    print("-" * 85)
    for s in satirlar:
        print(f"{s[0]:<4} {s[1]:<20} {s[2]:<10.2f} {s[3]:<12} {s[5]:<8} {s[4]:<20}")
    print("="*85 + "\n")
    conn.close()

# --- ANA PROGRAM DÖNGÜSÜ ---

veritabani_hazirla()

while True:
    print("\n--- BÜTÇE TAKİP MENÜSÜ ---")
    print("1. Yeni İşlem Ekle")
    print("2. Tüm İşlemleri Listele")
    print("3. Çıkış")
    
    secim = input("Yapmak istediğiniz işlemi seçin (1/2/3): ")

    if secim == "1":
        baslik = input("İşlem adı (Örn: Kira): ")
        miktar = float(input("Miktar (Sayı girin): "))
        kategori = input("Kategori (Örn: Barınma): ")
        tip = input("Tip (Gelir/Gider): ")
        
        islem_ekle(baslik, miktar, kategori, tip)
        print("✔️ İşlem başarıyla kaydedildi!")

    elif secim == "2":
        verileri_listele()

    elif secim == "3":
        print("Programdan çıkılıyor... Hoşça kalın!")
        break
    
    else:
        print("❌ Geçersiz seçim! Lütfen 1, 2 veya 3 girin.")