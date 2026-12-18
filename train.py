import readchar
from blessed import Terminal
import random

class Tren:
    def __init__(self, duraklar, hat=None, vagon=None, tren=None,
                 yolcu=None, hangi_istasyon=0):
        if not 0 <= hangi_istasyon <= len(duraklar):
            raise ValueError("İstasyon indeksi durak listesi sınırları içinde olmalı.")
        self.duraklar = duraklar
        self.hat = hat
        self.vagon = vagon
        self.tren = tren
        self.yolcu = yolcu
        self.hangi_istasyon = hangi_istasyon

    def tren_olustur(self):
        tren1 = {"vagonlar": {
              "vagon1": random.randint(1, 50),
              "vagon2": random.randint(1, 48),
              "vagon3": random.randint(1, 16),
              "vagon4": random.randint(1, 22)}}
        tren2 = {"vagonlar": {
              "vagon1": random.randint(1, 33),
              "vagon2": random.randint(1, 44),
              "vagon3": random.randint(1, 27),
              "vagon4": random.randint(1, 19)}}
        tren3 = {"vagonlar": {
              "vagon1": random.randint(1, 28),
              "vagon2": random.randint(1, 30),
              "vagon3": random.randint(1, 11),
              "vagon4": random.randint(1, 12)}}
        tren4 = {"vagonlar": {
              "vagon1": random.randint(1, 40),
              "vagon2": random.randint(1, 41),
              "vagon3": random.randint(1, 48),
              "vagon4": random.randint(1, 32)}}

        return tren1, tren2, tren3, tren4

      
    def sonraki_durak(self):
        if self.hangi_istasyon >= len(self.duraklar):
            return None
        durak = self.duraklar[self.hangi_istasyon]
        self.hangi_istasyon += 1
        return durak


class blessed:
    @staticmethod
    def cizgileri_spawnla(adet=4, uzunluk=100):
        term = Terminal()

        with term.fullscreen(), term.hidden_cursor(), term.cbreak():
            for i in range(adet):
                # Üstten 2 satır boşluk; her hat arasında 4 satır.
                y = 2 + i * 4
                print(
                    term.move_xy(2, y)
                    + term.cyan(f"Hat {i + 1}: ")
                    + term.yellow("-" * uzunluk)
                )

            print(term.move_xy(2, 2 + adet * 4))
            term.inkey()
            # 2: Sol kenardan 2 karakter içeriden başlar.
            # 2 + adet * 4: Çizgilerin bittiği satırın altına iner.
            # wroted by Mercan Ölçek in 2026, no VibeCoding


def main():
    blessed.cizgileri_spawnla(adet=4, uzunluk=100)
 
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
    while any(t.hangi_istasyon < len(t.duraklar) for t in trenler):
        key = readchar.readchar()
        if key.lower() == "q":
            break
        if key == " ":
            for t in trenler:
                durak = t.sonraki_durak()
                if durak is not None:
                    print(f"{t.hat} -> Siradaki durak: {durak}")


if __name__ == "__main__":
    main()
