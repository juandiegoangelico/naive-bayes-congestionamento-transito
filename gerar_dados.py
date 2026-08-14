import pandas as pd
import numpy as np

np.random.seed(42)
n = 100

clima = np.random.choice(['Ensolarado', 'Nublado', 'Chuvoso'], n, p=[0.5, 0.3, 0.2])
periodo = np.random.choice(['Manhã', 'Tarde', 'Noite'], n, p=[0.35, 0.3, 0.35])
obras = np.random.choice(['Sim', 'Não'], n, p=[0.15, 0.85])
acidente = np.random.choice(['Sim', 'Não'], n, p=[0.1, 0.9])

prob_cong = np.zeros(n)
for i in range(n):
    score = 0
    if clima[i] == 'Chuvoso': score += 0.4
    if periodo[i] in ['Manhã', 'Noite']: score += 0.3
    if obras[i] == 'Sim': score += 0.5
    if acidente[i] == 'Sim': score += 0.6
    prob_cong[i] = min(score, 0.95)

congestionamento = [np.random.choice(['Sim', 'Não'], p=[p, 1-p]) for p in prob_cong]

df_transporte = pd.DataFrame({
    'Clima': clima,
    'Periodo_Dia': periodo,
    'Obras_Via': obras,
    'Acidente_Previo': acidente,
    'Congestionamento_Grave': congestionamento
})

df_transporte.to_csv('dados_transporte.csv', index=False)
print(df_transporte.shape)
