import matplotlib.pyplot as plt
import statistics

adatFajlUtvonal = "data.csv"


#**********************
#*   Fájlműveletek    *
#**********************


def adatFajlBeolvasas(utvonal):
  try: 
    return open(utvonal, "r", encoding="cp1250")
  except FileNotFoundError: # Fájl nem található hiba kezelése.
    print("A fájl nem található.")
  except: # Minden más hiba kezelése.
    print("Hiba a fájl megnyitásakor.")

  return None


def abszolutUtvonal():
  print("Kérem adja meg a file abszolút útvonalát.")
  print("Kilépéshez írja be, hogy 'exit'.")
  print("Példa: C:\\Projektfeladatok\\Madaras_Andras-IDDLNU\\data.csv")
  utvonal = input()
  if utvonal == "exit": # Forced kilépés.
    exit(-1)
  
  if utvonal[-4:] != ".csv": # Ha csak a tartalmazó mappa útvonalát adja meg a user, akkor a progi hozzáteszi a fájl nevét.
    utvonal += "data.csv" 

  adatFajlBeolvasas(utvonal)


#***********************
#* Adatok feldolgozása *
#***********************


def adatBetoltes(adatFajl):
  sorok = adatFajl.readlines()

  print("A beolvasott adat-struktúra típusa: ", type(sorok))
  print("Sorok száma: ", len(sorok))

  print("Nyers adatok:")
  for sor in sorok:
    print(sor)
  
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


#***************************
#*          Main           *
#***************************


def main():
  adatFajl = adatFajlBeolvasas(adatFajlUtvonal)
  while adatFajl is None:
    adatFajl = abszolutUtvonal()

  print("A fájl sikeresen beolvasva.")

  header, adatok = adatBetoltes(adatFajl)

  vonalDiagram(header, adatok[1])
  pontDiagram(header, adatok[1])




if __name__ == "__main__":
  main()