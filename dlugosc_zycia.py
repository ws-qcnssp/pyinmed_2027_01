# W oparciu o dane WHO, narysuj wykres oczekiwanej długości życia 
# podawanej w kolejnych latach dla Polski, z podziałem na płeć
import pandas as pd
import matplotlib.pyplot as plt
from numpy.polynomial.polynomial import polyfit
from numpy.polynomial.polynomial import Polynomial


# Wczytanie danych
df = pd.read_csv('life_exp.csv')
# Dim1 - płeć - Male/Female
# filtrowanie kolumn
dff = df[['Indicator', 'Location', 'Period type', 'Period', 'Dim1', 'FactValueNumeric']]
# filtrowanie rekordów
df_polska = dff.query('Location == "Poland" & Indicator == "Life expectancy at birth (years)" & `Period type` == "Year"')
# LUB
# df_polska = dff[(dff['Location']=='Poland') & (dff['Indicator']=='Life expectancy at birth (years)') & (dff['Period type']=='Year')]

# Podstawowe informacje
print(df_polska.head())
print(df_polska.describe())
print(df_polska.info())

print(f'Liczba rekordów: {len(df_polska)}')
print(f'Liczba unikalnych wartości "Dim1": {len(set(df_polska['Dim1']))}')
print(df_polska['Dim1'].value_counts())

# Przygotowanie podzbiorów na potrzeby wykresu 
df_m = df_polska.query('Dim1 == "Male"')
# LUB
# df_m = df_polska[df_polska['Dim1'] == 'Male']
df_k = df_polska.query('Dim1 == "Female"')

# Dopasowanie wielomianowe
c_m, b_m, a_m = polyfit(df_m['Period'], df_m['FactValueNumeric'], 2)
c_k, b_k, a_k = polyfit(df_k['Period'], df_k['FactValueNumeric'], 2)
# print(f'a: {a_m}, b: {b_m}, c: {c_m}')

# Wprowadzenie do wykresu wyników w formie punktów
plt.scatter(df_m['Period'], df_m['FactValueNumeric'], color='blue', label='mężczyźni')
plt.scatter(df_k['Period'], df_k['FactValueNumeric'], color='red', label='kobiety')

# Wprowadzenie do wykresu wyników w formie ciągłej linii
plt.plot(df_m['Period'], a_m * df_m['Period']**2 + b_m * df_m['Period'] + c_m, color='blue')
plt.plot(df_k['Period'], a_k * df_k['Period']**2 + b_k * df_k['Period'] + c_k, color='red')

# Dodatkowe elementy wykresu
plt.legend()
plt.title('Oczekiwana długość życia w Polsce')
plt.xlabel('Rok')
plt.ylabel('Długość życia [lata]')

# Zapisanie do pliku 
# ???

# Wyświetlenie wykresu (UWAGA- zapis do pliku musi być wykonany przed wyświetleniem, .show() wyrejestrowuje wcześniej wprowadzone dane)
plt.show()

# Analiza matematczna - przykład
poly = Polynomial([c_m, b_m, a_m])
pochodna = poly.deriv()
ekstrema = pochodna.roots()
print(f"Ekstremum dla mężczyzn: {ekstrema}")