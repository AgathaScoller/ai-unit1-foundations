import pandas as pd
import matplotlib.pyplot as plt

df_carros = pd.read_csv('car_prices.csv')

print(df_carros.isnull().sum())

preco_medio_marca = df_carros.groupby('make')['sellingprice'].mean()
print(preco_medio_marca)

top5 = preco_medio_marca.sort_values(ascending=False).head(5)
top5.plot(kind='bar')
plt.show()

analise_estado = df_carros.groupby('state').agg({'sellingprice':'mean','odometer':'mean'})
print(analise_estado)

df_carros.plot(kind='scatter', x='odometer', y='sellingprice')
plt.show()

evolucao = df_carros.groupby('year')['sellingprice'].mean()
evolucao.plot(kind='line')
plt.show()

df_carros['depreciacao'] = df_carros['mmr'] - df_carros['sellingprice']
print(df_carros.groupby('make')['depreciacao'].max())

df_carros['sellingprice'].plot(kind='hist', bins=30)
plt.show()

df_carros['body'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.show()

df_carros['saledate'] = pd.to_datetime(df_carros['saledate']).dt.strftime('%d/%m/%Y')
print(df_carros['saledate'].head())
