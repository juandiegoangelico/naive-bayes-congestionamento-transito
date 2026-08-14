import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OrdinalEncoder, LabelEncoder
from sklearn.naive_bayes import CategoricalNB
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

df = pd.read_csv('dados_transporte.csv')
X = df[['Clima', 'Periodo_Dia', 'Obras_Via', 'Acidente_Previo']]
y = df['Congestionamento_Grave']

enc = OrdinalEncoder()
X_enc = enc.fit_transform(X)
le = LabelEncoder()
y_enc = le.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(
    X_enc, y_enc, test_size=0.3, random_state=42, stratify=y_enc
)

model = CategoricalNB(alpha=1.0)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

cm = confusion_matrix(y_test, y_pred, labels=[0,1])
acc = accuracy_score(y_test, y_pred)
prec = precision_score(y_test, y_pred, pos_label=1)
rec = recall_score(y_test, y_pred, pos_label=1)

print(cm)
print(f"acc={acc:.4f} prec={prec:.4f} rec={rec:.4f}")

fig, ax = plt.subplots(figsize=(5,4))
im = ax.imshow(cm, cmap='Blues')
labels = ['Não', 'Sim']
ax.set_xticks([0,1]); ax.set_xticklabels(labels)
ax.set_yticks([0,1]); ax.set_yticklabels(labels)
ax.set_xlabel('Previsto'); ax.set_ylabel('Real')
ax.set_title('Matriz de Confusão - Naive Bayes Categórico')
for i in range(2):
    for j in range(2):
        ax.text(j, i, cm[i,j], ha='center', va='center', color='black', fontsize=14)
plt.colorbar(im)
plt.tight_layout()
plt.savefig('matriz_confusao.png', dpi=150)
