from walidacja_glukoza import walidacja_wyniku, zamien
import csv

def wczytaj_csv(plik):
    with open(plik, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        return list(reader)

def main():
    zawartosc = wczytaj_csv('wyniki.csv')
    print(zawartosc)

if __name__ == '__main__':
    main()