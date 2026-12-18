import contextlib
import importlib
import io
import unittest
from unittest.mock import MagicMock, patch

import aitest
import train


class TrenTestleri(unittest.TestCase):
    def test_moduller_ice_aktarilirken_tus_beklenmez(self):
        with patch("readchar.readchar") as tus:
            importlib.reload(aitest)
            importlib.reload(train)
        tus.assert_not_called()

    def test_tren_atamalari(self):
        trenler = [{"numara": i} for i in range(4)]
        tren = aitest.Tren([], {}, *trenler)
        self.assertEqual(
            [tren.tren1, tren.tren2, tren.tren3, tren.tren4], trenler
        )

    def test_vagonlar_kapasite_sinirlarinda(self):
        kapasiteler = [
            [50, 48, 16, 22],
            [33, 44, 27, 19],
            [28, 30, 11, 12],
            [40, 41, 48, 32],
        ]
        for sinif in (aitest.Tren, train.Tren):
            trenler = sinif([]).tren_olustur()
            self.assertEqual(len(trenler), 4)
            for tren, sinirlar in zip(trenler, kapasiteler):
                self.assertEqual(len(tren["vagonlar"]), 4)
                for numara, sinir in enumerate(sinirlar, start=1):
                    self.assertTrue(1 <= tren["vagonlar"][f"vagon{numara}"] <= sinir)

    def test_olusturulan_trenler_nesneye_kaydedilir(self):
        tren = aitest.Tren([])
        self.assertEqual(
            tren.tren_olustur(),
            (tren.tren1, tren.tren2, tren.tren3, tren.tren4),
        )

    def test_duraklar_sirayla_ilerler_ve_sonlanir(self):
        tren = train.Tren(["A", "B"])
        self.assertEqual(tren.sonraki_durak(), "A")
        self.assertEqual(tren.sonraki_durak(), "B")
        self.assertIsNone(tren.sonraki_durak())
        self.assertIsNone(tren.sonraki_durak())
        self.assertEqual(tren.hangi_istasyon, 2)
        self.assertIsNone(train.Tren([]).sonraki_durak())

    def test_baslangic_istasyonu(self):
        tren = train.Tren(["A", "B"], hangi_istasyon=1)
        self.assertEqual(tren.sonraki_durak(), "B")
        for indeks in (-1, 3):
            with self.assertRaises(ValueError):
                train.Tren(["A", "B"], hangi_istasyon=indeks)

    def test_simulasyonlar_son_durakta_biter(self):
        for modul in (aitest, train):
            with self.subTest(modul=modul.__name__):
                cikti = io.StringIO()
                with patch.object(modul.readchar, "readchar", side_effect=[" "] * 6), \
                     patch.object(train.blessed, "cizgileri_spawnla"), \
                     contextlib.redirect_stdout(cikti):
                    modul.main()
                satirlar = cikti.getvalue().splitlines()
                self.assertEqual(len(satirlar), 24)
                self.assertIn("Yenikapi", satirlar[0])
                self.assertIn("Bostanci", satirlar[-1])

    def test_alakasiz_tuslar_ilerletmez_q_cikar(self):
        for modul in (aitest, train):
            with self.subTest(modul=modul.__name__):
                cikti = io.StringIO()
                with patch.object(modul.readchar, "readchar", side_effect=["x", "Q"]), \
                     patch.object(train.blessed, "cizgileri_spawnla"), \
                     contextlib.redirect_stdout(cikti):
                    modul.main()
                self.assertEqual(cikti.getvalue(), "")

    def test_cizim_imleci_hatlarin_altina_tasir(self):
        arayuz = importlib.import_module("testuı")
        for modul, ciz in (
            (arayuz, arayuz.cizgileri_spawnla),
            (train, train.blessed.cizgileri_spawnla),
        ):
            terminal = MagicMock()
            with patch.object(modul, "Terminal", return_value=terminal), \
                 contextlib.redirect_stdout(io.StringIO()):
                ciz(adet=4, uzunluk=10)
            self.assertEqual(
                terminal.move_xy.call_args_list[-1].args, (2, 18)
            )
            terminal.cbreak.assert_called_once()
            terminal.inkey.assert_called_once()


if __name__ == "__main__":
    unittest.main()
