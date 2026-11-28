from walidacja_glukoza import walidacja_wyniku, zamien
import csv

def wczytaj_csv(plik):
    with open(plik, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        return list(reader)