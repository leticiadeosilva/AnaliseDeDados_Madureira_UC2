import csv, pandas as pd, numpy as np, matplotlib.pyplot as plt

#df = pd.read_csv('vendas_sujas_aula09.csv')

linhas = []

with open('vendas_sujas_aula09.csv', 'r', encoding='utf-8') as f:
    for partes in csv.reader(f):
        if len(partes) == 6: 
            partes = partes [:3] + [f'{partes[3]}.{partes[4]}'] + [partes[5]]
        linhas.append(partes)

df_v= pd.DataFrame(linhas[1:], columns=linhas[0])

df_v.columns = df_v.columns.str.strip().str.lower()

def corrigir_texto(texto):
    texto = str(texto).strip()
    if '\\x' in texto:
        texto = texto.encode('latin-1').decode('unicode_escape')
        texto = texto.encode('latin-1').decode('utf-8')
    return texto

df_v['cliente'] = df_v['cliente'].apply(corrigir_texto)
df_v['categoria'] = df_v['categoria'].apply(corrigir_texto)

def limpar_valor(valor):
    texto = str(valor).replace('R$','').strip()
    if ',' in texto:
        texto = texto.replace('.',''). replace(',','.')
    return texto

df_v['valor_pago'] = pd.to_numeric(df_v['valor_pago'].apply(limpar_valor), errors='coerce')

df_v['data_compra'] = pd.to_datetime(df_v['data_compra'],dayfirst=True, format='mixed', errors='coerce')
print('\nDatas Inválidas/vazias:', df_v['data_compra'].isna().sum())

df_v['data_fmt'] = df_v['data_compra'].dt.strftime('%d/%m/%y')
df_v['data_fmt'] = df_v['data_fmt'].fillna("DATA INVÁLIDA")



media_antes = df_v['valor_pago'].mean()
mediana_antes = df_v['valor_pago'].median()
dist_antes = (media_antes-mediana_antes)/mediana_antes
print(f"Antes-> Média: R$ {media_antes:.2f} | Mediana: R$ {mediana_antes:.2f}")
print(f'Distância: {dist_antes * 100:.2f}%')

df_v_limpo = df_v.drop_duplicates(subset=['cliente', 'data_compra', 'valor_pago', 'categoria'], keep='first').copy()
df_v_limpo = df_v_limpo.dropna(subset=['valor_pago'])
df_v_limpo = df_v_limpo[df_v_limpo['valor_pago'] < 50000].copy()

media_depois = df_v_limpo['valor_pago'].mean()
mediana_depois = df_v_limpo['valor_pago'].median()
dist_depois = (media_depois - mediana_depois) / mediana_depois

print(f"Depois -> Média: R$ {media_depois:.2f} | Mediana: R$ {mediana_depois:.2f}")
print(f"Distância depois: {dist_depois * 100:.2f}%\n")
print(df_v_limpo.head())


colunas_finais = ['id_pedido', 'cliente', 'data_fmt', 'valor_pago', 'categoria']
df_v_limpo[colunas_finais].to_csv('vendas_limpas.csv', index=False, encoding='utf-8-sig')

faturamento_cat = df_v_limpo.groupby('categoria')['valor_pago'].sum().sort_values()

barras = plt.barh(faturamento_cat.index, faturamento_cat.values, color='#008080')
plt.bar_label(barras, fmt='R$ %.2f', label_type='center', color='white', fontweight='bold')

plt.title('Faturamento por Categoria')
plt.xlabel('Faturamento Total (R$)')
plt.ylabel('Categoria')
plt.tight_layout()
plt.show()