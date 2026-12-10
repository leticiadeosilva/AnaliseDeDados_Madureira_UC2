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
print(f'Distância:{distancia_vt * 100:.2f}%')

if abs(distancia_vt) <= 0.10:    
    print('A média é confiável')
elif abs(distancia_vt) <0.25:          
    print("Influência moderada de valores extremos")
else:
    print('Média não confiável! Use Mediana como referência')

plt.hist(valor_total_array, bins=20, color='#008080', edgecolor='white', log=True)
plt.title('Valor Total dos Pedidos (Escala Logarítmica)')
plt.xlabel('Valor do Pedido(R$)')
plt.ylabel('Quantidade de Pedidos (escala log)')
plt.show()


plt.boxplot(valor_total_array, vert=False)
plt.scatter(media_vt, 1, color='#E76F51', zorder=3, label=f'Média: R$ {media_vt:.2f}')
plt.title('Boxplot Valor Total dos Pedidos')
plt.xlabel('Valor do Pedido(R$)')
plt.ylabel('Quantidade de Pedidos')
plt.legend()
plt.show()


###########################

valores_ordenados = np.sort(valor_total_array)
percentual_acumulado = np.arange(1, len(valores_ordenados) + 1) / len(valores_ordenados) * 100

plt.figure(figsize=(10, 5))
plt.plot(valores_ordenados, percentual_acumulado, color='#008080', linewidth=2.5)

# Cruzamento da Mediana (50% dos pedidos)
plt.axhline(50, color='#FF8C00', linestyle=':', linewidth=1.5)
plt.axvline(mediana_vt, color='#FF8C00', linestyle='--', linewidth=2, label=f'50% dos pedidos custam até R$ {mediana_vt:.2f} (Mediana)')

# Posição da Média
plt.axvline(media_vt, color='#DC143C', linestyle='--', linewidth=2, label=f'Média: R$ {media_vt:.2f}')

plt.title('Curva de Acúmulo: Percentual de Pedidos por Faixa de Valor')
plt.xlabel('Valor Total do Pedido (R$)')
plt.ylabel('Percentual Acumulado de Pedidos (%)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()
