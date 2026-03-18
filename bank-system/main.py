hesaplar = []
def hesap_acma_menusu():
    hesap = {}
    flag = True
    while flag == True:
        hesap_adi = input("Hesap adı giriniz(Çıkmak için 'quit'): ")
        if hesap_adi == "quit":
            flag = False
            break
        hesap["hesap adı"] = hesap_adi
        hesap_turu = int(input("Hesap türünüzü seçiniz(Vadeli için 1, Vadesiz için 2): "))
        if hesap_turu == 1:
            hesap["hesap türü"] = "vadeli"
        elif hesap_turu == 2:
            hesap["hesap türü"] = "vadesiz" 
        else:
            print("Geçersiz hesap türü.")
            continue
        if flag == True:
            hesap["hesap bakiyesi"] = 0
            hesaplar.append(hesap)
        flag = False

    print("Açılan hesap: ")
    for k, v in hesap.items():
            if type(v) != int and type(v) != float and (v == "vadeli" or v == "vadesiz"):
                print(k.title()+": "+v.title())
            elif v != "vadeli" and v != "vadesiz" and type(v) != int and type(v) != float:
                print(k.title()+": "+v)
            else:
                print(k.title()+": "+str(v))
    input("Devam etmek için enter'a basınız: \n")

def hesap_goruntuleme():
    sira = 0
    for bu_hesap in hesaplar:
        sira += 1
        print(str(sira)+". Hesap")
        for k, v in bu_hesap.items():
            if type(v) != int and type(v) != float and (v == "vadeli" or v == "vadesiz"):
                print(k.title()+": "+v.title())
            elif v != "vadeli" and v != "vadesiz" and type(v) != int and type(v) != float:
                print(k.title()+": "+v)
            else:
                print(k.title()+": "+str(v))
    para_menusu()
def para_yatirma(ad):
    miktar = int(input("Yatımak istediğiniz miktarı giriniz: "))
    ad["hesap bakiyesi"] += miktar
    print("Mevcut bakiye: "+str(ad["hesap bakiyesi"]))
def para_cekme(ad):
    miktar = int(input("Çekmek istediğiniz miktarı giriniz(Mevcut bakiye: "+str(ad["hesap bakiyesi"])+"): "))
    if miktar <= ad["hesap bakiyesi"]:
        ad["hesap bakiyesi"] -= miktar
        print("Mevcut bakiye: "+str(ad["hesap bakiyesi"]))
    elif miktar <= 0:
        print("Lütfen geçerli bir miktar giriniz.")
    else:
        print("Yetersiz bakiye.")
        print("Mevcut bakiye: "+str(ad["hesap bakiyesi"]))

def para_menusu():
    secim = input("İşlem yapacağınız hesap adını giriniz: ")
    for hesap1 in hesaplar:
        if secim in hesap1.values():
            while True:
                secim = input("Para yatırmak için 1'e, Para çekmek için 2'ye, Çıkmak için 3'e basınız: ")
                if secim == "1":
                    para_yatirma(hesap1)
                elif secim == "2":
                    para_cekme(hesap1)
                elif secim == "3":
                    break
                else:
                    print("Geçersiz giriş.")

    
def menu():
    print("Bankamıza hoş geldiniz. Lütfen işlem seçiniz.")
    while True:
        menu_secim = input("Hesap açmak için 1'e, Hesaplarınızı incelemek için 2'ye, Çıkış yapmak için 3'e basınız: ")
        if menu_secim == "1":
            hesap_acma_menusu()
        elif menu_secim == "2":
            hesap_goruntuleme()
        elif menu_secim == "3":
            break
        else:
            print("Geçersiz giriş.")

menu()