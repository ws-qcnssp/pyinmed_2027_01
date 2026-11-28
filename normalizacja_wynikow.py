from walidacja_glukoza import walidacja_wyniku, zamien
import csv

def wczytaj_csv(plik):
    with open(plik, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        return list(reader)

def zapisz_csv(nazwa_pliku, dane):
    with open(nazwa_pliku, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f,fieldnames=dane[0].keys())
        writer.writeheader()
        writer.writerows(dane)

def normalizacja(plik, plik_wyjsciowy):
    dane = wczytaj_csv(plik)
    dane_wyjsciowe = []
    for rekord in dane:
        wynik = {}
        wynik['imie'] = rekord['imie']
        wynik['nazwisko'] = rekord['nazwisko']
        wartosc = float(rekord['wynik'])
        jedn, poziom = walidacja_wyniku(wartosc, rekord['jednostka'])
        wynik['poziom'] = poziom
        if jedn == 'mmol/l':
            wynik['glukoza_mmol'] = wartosc
            wynik['glukoza_mg'] = zamien(wartosc, 'mg/dl')
        else:
            wynik['glukoza_mg'] = wartosc
            wynik['glukoza_mmol'] = zamien(wartosc, 'mmol/l')
        dane_wyjsciowe.append(wynik)
    zapisz_csv(plik_wyjsciowy, dane_wyjsciowe)


def main():
    normalizacja('wyniki.csv', 'wyniki_norm.csv')

if __name__ == '__main__':
    main()