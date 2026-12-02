
import numpy as np 
from resolucao import df_transacoes

dados = np.array([12,15,17,20,22,25,28,35,40])

q1 = np.percentile(dados,25)
q2 = np.percentile(dados,50)
q3 = np.percentile(dados,75)

print(f"\nQ1: {q1} | Mediana (Q2): {q2:.2f} | Q3: {q3}")


q1_preco = df_transacoes['preco'].quantile(0.25)

print(f"\nO preço do Q1 é: {q1_preco:.2f}")

# 2. Calcular Q1(0.25), Mediana/Q2 (0.50), Q3 (0,75), para preco:
q1_preco = df_transacoes['preco'].quantile(0.25)
q2_preco = df_transacoes['preco'].quantile(0.50)
q3_preco = df_transacoes['preco'].quantile(0.75)

print(f"O preço do Q1 é: {q1_preco:.2f}")
print(f"O preço do Q2 é: {q2_preco:.2f}")
print(f"O preço do Q1 é: {q3_preco:.2f}")


print(df_transacoes.describe())

print(df_transacoes.query("id_participante == 101"))