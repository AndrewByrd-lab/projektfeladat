adatFajlUtvonal = "data.csv"

def adatFajlBeolvasas(utvonal):
  try: 
    return open(utvonal, "r", encoding="cp1250") # utf8-ra számítottam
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


def main():
  adatFajl = adatFajlBeolvasas(adatFajlUtvonal)
  while adatFajl is None:
    adatFajl = abszolutUtvonal()

  print("A fájl sikeresen beolvasva.")


if __name__ == "__main__":
  main()