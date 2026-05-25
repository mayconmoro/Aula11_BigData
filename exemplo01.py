import pandas as pd # Apelido da biblioteca neste caso

# DICIONÁRIOS: 

dados = {
    'cargos': ['assistente', 'auxiliar', 'gerente'],
    'salarios': [2500, 1800, 7500]
}

# print('\nDicionários: Informações dos funcionários')
# print('\n')
# print(30*'-')
# print(dados)
# print(dados['cargos'])
# print(dados['salarios'])
# print(dados['salarios'][-1]) # imprimindo um salário específico

# Pandas: 
# ------------------------------------------------------------------------------

print('\DATAFRAME (PANDAS): ')
print('\n')
print(30*'-')

df_dados = pd.DataFrame(dados)
#print(df_dados)
print(df_dados['salarios']) # diferente de coluna, o correto é chamar de Séries
print(df_dados['salarios'].sum()) # Total
print(df_dados['salarios'].max()) # Maior
print(df_dados['salarios'].min()) # Menor
print(df_dados['salarios'].mean()) # Menor





