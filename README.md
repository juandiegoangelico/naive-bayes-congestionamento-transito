# Previsão de Congestionamento Grave com Naïve Bayes

Estudo de caso (dataset sintético) aplicando um classificador Naïve Bayes Categórico
para prever ocorrência de Congestionamento Grave em vias arteriais, no contexto da
disciplina de Simulação — PPGTG/UFSC.

## Estrutura

- `gerar_dados.py` — gera o dataset de 100 observações (seed fixa = 42, reprodutível).
- `dados_transporte.csv` — dataset gerado.
- `analise_manual.py` — cálculo manual das probabilidades a priori e condicionais (Teorema de Bayes).
- `treinar_modelo.py` — treinamento do `CategoricalNB` (scikit-learn), avaliação (matriz de confusão, acurácia, precisão, recall).
- `matriz_confusao.png` — matriz de confusão gerada no conjunto de teste.
- `Relatorio_Naive_Bayes_Congestionamento.docx` — relatório final estruturado.

## Resultados principais (conjunto de teste, n=30)

| Métrica | Valor |
|---|---|
| Acurácia | 66,7% |
| Precisão (classe "Sim") | 66,7% |
| Recall (classe "Sim") | 18,2% |

**Observação crítica:** o recall baixo (18,2%) indica que o modelo, neste estágio,
não é confiável para uso operacional autônomo — deixa passar a maioria dos episódios
reais de congestionamento grave (falsos negativos), que é o erro mais custoso em um
contexto de despacho de equipes de trânsito.

## Como reproduzir

```bash
pip install pandas numpy scikit-learn matplotlib
python gerar_dados.py
python analise_manual.py
python treinar_modelo.py
```
