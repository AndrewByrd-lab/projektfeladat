import matplotlib.pyplot as plt
import statistics

adatFajlUtvonal = "data.csv"


#**********************
#*   Fájlműveletek    *
#**********************


def adatFajlBeolvasas(utvonal):
  print("Forrásfájl beolvasása...")
  try: 
    return open(utvonal, "r", encoding="cp1250")
  except FileNotFoundError: # Fájl nem található hiba kezelése.
    print("A fájl nem található.")
  except: # Minden más hiba kezelése.
    print("Hiba a fájl megnyitásakor.")

  return None


def abszolutUtvonal():
  print("Kérem adja meg a file abszolút útvonalát.")
  print("Kilépéshez írja be, hogy 'q'.")
  print("Példa: C:\\Projektfeladatok\\Madaras_Andras-IDDLNU\\data.csv")
  utvonal = input()
  if utvonal == "q": # Forced kilépés.
    exit(-1)
  
  if utvonal[-4:] != ".csv": # Ha csak a tartalmazó mappa útvonalát adja meg a user, akkor a progi hozzáteszi a fájl nevét.
    utvonal += "data.csv" 

  adatFajlBeolvasas(utvonal)


#***********************
#* Adatok feldolgozása *
#***********************


def adatBetoltes(adatFajl):
  sorok = adatFajl.readlines()

  # print("Nyers adatok:")
  # for sor in sorok:
  #   print(sor)
  
  # Statisztika címe
  header = sorok[0].split(";")[0].strip() 
  
  # Évszámok kinyerése
  evszamTuple = evszamokKinyerese(sorok[1]) # Mivel nem változik futásidőben: tuple.

  # Adatok feldolgozása
  adatok = adatokFeldolgozasa(sorok[2:], evszamTuple)  # Slice-oljuk az első két sort amit már korábban kezeltünk.

  return header, adatok


def evszamokKinyerese(evszamSor):
  evszamok = evszamSor.strip().split(";")

  evszamok = evszamok[1:] # 1. oszlop nevének (Üzlettípus) törlése.

  evszamLista = []

  for ev in evszamok:
    evszamLista.append(int(ev))

  return tuple(evszamLista)


def adatokFeldolgozasa(adatSorok, evszamTuple):
  adatok = []

  for sor in adatSorok:
    mezok = sor.strip().split(";")

    uzlettipus = mezok[0].strip() # Az üzlettípus kinyerése az első oszlopból.
    meresek = mezok[1:]

    meresLista = []

    # Mérési adatok tisztítása
    # A .csv fájl adatainak sajátossága, hogy amikor egy bizonyos évben egy bizonyos adat hiányzik azt a 
    # fájlban .. karakterekkel van jelezve (Piaci, egyéb, nem bolti sor). Ezeket None értékkel helyettesítem.

    for ertek in meresek:
      ertek = ertek.strip() # egyben strip() függvénnyel eltávolítjuk az esetleges szóközöket a mezők elejéről és végéről. A dokumentumot megismerve erre lépten-nyomon szükség van, úgyhogy az eddigiekben is alkalmaztam.

      if ertek == "..":
        meresLista.append(None)
      else:
        ertek = ertek.replace(" ", "") # A doksiban szóközzel vannak elválasztva az ezresek. Ezeket kiveszem, és úgy alakítom integerré.
        meresLista.append(int(ertek))

    meresTuple = tuple(meresLista)

    # Adatszerkezetek létrehozása
    uzletAdatok = (
      uzlettipus,
      evszamTuple,
      meresTuple
    )

    adatok.append(uzletAdatok)

  return tuple(adatok)


#***************************
#*        Diagramok        *
#***************************


def vonalDiagram(header, uzletAdatok):
    uzlettipus, x, y = uzletAdatok

    plt.figure(figsize=(12, 6))

    plt.plot(x, y)

    plt.title(header + "\n" + uzlettipus)

    plt.xlabel("Év")
    plt.ylabel("Forgalom (millió Ft)")

    plt.grid(True)
    plt.show()


def pontDiagram(header, uzletAdatok):  
    uzlettipus, x, y = uzletAdatok

    # A hiányzó adatokat None értékkel helyettesítettem az adatokFeldolgozasa() függvényben.
    # a vonalDiagramot nem, de pontDiagramot és a statistics könyvtár liner_regression() függvényét hibára futtatja.
    # Úgyhogy ki kell szűrni ezeket.
    x, y = hianyzoAdatokSzurese(x, y) 

    # Lineáris regresszió
    meredekseg, tengelymetszet = statistics.linear_regression(x, y)

    regressziosErtekek = []

    for ev in x:
      ertek = meredekseg * ev + tengelymetszet
      regressziosErtekek.append(ertek)

    # Diagram rajzolása
    plt.figure(figsize=(12, 6))

    plt.scatter(x, y, color="blue", label="Mért adatok") # A label attribútum a jelmagyarázathoz.

    plt.plot(x, regressziosErtekek, color="red", label="Lineáris regresszió")

    plt.title(header + "\n" + uzlettipus)

    plt.xlabel("Év")
    plt.ylabel("Forgalom (millió Ft)")

    plt.legend() # jelmagyarázat kirajzolás
    plt.grid(True)
    plt.show()


def hianyzoAdatokSzurese(x, y):
  xLista = []
  yLista = []

  for i in range(len(y)):
    if y[i] is not None:
      xLista.append(x[i])
      yLista.append(y[i])

  return tuple(xLista), tuple(yLista)


#***************************
#*          Menü           *
#***************************

def logoKirajzolas():
  print("/==========================================\\")
  print("|     ::::::::  :::::::::  ::::::::::      |")
  print("|     :+:    :+: :+:    :+: :+:            |")
  print("|     +:+        +:+    +:+ +:+            |")
  print("|     :#:        +#+    +:+ +#++:++#       |")
  print("|     +#+   +#+# +#+    +#+ +#+            |")
  print("|     #+#    #+# #+#    #+# #+#            |")
  print("|     ########  #########  ##########      |")
  print("|                                          |")
  print("|        Programozás alapismeretek         |")
  print("|             Projektfeladat               |")
  print("|                                          |")
  print("|         Madaras András - IDDLNU          |")
  print("\\==========================================/")

def menuKirajzolas(adatok):
  index = 1;
  for opcio in adatok:
    print(f"[{index}] {opcio[0]}")
    index += 1

  print("[q] Kilépés")

def felhasznaloiBemenet(valasztasiLehetosegSzama):
  while True:
    bemenet = input().strip()
    
    # Kilépés
    if bemenet.lower() == "q":
      return "q"

    # Bemenet számmá alakítása
    if bemenet.isnumeric():
      bemenetSzam = int(bemenet)
      if bemenetSzam >= 1 and bemenetSzam <= 20:
        return bemenetSzam - 1
    
    print(f"Kérem írjon be egy számot 1 és {valasztasiLehetosegSzama} között, illetve 'q'-t a kilépéshez.")


def menu(header, adatok):
  print("--------------------------------------------------------------------")
  print(header)
  print("--------------------------------------------------------------------")
  
  menuKirajzolas(adatok)

  # Input Loop
  while (valasztas := felhasznaloiBemenet(len(adatok))) != "q":
    print(adatok[valasztas][0], "diagrammok megjelenítése.")
    vonalDiagram(header, adatok[valasztas])
    pontDiagram(header, adatok[valasztas])





#***************************
#*          Main           *
#***************************


def main():
  logoKirajzolas()
  
  adatFajl = adatFajlBeolvasas(adatFajlUtvonal)
  
  while adatFajl is None:
    adatFajl = abszolutUtvonal()

  print("A fájl sikeresen beolvasva.")

  header, adatok = adatBetoltes(adatFajl)

  menu(header, adatok)


if __name__ == "__main__":
  main()