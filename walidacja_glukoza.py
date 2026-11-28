# mmol/l -> 3.9-5.6
# mg/dl -> 70-100
# 1. wprowadzić wartość do programu 
# 2. decyzja -> jaka jednostka? wartość graniczna: 30
# 3. Podać wynik walidacji

def wprowadzenie_danej():
    podana_wartosc = input('Proszę podać wartość stężenia glukozy: ')
    print(podana_wartosc)
    try:
        podana_wartosc = float(podana_wartosc)
        return podana_wartosc
    except ValueError as e:
        print("Nieprawidłowa wprowadzona wartość! Wprowadź liczbę")
        return None

def walidacja_wyniku(wartosc, jedn=''):
    if not jedn:
        if wartosc > 30:
            jedn = 'mg/dl'
        else:
            jedn = 'mmol/l'

    if jedn == 'mg/dl':
        dolna_granica = 70
        gorna_granica = 100
    else:
        dolna_granica = 3.9
        gorna_granica = 5.6

    # print(f'{podana_wartosc}')
    # Użyj instrukcji warunkowych, aby wypisać: "<wartość> <jednostka> - " oraz "w normie"/"poniżej normy"/"powyżej normy"
    if wartosc > gorna_granica:
        wynik = 'powyżej normy'
    elif wartosc >= dolna_granica:
        wynik = 'w normie'
    else:
        wynik = 'poniżej normy'

    return jedn, wynik

# ZADANIE: Konwersja z jednej jednostki na drugą
# met. przyjmuje wartosc wejsciowa i jednostke, do ktorej ma byc przeliczona
# jesli jednostka nie jest poprawna, to powinien byc zwrocony komunikat o bledzie
# 1 mol - 180,156 g
# 1 mmol/L - 18,0156 mg/dL
# 5,53 mmol/L - 100 mg/dL
# 3,87 mmol/L - 70 mg/dL
def zamien(wartosc, do_jednostki):
    # do_jednostki - przyjmuje "mmol/l" lub 'mg/dl'
    if do_jednostki == 'mmol/l':
        return wartosc / 18.0156
    elif do_jednostki == 'mg/dl':
        return wartosc * 18.0156
    else:
        print('Nieprawidłowa jednostka. Przyjmowane wartości: mmol/l lub mg/dl ')
        return None


def main():
    wprowadzona_wartosc = wprowadzenie_danej()
    if wprowadzona_wartosc is None:
        exit()
    jednostka, wynik_walidacji = walidacja_wyniku(wprowadzona_wartosc)
    print(f'{wprowadzona_wartosc} {jednostka} - {wynik_walidacji}')

if __name__ == '__main__':
    main()