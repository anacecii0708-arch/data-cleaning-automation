import pandas as pd

# 1. Lê a planilha bagunçada (Excel ou CSV)
df = pd.read_excel('arquivo_do_cliente.xlsx')

# 2. Remove linhas vazias e registros duplicados
df_limpo = df.dropna().drop_duplicates().copy()

# 3. Padroniza espaços e letras maiúsculas nos nomes
df_limpo['Nome'] = df_limpo['Nome'].str.strip().str.title()

# 4. Ordena os dados em ordem alfabética
df_limpo = df_limpo.sort_values(by='Nome')

# 5. Exporta o arquivo final limpo
df_limpo.to_excel('arquivo_limpo.xlsx', index=False) 
