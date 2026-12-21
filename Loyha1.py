import math

class Maqsad:
    def __init__(self, nomi, summa, oylik_jamgarma):
        self.nomi = nomi
        self.summa = summa
        self.oylik_jamgarma = oylik_jamgarma

    def hisobla(self):
        if self.oylik_jamgarma <= 0:
            return None
        return math.ceil(self.summa / self.oylik_jamgarma)

    def chiqar(self):
        oy = self.hisobla()
        print("\nMaqsad:", self.nomi)
        print("Kerakli summa:", self.summa, "so'm")
        print("Oylik jamg'arma:", self.oylik_jamgarma, "so'm")
        if oy is None:
            print("Jamg'arma 0 dan katta bo'lishi kerak.")
        else:
            print("Erishish vaqti:", oy, "oy")
        self.bir_oylik_natija()

    def bir_oylik_natija(self):
        jami = self.oylik_jamgarma
        print("Bir oyda yig'iladi:", jami, "so'm")
        print("Bir yilda yig'iladi:", jami * 12, "so'm")
        return jami


def son_ol(matn):
    while True:
        try:
            qiymat = float(input(matn))
            if qiymat <= 0:
                print("Qiymat 0 dan katta bo'lishi kerak.")
                continue
            return qiymat
        except ValueError:
            print("Iltimos, son kiriting.")


def maqsad_yarat():
    nomi = input("Maqsad nomini kiriting: ").strip()
    while not nomi:
        print("Maqsad nomi bo'sh bo'lmasin.")
        nomi = input("Maqsad nomini kiriting: ").strip()
    summa = son_ol("Kerakli summani kiriting: ")
    oylik = son_ol("Oylik jamg'armani kiriting: ")
    return Maqsad(nomi, summa, oylik)


def maqsadlar_royxati(maqsadlar):
    if not maqsadlar:
        print("\nMaqsadlar mavjud emas.")
        return
    print("\nBarcha maqsadlar:")
    for raqam, maqsad in enumerate(maqsadlar, start=1):
        print(raqam, "-", maqsad.nomi)
        maqsad.chiqar()


def menyu():
    maqsadlar = []
    while True:
        print("\n===== JAMG'ARMA REJASI =====")
        print("1. Yangi maqsad qo'shish")
        print("2. Maqsadlar ro'yxatini ko'rish")
        print("3. Dasturdan chiqish")
        tanlov = input("Tanlovni kiriting: ").strip()
        if tanlov == "1":
            yangi = maqsad_yarat()
            maqsadlar.append(yangi)
            print("\nMaqsad qo'shildi.")
            yangi.chiqar()
        elif tanlov == "2":
            maqsadlar_royxati(maqsadlar)
        elif tanlov == "3":
            print("Dastur tugadi.")
            break
        else:
            print("Noto'g'ri tanlov.")


if __name__ == "__main__":
    menyu()