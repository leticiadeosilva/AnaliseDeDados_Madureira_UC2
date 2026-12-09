import sqlite3, pandas as pd, numpy as np
import matplotlib.pyplot as plt

# 1. Conecta o banco de dados
conexao = sqlite3.connect("vendas_online.db")

df_produtos = pd.read_sql_query('SELECT * FROM produtos', conexao)

# 2. Converte a coluna "preco" para Array NumPy
precos_array = df_produtos['preco'].to_numpy()

print(type(precos_array), '-> Total:', len(precos_array))

media = np.mean(precos_array)
mediana = np.median(precos_array)
distancia = (media - mediana) / mediana

print(f'\nMédia: R$ {media:.2f}')
print(f'Mediana: R$ {mediana:.2f}')
print(f'Distância: R${distancia * 100:.2f}%')

#Como interpretar essas distâncias?
if abs(distancia) <= 0.10:    #até 10%
    print('A média é confiável')
elif abs(distancia) <0.25:          #Entre 10% e 25%
    print("Influência moderadade valores extremos")
else:
    print('Média não confiável! Use Mediana como referência\n')
    
plt.hist(precos_array, bins=20, color='#008080', edgecolor='white')
plt.title('Distribuição dos Preços dos Produtos')
plt.xlabel('Preço(R$)')
plt.ylabel('Quantidade de Produtos')
plt.show()
