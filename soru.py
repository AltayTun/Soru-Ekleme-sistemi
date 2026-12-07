import random

dizi = []

def soru_ekleme():
    kac_soru = int(input("Kaç sory gireceksiniz:"))
    for index, i in enumerate(range(1, kac_soru + 1), start=1):
        soru_girimi = input(f"{index}.Soru giriniz:")
        idi = random.randint(100, 200)
        dogru_cevap = input("Dogru cevabi giriniz:")
        A = input("Şık giriniz")
        B = input("Şık giriniz")
        C = input("Şık giriniz")
        D = input("Şık giriniz")
        E = input("Şık giriniz")
        sorular = {
            "id": idi,
            "soru": soru_girimi,
            "dogru": dogru_cevap,
            "A": A,
            "B": B,
            "C": C,
            "D": D,
            "E": E
        }
        dizi.append(sorular)

def soru_silme():
    if len(dizi) == 0:
        print("Silinecek soru yok.")
    for diz in dizi:
        print(diz['id'])
    secim = int(input("Silmek istediğiniz id giriniz: "))
    if secim == diz['id']:
        
        for diz in dizi:
            if secim == diz['id']:
                dizi.remove(diz)
                print("Soru silindi")
    else:
        print("ID bulunamadı")

def soru_havuzu():
    if not dizi:
        return
    for diz in dizi:
        print(f"{diz['id']}")
    secim = int(input("Seçmek istediğiniz id girini:"))
    for diz in dizi:
        if secim == diz['id']:
            print(f"{diz['soru']}")
            print(f"A: {diz['A']}")
            print(f"B: {diz['B']}")
            print(f"C: {diz['C']}")
            print(f"D: {diz['D']}")
            print(f"E: {diz['E']}")
            siklar = input("Lutfen cevabi girinjz")
            if siklar.upper() == diz['dogru'].upper():
                print("Dogru")
            else:
                print("yanlış")
            break

def kullanici():
    while True:
        print("Sinava hosgeldiniz")
        girim = input("Hangi sifatla giris yapicaksiniz").upper()
        if girim == "ÖĞRETMEN" or girim == "OGRETMEN":
            islem = input("Yapmak istediğiniz işlemi giriniz (Ekleme/Silme):").upper()
            if islem == "EKLEME" or islem == "EKLE":
                soru_ekleme()
            elif islem == "SİLME" or islem == "SILME" or islem == "SİL" or islem == "SIL":
                soru_silme()
        elif girim == "ÖĞRENCİ" or girim == "OGRENCI" or girim == "ÖĞRENCI":
            soru_havuzu()
        else:
            break

kullanici()
