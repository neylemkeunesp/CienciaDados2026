# Aula 13: Estatística Inferencial e Modelo Preditivo (2026)

**Docente Responsável:** Prof. Dr. Ney Lemke  
**Instituição:** UNESP -- Instituto de Biociências de Botucatu (IBB)  
**Cursos:** Física Médica / Ciências Biológicas / Pós-Graduação  
**Disciplina:** Ciência dos Dados I: Análise Exploratória

---

## Apresentação da Aula 13

A **Aula 13** dá o salto da **visualização** (Aula 12) para a **inferência estatística formal** sobre o mesmo dataset `Automobile price data.csv`. O princípio orientador é:

> **Visualizar é necessário, mas não suficiente.**
> Todo padrão visual precisa de **teste apropriado + tamanho de efeito + diagnóstico de premissas**.

A aula percorre um caminho completo de análise de dados em **9 seções**, com **3 exercícios avaliativos** ao final.

### Roteiro das 9 Seções

1. **§1-2 Setup e Descritiva**: limpeza de `?` → NaN, estatística descritiva por `fuel-type` e `body-style`.
2. **§3 Testes Paramétricos**: Welch t-test, ANOVA one-way + Cohen's d / eta² + **Tukey HSD** com heatmap simétrico de p-valores.
3. **§4 Testes Não-Paramétricos**: Mann-Whitney U (alternativa ao t-test), Kruskal-Wallis + **Dunn post-hoc** (scikit-posthocs).
4. **§5 Premissas + Qui-Quadrado**: **QQ-plot** (diagnóstico visual de normalidade), log-transformação, **χ²** de independência (fuel-type × aspiration) + V de Cramer.
5. **§6 Correlação com Significância**: **Pearson** vs **Spearman** com p-valores (pingouin); heatmaps divergentes lado a lado; divergência |r−ρ| como diagnóstico de outliers.
6. **§7 Modelo Preditivo**: regressão linear simples `price ~ engine-size` (R² = 0.76) + múltipla (R² aj = 0.85) + **painel 2×2 de diagnóstico de resíduos**.
7. **§8 Exercícios Avaliativos**: 3 problemas estruturados com **rubrica em 4 níveis** (0-3 pontos), disponibilizados no caderno dedicado **[`Lista_Exercicios_Estatistica_Inferencial.ipynb`](Lista_Exercicios_Estatistica_Inferencial.ipynb)**.
8. **§9 Síntese**: mapa lógico do notebook + checklist de 9 passos + ferramentas Python utilizadas.
9. **§10 Para Saber Mais**: referências bibliográficas (Field, Kutner, Montgomery) + comando de instalação dos pacotes.

### Ferramentas Python Utilizadas

- **pandas**: limpeza, groupby, agregação
- **scipy.stats**: testes (t, F, Shapiro, Mann-Whitney, Kruskal-Wallis, χ²)
- **statsmodels**: OLS, pairwise_tukeyhsd, OLSInfluence (diagnóstico)
- **pingouin**: pairwise_corr (Pearson/Spearman com p-valores)
- **scikit-posthocs**: posthoc_dunn (post-hoc não-paramétrico)
- **matplotlib + seaborn**: visualização estática com cmap divergentes

---

## Estrutura de Arquivos da Aula 13

| Arquivo | Tipo / Formato | Descrição e Finalidade |
| :--- | :---: | :--- |
| **[`Aula13_Pratica.ipynb`](Aula13_Pratica.ipynb)** | Caderno Jupyter | **Caderno Prático Mestre (Hands-on)**: 34 células em 10 seções, com figuras embutidas (QQ-plot, heatmaps divergentes, scatter com reta OLS, painel de diagnóstico). Executado em ambiente reprodutível (venv com versões fixadas em §10). |
| **[`Lista_Exercicios_Estatistica_Inferencial.ipynb`](Lista_Exercicios_Estatistica_Inferencial.ipynb)** | Caderno Jupyter | **Caderno Avaliativo do Estudante**: 3 exercícios estruturados (Welch t-test + Cohen's d, ANOVA + Tukey HSD + η², regressão log-linear + diagnóstico de resíduos) sem gabarito, com identificação do aluno, rubrica (0–3 pts) e checklist para submissão no Google Classroom. |
| **[`Gabarito_Estatistica_Inferencial.ipynb`](Gabarito_Estatistica_Inferencial.ipynb)** | Caderno Jupyter | **Gabarito Oficial do Docente** *(uso restrito)*: Resoluções completas com código executável, figuras de referência e critérios de pontuação. |
| **[`slides_aula13.tex`](slides_aula13.tex)** | LaTeX Beamer | Código-fonte das lâminas da aula no tema institucional UNESP (widescreen 16:9). Compilar com **`xelatex`** (2 passes). Estrutura em 8 seções alinhadas com o caderno. |

### Acesso Rápido via Google Colab

- **Caderno Prático (Aula 13):** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/neylemkeunesp/CienciaDados2026/blob/main/Aula13/Aula13_Pratica.ipynb)
- **Lista de Exercícios Avaliativos (Entrega no Classroom):** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/neylemkeunesp/CienciaDados2026/blob/main/Aula13/Lista_Exercicios_Estatistica_Inferencial.ipynb)

---

## Como Reproduzir o Caderno Localmente

```bash
python -m venv venv
source venv/bin/activate
pip install pandas numpy scipy matplotlib seaborn \
        statsmodels pingouin scikit-posthocs jupyter
jupyter lab Aula13_Pratica.ipynb
```

Versões testadas (registradas em §10 do caderno):
- pandas 3.1.2, numpy 2.5.5, scipy 1.18.1
- matplotlib 3.11.2, seaborn 0.13.2
- statsmodels 0.15.0, pingouin 0.7.0
- scikit-posthocs 0.18.0
