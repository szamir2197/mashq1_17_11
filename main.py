class RestoranMenyusi:
    def tayyorlash_vaqti(self):
        raise NotImplementedError

    def narx_hisoblash(self, miqdor):
        raise NotImplementedError

    def allergiya_tekshirish(self, ingredient):
        return False


class Ovqat(RestoranMenyusi):
    def __init__(self, nom, vaqt, narx, ingredientlar):
        self.nom = nom
        self.vaqt = vaqt
        self.narx = narx
        self.ingredientlar = ingredientlar

    def tayyorlash_vaqti(self):
        return self.vaqt

    def narx_hisoblash(self, miqdor):
        return self.narx * miqdor

    def allergiya_tekshirish(self, ingredient):
        return ingredient.lower() in self.ingredientlar


class Ichimlik(RestoranMenyusi):
    def __init__(self, nom, vaqt, narx):
        self.nom = nom
        self.vaqt = vaqt
        self.narx = narx

    def tayyorlash_vaqti(self):
        return self.vaqt

    def narx_hisoblash(self, miqdor):
        return self.narx * miqdor



class Desert(RestoranMenyusi):
    def __init__(self, nom, vaqt, narx):
        self.nom = nom
        self.vaqt = vaqt
        self.narx = narx

    def tayyorlash_vaqti(self):
        return self.vaqt

    def narx_hisoblash(self, miqdor):
        return self.narx * miqdor



menyu = [
    Ovqat("Palov", 40, 30000, ["guruch", "sabzi", "gosht"]),
    Ichimlik("Choy", 5, 5000),
    Desert("Tort", 15, 20000)
]


buyurtmalar = [
    (0, 2),  
    (1, 3),   
    (2, 1)   
]


umumiy_vaqt = 0
umumiy_narx = 0

for idx, miqdor in buyurtmalar:
    item = menyu[idx]

    umumiy_vaqt += item.tayyorlash_vaqti()
    umumiy_narx += item.narx_hisoblash(miqdor)

print("Umumiy vaqt:", umumiy_vaqt, "daq.")
print("Umumiy narx:", umumiy_narx, "so'm")

print("Palovda 'gosht' allergiya bormi?", menyu[0].allergiya_tekshirish("gosht"))
print("Choyda 'shakar' allergiya bormi?", menyu[1].allergiya_tekshirish("shakar"))
