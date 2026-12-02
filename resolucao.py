import pandas as pd

# DataFrames: Lendo planilhas do Excel
df = pd.read_excel('base_invest.xlsx')     #Lê a planilha do Excel e cria um DataFrame
# print(df.head())  # Exibindo as 05 primeiras linhas do DataFrame
# print(df.info())  # Exibindo informações sobre o DataFrame


df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes')  # Lê a planilha de transações do Excel e cria um DataFrame
df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')
# print(df_transacoes.head())                                             # Exibindo as 05 primeiras linhas do DataFrame de transações
# print(df_ativo.head())                                                  # Exibindo as 05 primeiras linhas do DataFrame de ativos







# Perguntas para análise:
# Quais são as máximas e mínimas de operação de compra e venda das transações?
# Qual CNPJ tem  ativo de maior valor?
# Qual o valor total dde transações de cada participante?

#Pergunta 1 (Máximo e Mínimo)
# 1. Filtrar o DataFrame pela coluna 'operacao'
df_compra = df_transacoes[df_transacoes['operacao'] == 'compra']
df_venda = df_transacoes[df_transacoes['operacao'] == 'venda']

#2. Encontrar o preço máximo e mínimo em cada operação:
max_compra_preco = df_compra['preco'].max()
min_compra_preco = df_compra['preco'].min()
max_venda_preco = df_venda['preco'].max()
min_venda_preco = df_venda['preco'].min()
# print("Resposta pergunta 1")
# print(max_compra_preco)
# print(min_compra_preco)
# print(max_venda_preco)
# print(min_venda_preco)


# 3. Calcular o valor total de cada transação (Quantidade*Preço)
df_transacoes['valor_total'] = df_transacoes['quantidade'] * df_transacoes['preco']

#agrupar por 'id_ativo'e somar o 'valor_total' utilizando o (.groupby())
valor_por_ativo = df_transacoes.groupby('id_ativo')['valor_total'].sum()

#Encontrar o 'id_ativo' com maior valor utilizado(.idexmax)
id_ativo_maior_valor = valor_por_ativo.idxmax()
# print("\nResposta da primeira parte da pergunta 2 (parte 1):")
# print(id_ativo_maior_valor)



# 3.2 Pergunta 2 (agora buscando pelo CNPJ)
# Filtrar df_ativo pelo id campeão
cnpj_maior_valor = df_ativo[df_ativo['id_ativo'] == id_ativo_maior_valor]['cnpj'].iloc[0]
# print("\nResposta da primeira parte da pergunta 2 (parte 2):")
# print(cnpj_maior_valor)

# Use.groupby() em "id_participante" e depois .sum() na coluna 'valor_total'
valor_por_participante = df_transacoes.groupby('id_participante')['valor_total'].sum()
# print("\nResposta do valor por participante")
# print(valor_por_participante)

