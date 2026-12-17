# commit mesajı: "feat: while ile basit ATM menüsü"

def atm():
    bakiye = 1000

    while True:
        print("\n1) Bakiye görüntüle")
        print("2) Para çek")
        print("3) Para yatır")
        print("4) Çıkış")

        secim = input("Seçiminiz: ")

        if secim == "1":
            print(f"Bakiye: {bakiye} TL")

        elif secim == "2":
            miktar = input("Çekilecek miktar: ")
            if not miktar.isdigit() or int(miktar) <= 0:
                print("Geçersiz miktar.")
                continue
            miktar = int(miktar)
            if miktar > bakiye:
                print("Yetersiz bakiye.")
            else:
                bakiye -= miktar
                print(f"{miktar} TL çekildi. Yeni bakiye: {bakiye} TL")

        elif secim == "3":
            miktar = input("Yatırılacak miktar: ")
            if not miktar.isdigit() or int(miktar) <= 0:
                print("Geçersiz miktar.")
                continue
            bakiye += int(miktar)
            print(f"Yeni bakiye: {bakiye} TL")

        elif secim == "4":
            print("İyi günler!")
            break

        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    atm()