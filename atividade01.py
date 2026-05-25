# Montar uma estrutura de dicionários com filmes - titulo, ano e gênero

import pandas as pd

filmes = {
    'Titulo':['The Matrix', 'Titanic', 'The Dark Knight'],
    'Ano':[1999, 1997, 2008],
    'Genero': ['Ficção científica / Ação', 'Romance / Drama', 'Ação / Super-herói']
}

print('\DATAFRAME (PANDAS): ')
print('\n')
print(50*'-')

dm_filmes = pd.DataFrame(filmes)

print(dm_filmes)
print(f'\n{dm_filmes['Titulo']}')
print(f'\n{dm_filmes['Ano']}')
print(f'\n{dm_filmes['Genero']}')
