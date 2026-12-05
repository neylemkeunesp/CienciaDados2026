# Aula 12: Visualização Científica Baseada em Python (2026)

**Docente Responsável:** Prof. Dr. Ney Lemke  
**Instituição:** UNESP -- Instituto de Biociências de Botucatu (IBB)  
**Cursos:** Física Médica / Ciências Biológicas / Pós-Graduação  
**Disciplina:** Ciência dos Dados I: Análise Exploratória

---

## 🌟 Apresentação da Aula 12

A **Aula 12** capacita os estudantes de graduação a construir visualizações de dados de forma **progressiva** — começando por gráficos exploratórios simples com dados reais (`Automobile price data.csv`) e evoluindo gradualmente até **visualizações quantitativas de alta fidelidade científica** utilizando o ecossistema moderno da linguagem Python.

- **Parte I — Primeiros Passos Progressivos (`Automobile price data.csv`)**: limpeza de valores ausentes (`'?'`), histogramas do nível mínimo até versões anotadas com média e mediana, gráficos de barras ordenados, dispersões 2D e multivariadas (por categoria e por escala contínua com `colorbar`), boxplots comparativos, múltiplos painéis com linha de tendência (`np.polyfit`) e barras de erro (`yerr`).
- **Parte II — Visualização Científica Avançada**: princípios teóricos de comunicação visual formulados por **Edward Tufte**, teoria perceptual das cores (colormaps perceptualmente uniformes vs. a falácia do *Jet/Rainbow*), requisitos internacionais de publicação de artigos de pesquisa (*Nature*, *Science*, *IEEE* e *Physical Review*), painéis acoplados com resíduos (`GridSpec`), campos físicos 2D, exploração estatística multivariada com Seaborn e interatividade 3D em Plotly.

---

## 📁 Estrutura de Arquivos da Aula 12

| Arquivo | Tipo / Formato | Descrição e Finalidade |
| :--- | :---: | :--- |
| **[`Aula12_Pratica.ipynb`](Aula12_Pratica.ipynb)** | Caderno Jupyter | **Caderno Prático Mestre (Hands-on)**: Estruturado em duas partes — **Parte I** com exemplos progressivos (do básico ao intermediário) baseados em `Automobile price data.csv`, seguida pela **Parte II** com teoria completa, demonstração da distorção do *Jet*, gráficos com barras de erro, subplots com resíduos (`GridSpec`), campos 2D escalares e vetoriais, visualização estatística com Seaborn, superfícies 3D interativas em Plotly e panorama comparativo das ferramentas. |
| **[`Visualizacao_Cientifica_Python.ipynb`](Visualizacao_Cientifica_Python.ipynb)** | Caderno Jupyter | Cópia idêntica de referência com nomenclatura descritiva. |
| **[`Lista_Exercicios_Visualizacao_Cientifica.ipynb`](Lista_Exercicios_Visualizacao_Cientifica.ipynb)** | Caderno Jupyter | **Caderno Avaliativo do Estudante**: 5 exercícios graduados com identificação do aluno, critérios e checklist de entrega para submissão no Google Classroom. |
| **[`Gabarito_Visualizacao_Cientifica.ipynb`](Gabarito_Visualizacao_Cientifica.ipynb)** | Caderno Jupyter | **Gabarito Oficial do Docente**: Resoluções completas, códigos limpos e funcionais, gráficos de referência e notas de atribuição de pontuação. |
| **[`slides_aula12.tex`](slides_aula12.tex)** | LaTeX Beamer | Código-fonte principal das lâminas da aula no tema institucional da UNESP (formato widescreen 16:9). Compilar com **`xelatex`** (2 passes) — o `pdflatex` falha com *"Invalid UTF-8 byte sequence"* nos trechos acentuados dentro de `lstlisting`. Use `./scripts/compile_all_slides.sh Aula12`. |
| **[`slides_aula12_visualizacao_cientifica.tex`](slides_aula12_visualizacao_cientifica.tex)** | LaTeX Beamer | Deck alternativo com nomenclatura descritiva (**conteúdo idêntico** ao `slides_aula12.tex`; mantido por compatibilidade de links antigos). |
| **[`classroom_tarefa.md`](classroom_tarefa.md)** | Documento Markdown | **Modelo de Postagem e Rubrica para o Google Classroom**: Enunciado pronto para copiar e colar na criação da tarefa da Aula 12, links diretos para o Google Colab e matriz de rubrica detalhada em 4 níveis de desempenho. |
| **[`guia_docente_classroom.md`](guia_docente_classroom.md)** | Guia Pedagógico | Passo a passo com instruções detalhadas para o professor configurar o tópico, materiais, atividade avaliativa e rubricas no Google Classroom. |
| **[`Automobile price data.csv`](Automobile%20price%20data.csv)** | Dataset CSV | Dados de automóveis higienizados para os exercícios de correlação multivariada e boxplots/violin plots. |
| **[`beamer_theme_cienciadados2026.sty`](beamer_theme_cienciadados2026.sty)** | Estilo LaTeX | Pacote de formatação visual Beamer com as cores institucionais e padrões tipográficos do curso. |

---

## 🎯 Objetivos de Aprendizagem

Ao concluir a Aula 12 e a lista avaliativa, o estudante será capaz de:
1. **Construir Visualizações Progressivas com Dados Reais (`Automobile price data.csv`)**: limpar dados ausentes e criar histogramas, gráficos de barras ordenados, dispersões 2D/3D (por cor), boxplots, painéis múltiplos, linhas de tendência e barras de erro;
2. **Diferenciar Visualização Científica de Visualização Organizacional**: aplicar a razão de tinta de dados (*Data-Ink Ratio*) e o fator de distorção (*Lie Factor*);
3. **Eliminar Vícios Cromáticos**: justificar matematicamente e neurocientificamente por que mapas de cores como *Jet* ou *Rainbow* distorcem gradientes físicos e selecionar mapas perceptualmente uniformes (*Viridis, Plasma, Cividis*);
4. **Construir Figuras Prontas para Publicação**: dominar a interface Orientada a Objetos do Matplotlib (`fig, ax`), expressar equações matemáticas com renderizador LaTeX e exportar figuras em formato vetorial PDF (300+ DPI);
5. **Acoplar Modelos Teóricos e Resíduos Experimentais**: organizar figuras multipainel com `GridSpec`, sincronizando eixos e apresentando limites de tolerância $\pm 2\sigma$;
6. **Mapear Campos Físicos Contínuos**: criar mapas de contorno preenchidos (`contourf`), curvas isovaloradas rotuladas (`contour`, `clabel`) e linhas de campo vetorial (`streamplot`);
7. **Executar Análise Estatística Multivariada com Seaborn**: gerar violin plots com observações sobrepostas (`stripplot`) e matrizes de correlação com agrupamento hierárquico (`clustermap`);
8. **Manipular Dados Científicos no Espaço Tridimensional**: renderizar superfícies interativas com Plotly (`go.Surface`).

---

## 💻 Acesso Rápido via Google Colab

Os alunos e docentes podem abrir e executar diretamente os cadernos da Aula 12:

- **Caderno Teórico e Prático (Aula 12)**:  
  [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/neylemkeunesp/CienciaDados2026/blob/main/Aula12/Aula12_Pratica.ipynb)
- **Lista de Exercícios para Entrega no Google Classroom**:  
  [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/neylemkeunesp/CienciaDados2026/blob/main/Aula12/Lista_Exercicios_Visualizacao_Cientifica.ipynb)
