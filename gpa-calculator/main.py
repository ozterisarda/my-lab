import time
def lister(a,b,c):
    ders = []
    ders.append(a)
    ders.append(b)
    ders.append(c)
    return ders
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
        harfnotu = input("Dersin harf notunu giriniz (AA, BA, BB, CB, CC, DC, DD, FF): ") 
        if harfnotu.lower().strip() not in harfler:
            print("Lütfen geçerli bir harf notu giriniz.")
            continue
        dersler.append(lister(dersadi,kredi,harfnotu))
        print()
        break

def hesaplayici():
    print("Hesaplanıyor...")
    time.sleep(1)
    for a in dersler:
        puan = 0
        if a[2].lower() == "aa":
            puan = 4
        elif a[2].lower() == "ba":
            puan = 3.5
        elif a[2].lower() == "bb":
            puan = 3
        elif a[2].lower() == "cb":
            puan = 2.5
        elif a[2].lower() == "cc":
            puan = 2
        elif a[2].lower() == "dc":
            puan = 1.5
        elif a[2].lower() == "dd":
            puan = 1
        elif a[2].lower() == "ff":
            puan = 0
        a[0] = puan

    notes = []
    krediler = []
    for b in dersler:
        note = b[0] * b[1]
        notes.append(note)
    for c in dersler:
        krediler.append(c[1])
    toplam = sum(notes)
    gpa = toplam / sum(krediler)
    print(gpa)
def dersgoruntuleme():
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
    


    