import random
i = 0

class Ocalaly():
    def __init__(self,imie,zdrowie,glod,energia,amunicja):
        self.imie = imie
        self.zdrowie = 100
        self.glod = 0
        self.energia = 100
        self.amunicja = 10

    def jedz(self,glod,ilosc_jedzenia,ilosc_wody):
        if glod >= 30:
            glod -= 30
        else:
            glod = 0
        ilosc_jedzenia -= 1
        ilosc_wody -= 1

    def odpocznij(self,energia):
        energia += 30

    def atakuj(self,amunicja):
        amunicja -= 2

    def pokaz_status(self,zdrowie,glod,energia,amunicja):
        print(f"Postać ma {zdrowie} zdrowia, {glod} głodu, {energia} energii oraz {amunicja} amunicji")

class Oboz():
    def __init__(self,lista_ocalalych,ilosc_jedzenia,ilosc_wody,ilosc_paliwa,poziom_zagrozenia):
        self.lista_ocalalych = []
        self.ilosc_jedzenia = 100
        self.ilosc_wody = 100
        self.ilosc_paliwa = 100
        self.poziom_zagrozenia = 0

    def dodaj_ocalalego(self):
        imie = input("Jakie jest imie ocalałego?: ")
        nowy_ocalaly = Ocalaly(imie,100,0,100,10)
        self.lista_ocalalych.append(nowy_ocalaly)

    def pokaz_ocalalych(self):
        for i in range(len(self.lista_ocalalych)):
            print(self.lista_ocalalych[i])
            i += 1
        i = 0

    def zbierz_zasoby(self,ilosc_jedzenia):
        ilosc_zasobow = random.randint(1,10)
        ilosc_jedzenia += ilosc_zasobow

    def atak_zombie(self,poziom_zagrozenia):
        poziom_ataku = random.randint(1,100)
        poziom_zagrozenia = poziom_ataku

    def sprawdz_stan(self,zdrowie,glod):
        if glod >= 0 or zdrowie >= 0:
            print("Ktoś umarł")
        else:
            print("Nikt nie umarł")

oboz1 = Oboz(0,100,100,100,0)
ocalaly1 = Ocalaly("Ocalaly",100,0,100,10)

while True:
    print("Co chcesz zrobic?")
    print("1 - Dodać ocalałego")
    print("2 - Pokazać ocalałych")
    print("3 - Nakarmić ocalałego")
    print("4 - Zaatakować zombie")
    print("5 - Odpocząć")
    print("6 - Zebrać zasoby")
    print("7 - Sprawdzić stan ocalałych")
    print("8 - Wyjście")
    wybor = int(input("Co robisz?: "))

    if wybor == 1:
        oboz1.dodaj_ocalalego()
    elif wybor == 2:
        oboz1.pokaz_ocalalych()
    elif wybor == 3:
        ktory_ocalaly = int(input("Którego ocalałego chcesz nakarmić? "))
        ocalaly1.lista_ocalalych[ktory_ocalaly - 1].jedz()
    elif wybor == 4:
        ocalaly1.atakuj(10)



