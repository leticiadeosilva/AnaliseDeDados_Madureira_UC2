import csv, pandas as pd, numpy as np, matplotlib.pyplot as plt

#df = pd.read_csv('treinamento_alunos.csv')

#print(df.head(10))

linhas = []

with open('treinamento_alunos.csv', 'r', encoding='latin-1') as f:
    for partes in csv.reader(f):
        if len(partes) == 6: 
            partes = partes [:3] + [f'{partes[3]}.{partes[4]}'] + [partes[5]]
        linhas.append(partes)
            
df = pd.DataFrame(linhas[1:], columns=linhas[0])

#Nomeia colunas (curtos e sem acentos)
df.columns=['id','nome','data_nasc','mensalidade','curso']

#Remove espaços co método (.strip) e corrige escapes ''
def corrigir_texto(texto):
    texto = str(texto).strip()
    if '\\x' in texto:
        texto = texto.encode('latin-1').decode('unicode_escape')
        texto = texto.encode('latin-1').decode('utf-8')
    return texto

df['nome'] = df['nome'].apply(corrigir_texto)
df['curso'] = df['curso'].apply(corrigir_texto)


#Início tratamento dos valores:
def limpar_valor(valor):
    texto = str(valor).replace('R$','').strip()
    if ',' in texto:
        texto = texto.replace('.',''). replace(',','.')
        return texto



#error='coerce' Tranforma qualquer texto inválido em NaN
df['mensalidade'] = pd.to_numeric(df['mensalidade'].apply(limpar_valor), errors='coerce')
df['id'] = pd.to_numeric(df['id'], errors='coerce')

# Inicio tratamento das datas e dis
df['data_nasc'] = pd.to_datetime(df['data_nasc'],dayfirst=True, format='mixed', errors='coerce')
print('\nDatas Inválidas/vazias:', df['data_nasc'].isna().sum())

# Mantém a linha e sinaliza a data no formato brasileiro
df['data_fmt'] = df['data_nasc'].dt.strftime('%d/%m/%y')
df['data_fmt'] = df['data_fmt'].fillna("DATA INVÁLIDA")

#Média vs. Mediana antes de limpar (7linhas)
media_antes = np.mean(df['mensalidade'])
mediana_antes = np.median(df['mensalidade'])
dist_antes = (media_antes-mediana_antes)/mediana_antes

print(f"Antes-> Média: R$ {media_antes:.2f} | Mediana: R$ {mediana_antes:.2f}")
print(f'Distância: {dist_antes * 100:.2f}%')

df = df.drop_duplicates(subset=['nome', 'data_nasc','mensalidade', 'curso'])
df_limpo = df[df['mensalidade']< 5000]. copy()

media_dp = np.mean(df_limpo['mensalidade'])
mediana_dp = np.median(df_limpo['mensalidade'])
dist_dp = (media_dp - mediana_dp)/mediana_dp

print(f"Depois-> Média: R$ {media_dp:.2f} | Mediana: R$ {mediana_dp:.2f}")
print(f'Distância: {dist_dp * 100:.2f}%\n')
print(df.head())

# 1. Salvar CSV limpo (utf-8-sig abre perfeito no Excel!)​
df_limpo[['id', 'nome', 'data_fmt', 'mensalidade', 'curso']].to_csv('alunos_limpos.csv', index=False, encoding='utf-8-sig')

# 2. Novo gráfico: barras horizontais (ótimo quando há nomes!)​
df_ord = df_limpo.sort_values(by='mensalidade')
plt.barh(df_ord['nome'], df_ord['mensalidade'], color='#008080')
plt.axvline(media_dp, color='#292255', linestyle='--', label=f'Média: R$ {media_dp:.2f}')
plt.title('Mensalidades após Limpeza') ; plt.xlabel('Mensalidade (R$)')
plt.legend() ; plt.tight_layout() ; plt.show()