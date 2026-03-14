import time
number = False
harf_notu_tablosu = {
    "aa":4,
    "ba":3.5,
    "bb":3,
    "cb":2.5,
    "cc":2,
    "dc":1.5,
    "dd":1,
    "ff":0
}

dersler = []
def dersgiris():
    harfler = ["aa", "ba", "bb", "cb", "cc", "dc", "dd", "ff"]
    while True:
        dersadi = input("Ders adı giriniz: ")
        try:
            kredi = int(input("Dersin kredisini giriniz: "))
        except ValueError:
            print("Lütfen geçerli bir kredi giriniz.")
            continue
        if kredi < 0:
            print("Lütfen geçerli bir kredi giriniz.")
            continue
        harfnotu = input("Dersin harf notunu giriniz (AA, BA, BB, CB, CC, DC, DD, FF): ") 
        if harfnotu.lower().strip() not in harfler:
            print("Lütfen geçerli bir harf notu giriniz.")
            continue
        dersler.append([dersadi,kredi,harfnotu])
        print()
        break

def hesaplayici():
    global number
    print("Hesaplanıyor...")
    time.sleep(1)
    number = True
    for a in dersler:
        harf_notu = a[2].lower()
        puan = harf_notu_tablosu.get(harf_notu, None)
        a[2] = puan
    notes = []
    krediler = []
    for b in dersler:
        note = b[2] * b[1]
        notes.append(note)
    for c in dersler:
        krediler.append(c[1])
    toplam = sum(notes)
    try:
        gpa = toplam / sum(krediler)
    except ZeroDivisionError:
        gpa = 0
    print(gpa)

def dersgoruntuleme():
    global number
    if number == True:
        ters_tablo = {v: k for k, v in harf_notu_tablosu.items()}
        for b in dersler:
            puan_notu = b[2]
            point = ters_tablo.get(puan_notu, None)
            b[2] = point
        number = False
    while True:
        if len(dersler) != 0:
            a = 0
            for ders in dersler:
                a += 1
                print(str(a)+". Ders")
                print("Ders adı: "+ders[0])
                print("Kredisi: "+str(ders[1]))
                print("Harf notu: "+ders[2].upper())
                print()
        else:
            print("Lütfen önce ders ekleyiniz.")
            time.sleep(3)
            
            break
        giris1 = input("Ders silmek için 1'e, Çıkmak için 2'ye basınız: ")
        if giris1 == "1":
            try:
                giris2 = int(input("Silmek istediğiniz ders numarasını yazınız: "))
            except ValueError:
                print("Lütfen geçerli bir numara giriniz.")
                continue
            try:
                del dersler[giris2-1]
                print()
                if len(dersler) != 0:
                    continue
                else:
                    print("Gösterilecek başka ders yok.")
                    break
            except IndexError:
                print("Lütfen geçerli bir numara giriniz.")
        elif giris1 == "2":
            break
    


        

print("GANO Hesaplayıcıya hoş geldiniz.")
while True:
    
    time.sleep(1)
    print("-------------------------------")
    print("Ders eklemek için 1'e, GANO'nuzu hesaplamak için 2'ye,")
    print("Dersleri görüntülemek için 3'e, Çıkmak için 4'e basınız.")
    print("-------------------------------")
    secim = input(": ")
    print()
    if secim == "1":
        dersgiris()
    elif secim == "2":
        if len(dersler) != 0:
            hesaplayici()
        else:
            print("Lütfen önce ders ekleyiniz.")
            time.sleep(1)
            continue
            
    elif secim == "4":
        print("Çıkılıyor...")
        time.sleep(2)
        break
    elif secim == "3":
        dersgoruntuleme()
    print("-------------------------------")
    


    