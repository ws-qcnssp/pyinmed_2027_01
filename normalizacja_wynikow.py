from walidacja_glukoza import walidacja_wyniku, zamien
import csv

def wczytaj_csv(plik):
    with open(plik, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        return list(reader)

def zapisz_csv(nazwa_pliku, dane):
    with open(nazwa_pliku, 'w', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f,fieldnames=dane[0].keys())
        writer.writeheader()
        writer.writerows(dane)

def normalizacja(plik, plik_wyjsciowy):
    dane = wczytaj_csv(plik)
    dane_wyjsciowe = []
    



def main():
    zawartosc = wczytaj_csv('wyniki.csv')
    print(zawartosc)

if __name__ == '__main__':
    main()