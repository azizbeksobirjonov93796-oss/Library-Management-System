class Kitob:
    def __init__(self, nom, muallif, yil):
        self.nom = nom
        self.muallif = muallif
        self.yil = yil

    def info(self):
        print("------ KITOB ------")
        print("Nomi:", self.nom)
        print("Muallif:", self.muallif)
        print("Nashr yili:", self.yil)
        print()

k1 = Kitob("Python", "Azizbek", 2025)
k2 = Kitob("Dasturlash", "Ali", 2023)
k3 = Kitob("Sun'iy Intellekt", "Vali", 2024)

k1.info()
k2.info()
k3.info()