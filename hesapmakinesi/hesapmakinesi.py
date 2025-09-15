import math

class HesapMakinesi:
    def __init__(self):
        print("Hesap Makinesi Başladı")
        self.hafiza = 0         
        self.son_sonuc = None   

    # islemler
    def toplama(self, a, b): return a + b
    def cikarma(self, a, b): return a - b
    def carpma(self, a, b): return a * b

    def bolme(self, a, b):
        if b == 0:
            return "Hata: Sıfıra bölünemez"
        return a / b

    def us_alma(self, a, b): return a ** b

    def karekok(self, a):
        if a <= 0:
            return "Poizif sayı giriniz"
        return math.sqrt(a)

    def kok_alma(self, a, b):
        if b <= 0:
            return "Pozitif sayı giriniz"
        if a < 0 and b % 2 == 0:
            return "Negatif sayının çift dereceli kökü alınamaz"
        return a ** (1 / b)

    def yuzde(self, a, b):
        return (a * b) / 100

    
    def sonucu_hafizaya_ekle(self, sonuc):
        if isinstance(sonuc, (int, float)):
            self.hafiza += sonuc
            self.son_sonuc = sonuc

    def hafizayi_sifirla(self):
        self.hafiza = 0
        self.son_sonuc = None


hesap = HesapMakinesi()

while True:
    print("\n-- HESAP MAKİNESİ --")
    print("1) Toplama")
    print("2) Çıkarma")
    print("3) Çarpma")
    print("4) Bölme")
    print("5) Üs alma")
    print("6) Karekök")
    print("7) Kök alma")
    print("8) Yüzde hesaplama")
    print("9) Grand Total (Hafızadaki toplam)")
    print("10) Hesap makinesini sıfırla")
    print("0) Çıkış")

    secim = input("Seçiminiz: ")

    if secim == "0":
        print("Çıkılış yaptınız")
        break

    # Toplam sonuc
    if secim == "9":
        print("Hafızadaki toplam :", hesap.hafiza)
        continue

    # Hafızayı sıfırla
    if secim == "10":
        hesap.hafizayi_sifirla()
        print("Hafıza sıfırlandı.")
        continue

    # karekok
    if secim in ["6"]:
        giris = input("Sayı giriniz (veya 'ans'): ")
        try:
            sayi = hesap.son_sonuc if giris.lower() == "ans" else float(giris)
        except ValueError:
            print("Sayısal değer giriniz")
            continue
        sonuc = hesap.karekok(sayi)
        print("Sonuç:", sonuc)
        hesap.sonucu_hafizaya_ekle(sonuc)
        continue

    
    if secim in ["1","2","3","4","5","7","8"]:
        giris1 = input("1. sayıyı giriniz: ")
        giris2 = input("2. sayıyı giriniz: ")
        try:
            if giris1.lower() == "ans":
              a = hesap.son_sonuc
            else:
              a = float(giris1)

            if giris2.lower() == "ans":
                b = hesap.son_sonuc
            else:
                b = float(giris2)
        except ValueError:
            print("Sayısal değer giriniz")
            continue

        if secim == "1": sonuc = hesap.toplama(a,b)
        elif secim == "2": sonuc = hesap.cikarma(a,b)
        elif secim == "3": sonuc = hesap.carpma(a,b)
        elif secim == "4": sonuc = hesap.bolme(a,b)
        elif secim == "5": sonuc = hesap.us_alma(a,b)
        elif secim == "7": sonuc = hesap.kok_alma(a,b)
        elif secim == "8": sonuc = hesap.yuzde(a,b)
        else: sonuc = "Geçersiz seçim!"

        print("Sonuç:", sonuc)
        hesap.sonucu_hafizaya_ekle(sonuc)
    else:
        print("Geçersiz seçim yaptınız. Lütfen 0-10 arası geçerli bir seçenek giriniz.")
