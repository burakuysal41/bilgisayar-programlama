# commit mesajı: "feat: while ve range ile asal sayıları bulma"

def asal_mi(sayi):
    if sayi < 2:
        return False

    for bolen in range(2, int(sayi ** 0.5) + 1):
        if sayi % bolen == 0:
            return False

    return True


def asal_sayilari_bul(sinir):
    asallar = []
    sayi = 2

    while sayi <= sinir:
        if asal_mi(sayi):
            asallar.append(sayi)
        sayi += 1

    return asallar


if __name__ == "__main__":
    sonuc = asal_sayilari_bul(30)
    print(f"2-30 arası asal sayılar: {sonuc}")