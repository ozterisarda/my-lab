class Menu():
    def __init__(self, options):
        self.options = options
    def run(self):
        while True:
            print("--------------")
            for key, (text, fonk) in self.options.items():
                print(f"{key} - {text}")
            secim = input("Seçim: ")
            print("--------------")
            if secim in self.options:
                action = self.options[secim][1]
                result = action()
                print(f"action çağrıldı, result: {result}"+self.options["0"][0])
                if result == "cik":
                    break
                input("Devam etmek için Enter'a basınız.")
    def help(self):
        print("Menü oluşturmak için menu_1 = Menu({key: (text, fonk)})")
        print("Menu'yü çalıştırmak için run()")