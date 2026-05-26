import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

np.random.seed(42)
n_jogadores = 300

data = {
    'idade_jogador': np.random.randint(15, 45, n_jogadores),
    'classe_personagem': np.random.choice(['Guerreiro', 'Mago', 'Arqueiro', 'Ladino'], n_jogadores),
    'plataforma': np.random.choice(['PC', 'Console', 'Mobile'], n_jogadores),
    'fez_microtransacao': np.random.choice(['Sim', 'Não'], n_jogadores, p=[0.3, 0.7]),
    'horas_jogadas': np.random.gamma(shape=2, scale=5, size=n_jogadores).round(1)
}

df_games = pd.DataFrame(data)
df_games['score_final'] = (df_games['horas_jogadas'] * 10) + np.random.normal(0, 15, n_jogadores)
df_games.loc[df_games['classe_personagem'] == 'Mago', 'score_final'] += 50

print(df_games.head())
df_games.describe()

#desafio 1
sns.pairplot(df_games[['idade_jogador', 'horas_jogadas', 'score_final', 'classe_personagem']],
             hue='classe_personagem')
plt.show()

#desafio 2
plt.figure(figsize=(10, 6))
sns.violinplot(data=df_games, x='classe_personagem', y='score_final', hue='classe_personagem', palette='muted')
plt.title('Distribuição de Score por Classe')
plt.show()

#desafio 3
sns.catplot(data=df_games, x='classe_personagem', y='score_final',
            col='plataforma', kind='box', hue='classe_personagem',
            palette='muted', height=5)
plt.show()

#desafio 4
plt.figure(figsize=(8, 6))
sns.stripplot(data=df_games, x='fez_microtransacao', y='horas_jogadas',
              hue='fez_microtransacao', jitter=True, alpha=0.5, palette='Set2')
plt.title('Horas Jogadas por Microtransação')
plt.show()
