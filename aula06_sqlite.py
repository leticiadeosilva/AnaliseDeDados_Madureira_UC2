import sqlite3
import pandas as pd 

# Conectar (ou criar automaticamente) o banco SQLite:
conexao = sqlite3.connect('vendas_online.db')

# Ler o CSV com Pandas e gravar na tabela 'produtos' do banco:
df = pd.read_csv('vendas_produtos.csv')

# Pegar o arquivo CSV lido e armazenar na tabela 'produtos' no bd:
df.to_sql('produtos', conexao, if_exists='replace', index=False)


