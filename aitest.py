import random
import readchar
from blessed import Terminal


class Tren:
    def __init__(self, duraklar, hat=None, vagon=None, tren=None, yolcu=None):
        self.duraklar = duraklar
        self.hat = hat
        self.tren = tren
        self.yolcu = yolcu
        self.index = 0

    def tren_olustur(self, vagon, yolcu, tren):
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
        return tren1, tren2, tren3, tren4

    def sonraki_durak(self):
        durak = self.duraklar[self.index]
        if self.index < len(self.duraklar) - 1:
            self.index += 1
        return durak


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

          #  print(term.move_xy(2, 2 + adet * 2))
           # term.inkey()


if __name__ == "__main__":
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

    trenler = [Tren(duraklar, hat=hat) for hat, duraklar in hatlar.items()]

    while True:
        key = readchar.readchar()
        if key == " ":
            for t in trenler:
                print(f"{t.hat} -> Siradaki durak: {t.sonraki_durak()}")
        elif key.lower() == "q":
            break
