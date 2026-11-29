class Araba():
  
  def __init__(self, marka, model, yil):
    self.marka = marka
    self.model = model
    self.yil = yil

  def bilgi_ver(self):
    print(f"{self.marka}-{self.model}-{self.yil}")

araba1 = Araba("Lamborghini", "Huracan", 2014)
araba2 = Araba("Porsche", "Taycan", 2019)

araba1.bilgi_ver()
araba2.bilgi_ver()
