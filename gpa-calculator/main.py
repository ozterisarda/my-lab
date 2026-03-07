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
        break

def hesaplayici():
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

    


        


while True:
    print("GANO Hesaplayıcıya hoş geldiniz.")
    print("Ders eklemek için 1'e, GANO'nuzu hesaplamak için 2'ye, Çıkmak için 3'e basınız.")
    secim = input(": ")
    print()
    if secim == "1":
        dersgiris()
    elif secim == "2":
        hesaplayici()
    elif secim == "3":
        break
    


    