import random
import readchar


class Tren:
    def __init__(self, duraklar, hatlar=None, tren1=None, tren2=None,
                 tren3=None, tren4=None):
        self.duraklar = duraklar
        self.hatlar = hatlar
        self.tren1 = tren1
        self.tren2 = tren2
        self.tren3 = tren3
        self.tren4 = tren4


    def tren_olustur(self):
        tren1 = {
            "vagonlar": {
                "vagon1": random.randint(1, 50),
                "vagon2": random.randint(1, 48),
                "vagon3": random.randint(1, 16),
                "vagon4": random.randint(1, 22),
            }
        }
        tren2 = {
            "vagonlar": {
                "vagon1": random.randint(1, 33),
                "vagon2": random.randint(1, 44),
                "vagon3": random.randint(1, 27),
                "vagon4": random.randint(1, 19),
            }
        }
        tren3 = {
            "vagonlar": {
                "vagon1": random.randint(1, 28),
                "vagon2": random.randint(1, 30),
                "vagon3": random.randint(1, 11),
                "vagon4": random.randint(1, 12),
            }
        }
        tren4 = {
            "vagonlar": {
                "vagon1": random.randint(1, 40),
                "vagon2": random.randint(1, 41),
                "vagon3": random.randint(1, 48),
                "vagon4": random.randint(1, 32),
            }
        }
        self.tren1, self.tren2, self.tren3, self.tren4 = tren1, tren2, tren3, tren4
        return tren1, tren2, tren3, tren4


#class blessed:
   # def cizgileri_spawnla(self, adet=4, uzunluk=100):
        #term = Terminal()

       # with term.fullscreen(), term.hidden_cursor():
           # for i in range(adet): 
               # y = 2 + i * 4
                #print(
                   # term.move_xy(2, y)
                   # + term.cyan(f"Hat {i + 1}: ")
                  #  + term.yellow("-" * uzunluk)
             #   )

          # rint(term.move_xy(2, 2 + adet * 2))
           # term.inkey()


def main():
    hatlar = {
        "M2": [
            "Yenikapi",
            "Vezneciler",
            "Halic",
            "Sishane",
            "Taksim",
            "Osmanbey",
        ],
        "M4": [
            "Kadikoy",
            "Ayrilik Cesmesi",
            "Uskudar",
            "Altunizade",
            "Umraniye",
            "Dudullu",
        ],
        "M5": [
            "Uskudar",
            "Fistikagaci",
            "Baglarbasi",
            "Altunizade",
            "Kisikli",
            "Cekmekoy",
        ],
        "M8": [
            "Dudullu",
            "Huzur",
            "Parseller",
            "Kozyatagi",
            "Aysegul Kadin",
            "Bostanci",
        ],
    }
    tren_nerde = 0

    while tren_nerde < len(hatlar["M2"]):
        char=readchar.readchar()
        if char == " ":
            print(
                f"Tren1  M2 ->{hatlar ['M2'][tren_nerde]}\n"
                f"Tren2  M4 ->{hatlar ['M4'][tren_nerde]}\n"
                f"Tren3  M5 ->{hatlar ['M5'][tren_nerde]}\n"
                f"Tren4  M8 ->{hatlar ['M8'][tren_nerde]}\n"
        )
        tren_nerde +=1


if __name__ == "__main__":
    main()


#Mercan ölçek tarafından 2026 da yazılmıştır vibe kod kullanılmamıştır.
