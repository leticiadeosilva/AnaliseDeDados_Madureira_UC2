from matplotlib.style import use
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


#Desafio 1 (Filtro + JOIN): Liste nome da cliente, data e valor dos pedidos acima de R$ 1.000, ordenando do maior para o menor.​
#Dica: use WHERE p.valor_total > 1000 ORDER BY p.valor_total DESC​
query_desafio1 = '''
SELECT c.nome, p.data_pedido, p.valor_total
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
WHERE p.valor_total > 1000
ORDER BY p.valor_total DESC
'''
df_desafio1 = pd.read_sql_query(query_desafio1, conexao)
print("\nDesafio 1 - Pedidos acima de R$ 1.000")
print(df_desafio1)


#Desafio 2 (Ranking de Clientes): Descubra quanto cada cliente gastou no total (SUM) e mostre o Top 5.​
#Dica: use GROUP BY c.nome  e  SUM(p.valor_total)​
query_desafio2 = '''
SELECT c.nome, SUM(p.valor_total) AS total_gasto
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
Group BY c.nome
ORDER BY total_gasto DESC
LIMIT 5
'''
df_desafio2 = pd.read_sql_query(query_desafio2, conexao)
print("\nDesafio 2 - Top 5 clientes que mais gastaram")
print(df_desafio2)

#Desafio 3 (Bônus): Junte pedidos + produtos e veja qual categoria faturou mais!​
query_desafio3 = '''
SELECT pr.categoria, SUM(p.valor_total) AS total_faturado
FROM pedidos p
JOIN produtos pr ON p.id_produto = pr.id_produto
GROUP BY pr.categoria
ORDER BY total_faturado DESC
LIMIT 5
'''
df_desafio3 = pd.read_sql_query(query_desafio3, conexao)
print("\nDesafio 3 - Top 5 categorias que mais faturaram")
print(df_desafio3)
conexao.close()