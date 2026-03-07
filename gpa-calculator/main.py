harfler = ["a", "b", "c", "d", "f"]
dersler = []
def lister(a,b,c):
    ders = []
    ders.append(a)
    ders.append(b)
    ders.append(c)
    return ders

print("GPA hesaplayıcıya hoş geldiniz. Lütfen tüm derslerinizi giriniz ve bittiğini düşündüğünüzde bitti yazınız.")
while True:
    dersadi = input("Ders adınızı giriniz: ")
    if dersadi.lower() == "over":
        break
    harfnotu = input("Lütfen harf notu giriniz (A, B, C, D, F): ")
    
    if harfnotu.lower().strip() not in harfler:
        print("Geçersiz harf notu, lütfen tekrar deneyiniz.")
        continue
    
    kredi = int(input("Lütfen dersinizin kredisini giriniz: "))
    dersler.append(lister(harfnotu, kredi,dersadi))

print(dersler)

for a in dersler:
    puan = 0
    if a[0].lower() == "a":
        puan = 4
    elif a[0].lower() == "b":
        puan = 3
    elif a[0].lower() == "c":
        puan = 2
    elif a[0].lower() == "d":
        puan = 1
    elif a[0].lower() == "f":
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




