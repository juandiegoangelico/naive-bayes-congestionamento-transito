import pandas as pd
df = pd.read_csv('dados_transporte.csv')
n = len(df)
n_sim = (df['Congestionamento_Grave']=='Sim').sum()
n_nao = (df['Congestionamento_Grave']=='Não').sum()
print(f"P(Sim)={n_sim/n:.4f}  P(Não)={n_nao/n:.4f}")
subset_sim = df[df['Congestionamento_Grave']=='Sim']
subset_nao = df[df['Congestionamento_Grave']=='Não']
n_chuva_sim = (subset_sim['Clima']=='Chuvoso').sum()
n_chuva_nao = (subset_nao['Clima']=='Chuvoso').sum()
print(f"P(Chuvoso|Sim)={n_chuva_sim/n_sim:.4f}  P(Chuvoso|Não)={n_chuva_nao/n_nao:.4f}")
