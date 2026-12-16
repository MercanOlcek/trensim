from blessed import Terminal


def cizgileri_spawnla(adet=4, uzunluk=100):
    term = Terminal()

    with term.fullscreen(), term.hidden_cursor():
        for i in range(adet):
            y = 2 + i * 4 # 2+ en üstten 2 boşluk bırakarak başlatır , i sayaç,*2 her çizgi arasındaki boşluk
            print(term.move_xy(2, y) + term.cyan(f"Hat {i + 1}: ") + term.yellow("-" * uzunluk))

        print(term.move_xy(2, 2 + adet * 2) ) 
        term.inkey()


if __name__ == "__main__":
    cizgileri_spawnla(adet=4, uzunluk=100)

#2: Yine sol kenardan 2 karakter içeriden (x = 2) başlamak için.
#2 + adet * 2: Çizgilerin bittiği satırın altına inmek için kullanılan formüldür.
#wroted my Mercan Ölçek no vibeCoding
