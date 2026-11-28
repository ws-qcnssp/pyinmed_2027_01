# W oparciu o dane WHO, narysuj wykres oczekiwanej długości życia 
# podawanej w kolejnych latach dla Polski, z podziałem na płeć
import pandas as pd
import matplotlib.pyplot as plt
from numpy.polynomial.polynomial import polyfit
from numpy.polynomial.polynomial import Polynomial

df = pd.read_csv('life_exp.csv')
# Dim1 - płeć - Male/Female
dff = df[['Indicator', 'Location', 'Period', 'Dim1', 'FactValueNumeric']]
print(dff.head())
df_polska = dff.query('Location == "Poland" & Indicator == "Life expectancy at birth (years)"')
print(df_polska.head())
print(df_polska.describe())
print(len(df_polska))

df_m = df_polska.query('Dim1 == "Male"')
df_k = df_polska.query('Dim1 == "Female"')

c_m, b_m, a_m = polyfit(df_m['Period'], df_m['FactValueNumeric'], 2)
c_k, b_k, a_k = polyfit(df_k['Period'], df_k['FactValueNumeric'], 2)
# print(f'a: {a_m}, b: {b_m}, c: {c_m}')

plt.scatter(df_m['Period'], df_m['FactValueNumeric'], color='blue', label='mężczyźni')
plt.scatter(df_k['Period'], df_k['FactValueNumeric'], color='red', label='kobiety')

plt.plot(df_m['Period'], a_m * df_m['Period']**2 + b_m * df_m['Period'] + c_m, color='blue')
plt.plot(df_k['Period'], a_k * df_k['Period']**2 + b_k * df_k['Period'] + c_k, color='red')

plt.legend()
plt.show()

poly = Polynomial([c_m, b_m, a_m])
pochodna = poly.deriv()
ekstrema = pochodna.roots()
print(f"Ekstremum dla mężczyzn: {ekstrema}")