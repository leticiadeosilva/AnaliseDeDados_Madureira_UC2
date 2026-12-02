
import pandas as pd
import matplotlib.pyplot as plt 
from resolucao import df_transacoes

# Contar a frequencia
contagem_operacao = df_transacoes['operacao'].value_counts()

# 2. Criar e exibir o grafico com barras:
contagem_operacao.plot(kind='bar', tittle='Tipo de Operação')
plt.show()
