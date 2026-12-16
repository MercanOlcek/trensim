import readchar
from blessed import Terminal
import random


class Tren:
    def __init__(self, duraklar , hat, vagon,tren,yolcu,hangi_istasyon ):
        self.duraklar=duraklar
        self.hat=hat
        self.tren=tren
        self.yolcu =yolcu
        self.hangi_istasyon=0
        
         
def tren(self, vagon, yolcu, tren):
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

      
    def sonraki_durak(self,hangi_istasyon):
        for durak in self.duraklar:
                key = readchar.readchar()
                if key == " ":
                self.hangi_istasyon +=1
                    print(f"Siradaki durak: {durak}")

class blessed: 
        def cizgileri_spawnla(adet=4, uzunluk=100):
            term = Terminal()
        
            with term.fullscreen(), term.hidden_cursor():
                for i in range(adet):
                    y = 2 + i * 4 # 2+ en üstten 2 boşluk bırakarak başlatır , i sayaç,*2 her çizgi arasındaki boşluk
                    print(term.move_xy(2, y) + term.cyan(f"Hat {i + 1}: ") + term.yellow("-" * uzunluk))
        
                print(term.move_xy(2, 2 + adet * 2) ) 
                term.inkey()
                #2: Yine sol kenardan 2 karakter içeriden (x = 2) başlamak için.
                #2 + adet * 2: Çizgilerin bittiği satırın altına inmek için kullanılan formüldür.
                #wroted by Mercan Ölçek in 2026, no VibeCoding
                
        
                       
if __name__ == "__main__":
    cizgileri_spawnla(adet=4, uzunluk=100)
 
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
    while True:
        t = Tren(duraklar)
        tamamlandi = t.sonraki_durak()
        if not tamamlandi:
            break
