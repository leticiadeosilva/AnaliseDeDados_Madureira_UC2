import pandas as pd
idades_lista = [25,30,22,28]
idades_series = pd.Series([25,30,22,28])
print(f"Lista:\n{idades_lista}")
print(f"Series\n{idades_series}")



notas = pd.Series([9.5,8.0,7.5,9.0], index=['João','Maria','Pedro','Ana'])
print(notas['Maria'])                  # Acessando a nota da Maria pelo rótulo
print(notas.iloc[2])                   # Acessando a nota do Pedro pela posição                
print(notas.mean())                    # Calculando a média das notas
print(notas[notas > 8])                # Filtrando as notas maiores que 8.0
print(notas.describe())                # Estatísticas descritivas das notas


# Operações Aritméticas
notas_ajustadas = notas * 1.10
print(notas_ajustadas)

# Comparando duas Series
notas_exame_final = pd.Series([10, 7.5, 8.0, 9.5], index=['João','Maria','Pedro','Ana'])
diferença = notas_exame_final - notas_ajustadas
print(diferença)

# DataFrames: Lendo planilhas do Excel
df = pd.read_excel('base_invest.xlsx')     #Lê a planilha do Excel e cria um DataFrame
print(df.head())  # Exibindo as 05 primeiras linhas do DataFrame
print(df.info())  # Exibindo informações sobre o DataFrame
print(df.duplicated())  # Verificando se há linhas duplicadas no DataFrame


df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes')  # Lê a planilha de transações do Excel e cria um DataFrame
df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')
print(df_transacoes.head())                                             # Exibindo as 05 primeiras linhas do DataFrame de transações
print(df_ativo.head())                                                  # Exibindo as 05 primeiras linhas do DataFrame de ativos



# Perguntas para análise:
# Quais são as máximas e mínimas de operação de compra e venda das transações?
# Qual CNPJ tem  ativo de maior valor?
# Qual o valor total dde transações de cada participante?


#Pergunta 1 (Máximo e Mínimo)
# 1. Filtrar o DataFrame pela coluna 'operacao'
df_compra = df_transacoes[df_transacoes['operacao'] == 'compra']
df_venda = df_transacoes[df_transacoes['operacao'] == 'venda']

#2. Encontrar o preço máximo e mínimo em cada operação:
print(df_compra['preco'].max())
print(df_compra['preco'].min())
print(df_venda['preco'].max())
print(df_venda['preco'].min())


print("\n===== ANÁLISE DE PREÇOS =====")
print(f"Preço máximo de compra: R$ {max_compra_preco:.2f}")
print(f"Preço mínimo de compra: R$ {min_compra_preco:.2f}")
print(f"Preço máximo de venda: R$ {max_venda_preco:.2f}")
print(f"Preço mínimo de venda: R$ {min_venda_preco:.2f}")

print("\n===== ANÁLISE POR ATIVO =====")
print(f"ID do ativo com maior valor negociado: {id_ativo_maior_valor}")
print(f"CNPJ do ativo com maior valor negociado: {cnpj_maior_valor}")
print(f"Valor total negociado pelo ativo: R$ {valor_por_ativo.max():.2f}")
