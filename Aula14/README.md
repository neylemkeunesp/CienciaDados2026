# Aula 14: Introdução ao Aprendizado de Máquina (Scikit-Learn) (2026)

**Docente Responsável:** Prof. Dr. Ney Lemke  
**Instituição:** UNESP -- Instituto de Biociências de Botucatu (IBB)  
**Cursos:** Física Médica / Ciências Biológicas / Pós-Graduação  
**Disciplina:** Ciência dos Dados I: Análise Exploratória

---

## Apresentação da Aula 14

A **Aula 14** é a aula de **fechamento do curso** e **introdução ao próximo curso** (dedicado a Aprendizado de Máquina). O foco é panorâmico — **não** se aprofunda em regularização, validação cruzada ou pipelines.

### Roteiro das 7 Seções

1. **§1 O que é Aprendizado de Máquina?** — definição + 4 exemplos cotidianos (recomendação, spam, segmentação, detecção de anomalias) + fronteira com Estatística.
2. **§2 As duas grandes classes** — supervisionado (classificação/regressão) vs. não supervisionado (clusterização/redução de dimensionalidade).
3. **§3 Estrutura do Scikit-Learn** — Estimator API (`fit` / `predict` / `predict_proba` / `transform`) + tabela dos 6 módulos principais + demonstração com 6 pontos (incluindo o papel de `n_init` contra mínimos locais).
4. **§4 Exemplo K-Means (não supervisionado)** — `KMeans(n_clusters=3, n_init=10)` agrupa 203 carros em 3 perfis (econômico / intermediário / potente).
5. **§5 Exemplo Regressão Logística (supervisionado)** — classifica caro/barato (199 carros, removendo os sem preço) com 89,9% de acurácia **no treino**, matriz de confusão, coeficientes e alerta sobre multicolinearidade e avaliação otimista.
6. **§6 Exercícios Avaliativos** — disponibilizados no caderno dedicado **[`Lista_Exercicios_Aprendizado_Maquina.ipynb`](Lista_Exercicios_Aprendizado_Maquina.ipynb)** (previsão para 3 carros novos com `clf.predict_proba`, comparação de `k = 2, 3, 4` no K-Means e avaliação treino vs. teste com `train_test_split`).
7. **§7 Fechamento** — resumo do que vimos + lista do que **não** vimos (cross-val, regularização, pipelines, RF, redes neurais) + refs para o próximo curso.

### Ferramentas Python Utilizadas

- **scikit-learn**: `StandardScaler`, `KMeans`, `LogisticRegression`, `accuracy_score`, `confusion_matrix`
- **pandas**: leitura CSV, `dropna`, `pd.to_numeric`
- **numpy**: arrays (demo toy de 6 pontos)
- **matplotlib**: visualização (K-Means scatter + matriz confusão heatmap)
- **seaborn**: heatmap da matriz de confusão

---

## Estrutura de Arquivos da Aula 14

| Arquivo | Tipo / Formato | Descrição e Finalidade |
| :--- | :---: | :--- |
| **[`Aula14_Pratica.ipynb`](Aula14_Pratica.ipynb)** | Caderno Jupyter | **Caderno Prático Mestre (Hands-on)**: 15 células em 7 seções. Demo toy (6 pontos) + K-Means nos carros + classificação caro/barato + direcionamento para a lista avaliativa. Carrega o CSV localmente ou do GitHub (funciona no Colab). |
| **[`Lista_Exercicios_Aprendizado_Maquina.ipynb`](Lista_Exercicios_Aprendizado_Maquina.ipynb)** | Caderno Jupyter | **Caderno Avaliativo do Estudante**: 3 exercícios práticos (10,0 pts) sem gabarito — previsão para 3 carros novos (Regressão Logística), comparação `k = 2, 3, 4` (K-Means) e avaliação treino vs. teste (`train_test_split`), com identificação e checklist para entrega no Google Classroom. |
| **[`Gabarito_Aprendizado_Maquina.ipynb`](Gabarito_Aprendizado_Maquina.ipynb)** | Caderno Jupyter | **Gabarito Oficial do Docente** *(uso restrito)*: Resoluções completas e notas de correção dos 3 exercícios. |
| **[`slides_aula14.tex`](slides_aula14.tex)** | LaTeX Beamer | Código-fonte das lâminas no tema institucional UNESP (widescreen 16:9). Compilar com **`xelatex`** (2 passes). Alinhado com o caderno prático e a lista de exercícios. |

### Acesso Rápido via Google Colab

- **Caderno Prático (Aula 14):** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/neylemkeunesp/CienciaDados2026/blob/main/Aula14/Aula14_Pratica.ipynb)
- **Lista de Exercícios Avaliativos (Entrega no Classroom):** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/neylemkeunesp/CienciaDados2026/blob/main/Aula14/Lista_Exercicios_Aprendizado_Maquina.ipynb)

---

## Como Reproduzir o Caderno Localmente

```bash
pip install scikit-learn pandas numpy matplotlib seaborn jupyter
jupyter lab Aula14_Pratica.ipynb
```
