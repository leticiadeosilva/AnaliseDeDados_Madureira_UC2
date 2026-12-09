import sqlite3, pandas as pd, numpy as np
import matplotlib.pyplot as plt
conexao = sqlite3.connect("vendas_online.db")


df_pedidos=pd.read_sql_query('SELECT * FROM pedidos', conexao)
conexao.close()
valor_total_array = df_pedidos['valor_total'].to_numpy()
print(type(valor_total_array), '-> Total:', len(valor_total_array))

media_vt = np.mean(valor_total_array)
mediana_vt = np.median(valor_total_array)
distancia_vt = (media_vt - mediana_vt) / mediana_vt

print(f'\nMédia: R$ {media_vt:.2f}')
print(f'Mediana: R$ {mediana_vt:.2f}')
print(f'Distância: R${distancia_vt * 100:.2f}%')

if abs(distancia_vt) <= 0.10:    
    print('A média é confiável')
elif abs(distancia_vt) <0.25:          
    print("Influência moderadade valores extremos")
else:
    print('Média não confiável! Use Mediana como referência')
    
plt.hist(valor_total_array, bins=20, color='#008080', edgecolor='white')
plt.title('Relatório Valor Total de Pedidos')
plt.xlabel('Preço(R$)')
plt.ylabel('Quantidade de Pedidos')
plt.show()