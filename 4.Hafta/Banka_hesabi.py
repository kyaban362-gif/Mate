class Banka_Hesabi:
    def __init__(self, hesap_sahibi, bakiye=0):
        self.hesap_sahibi = hesap_sahibi
        self.bakiye = bakiye

    def para_yatir(self, yatirilan_tutar):
        self.bakiye += yatirilan_tutar
        print(f"{yatirilan_tutar} TL yatirildi. Guncel bakiye {self.bakiye} TL")


    def para_cek(self,cekilen_tutar):
        if self.bakiye >= cekilen_tutar:
            self.bakiye -= cekilen_tutar
            print(f"{cekilen_tutar} TL cekildi. Guncel bakiye: {self.bakiye} TL")
        else:
            print("Yetersiz bakiye!")

hesap = Banka_Hesabi("Kadriye YABAN")
hesap.para_yatir(500)
hesap.para_cek(200)
hesap.para_cek(400)


