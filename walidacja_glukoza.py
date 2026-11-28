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
    except ValueError as e:
        print("Nieprawidłowa wprowadzona wartość! Wprowadź liczbę")
        exit()

def walidacja_wyniku(podana_wartosc):
    if podana_wartosc > 30:
        jedn = 'mg/dl'
        dolna_granica = 70
        gorna_granica = 100
    else:
        jedn = 'mmol/l'
        dolna_granica = 3.9
        gorna_granica = 5.6

    # print(f'{podana_wartosc}')
    # Użyj instrukcji warunkowych, aby wypisać: "<wartość> <jednostka> - " oraz "w normie"/"poniżej normy"/"powyżej normy"
    if podana_wartosc > gorna_granica:
        wynik = 'powyżej normy'
    elif podana_wartosc >= dolna_granica:
        wynik = 'w normie'
    else:
        wynik = 'poniżej normy'

    print(f'{podana_wartosc} {jedn} - {wynik}')