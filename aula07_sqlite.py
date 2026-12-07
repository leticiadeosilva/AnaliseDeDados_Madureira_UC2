import pandas as pd
import sqlite3

# 1. Conecta (ou cria) o banco local vendas_online.db
conexao = sqlite3.connect('vendas_online.db')
cursor = conexao.cursor()

#1.1 Exclui as tabelas, se  existirem antes de criar (se for necessário)
cursor.execute("DROP TABLE IF EXISTS pedidos")
cursor.execute("DROP TABLE IF EXISTS produtos")
cursor.execute("DROP TABLE IF EXISTS clientes")

# 2. Lê os CVSs e salva como tabelas no SQLite
pd.read_csv('vendas_clientes.csv'). to_sql('clientes', conexao, if_exists='replace', index=False)
pd.read_csv('vendas_pedidos.csv'). to_sql('pedidos', conexao, if_exists='replace', index=False)
pd.read_csv('vendas_produtos.csv'). to_sql('produtos', conexao, if_exists='replace', index=False)

print('Banco atualizado com clientes, pedidos e produtos!')

query = '''
SELECT c.nome, p.data_pedido, p.valor_total
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
'''

df_resultado = pd.read_sql_query(query,conexao)
print("\nRelatorio SQLite")
print(df_resultado.head())
# Saida esperada: 0: Ana Silva | 2024-01-10 |1250.00




#Cliente vem do banco SQLite | Pedidos vem direto do CSV
df_clientes = pd.read_sql_query('SELECT * FROM clientes', conexao)
df_pedidos = pd.read_csv('vendas_pedidos.csv')

#Unindo os dois DataFrames pela colunaem comum (id_cliente)
df_unido = pd.merge(df_clientes, df_pedidos, on='id_cliente', how='inner')
print("\nRelatorio com merge")
print(df_unido[['nome','data_pedido', 'valor_total']].head())




#Desafio
#Resultado 1 do desafio:
query1 = '''
SELECT c.nome AS nome_cliente, pr.nome AS nome_produto, p.valor_total
FROM pedidos p
JOIN clientes c ON p.id_cliente = c.id_cliente
JOIN produtos pr ON p.id_produto = pr.id_produto
'''
df_resultados = pd.read_sql_query(query1, conexao)
print("\nRelatório completo de Vendas")
print(df_resultados.head(10))

#Resultado 2 do desafio:
df_produtos = pd.read_csv('vendas_produtos.csv')
df_unido=pd.merge(df_unido, df_produtos, on='id_produto', how='inner', suffixes=('_cliente','_produto'))
print(df_unido[['nome_cliente','nome_produto', 'valor_total']].head())
