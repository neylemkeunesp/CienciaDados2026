# 📌 Modelo de Postagem da Atividade no Google Classroom (Aula 12)

Este documento contém o conteúdo textual pronto para copiar e colar diretamente no **Google Classroom** para a criação da tarefa avaliativa referente à **Aula 12: Visualização Científica Baseada em Python**.

---

## 🏷️ Dados da Atividade no Google Classroom

- **Título:** Aula 12 - Atividade Avaliativa: Visualização Científica Baseada em Python
- **Tópico:** Aula 12 -- Visualização de Dados e Comunicação Científica
- **Pontuação Total:** 10,0 pontos (ou 100 pontos, escala padrão)
- **Data de Entrega:** [Definir pelo docente, ex.: 15 dias após a aula]
- **Anexos Recomendados:**
  1. Link direto do Google Colab para a Lista de Exercícios:
     `https://colab.research.google.com/github/neylemkeunesp/CienciaDados2026/blob/main/Aula12/Lista_Exercicios_Visualizacao_Cientifica.ipynb`
  2. Arquivo do Caderno de Aula: `Aula12_Pratica.ipynb`
  3. Lâminas de Aula em PDF: `slides_aula12.pdf`

---

## 📝 Descrição / Instruções para o Aluno (Copiar e Colar no Classroom)

```markdown
Prezados(as) Estudantes,

Nesta atividade prática avaliativa da **Aula 12**, você consolidará os conceitos de **Visualização Científica em Python**, aplicando os princípios de integridade gráfica de Edward Tufte, colormaps perceptualmente uniformes, figuras de publicação multipainel com análise residual, campos físicos 2D e interatividade 3D.

### 🎯 O que você deve fazer:
1. Abra o caderno prático de exercícios diretamente no Google Colab através do link abaixo ou baixe o arquivo `.ipynb` anexo:
   👉 **[Abrir Lista de Exercícios da Aula 12 no Google Colab](https://colab.research.google.com/github/neylemkeunesp/CienciaDados2026/blob/main/Aula12/Lista_Exercicios_Visualizacao_Cientifica.ipynb)**
2. Faça uma cópia para o seu Google Drive (*Arquivo -> Salvar uma cópia no Drive*).
3. Preencha seus dados de identificação (Nome completo, RA e Curso) no topo do caderno.
4. Resolva os 5 exercícios propostos:
   - **Exercício 1 (2,0 pts)**: Exploração Estatística Multivariada com Seaborn (Boxplot/Violin + Heatmap anotado com `Automobile price data.csv`).
   - **Exercício 2 (2,0 pts)**: Diagnóstico e Refatoração de Gráfico Poluído (Princípios de Tufte).
   - **Exercício 3 (2,5 pts)**: Figura de Padrão de Publicação com GridSpec (Ajuste Teórico + Painel de Resíduos).
   - **Exercício 4 (2,0 pts)**: Mapeamento de Campo Físico 2D em Tecido Biológico (Contourf e Isodoses).
   - **Exercício 5 (1,5 pts)**: Visualização Tridimensional Interativa com Plotly (Superfície Sinc 3D).
5. Antes de enviar, certifique-se de executar todo o caderno (*Ambiente de execução -> Reiniciar e executar tudo*) para garantir que todos os gráficos e cálculos estejam visíveis.

### 📤 Instruções de Entrega:
- Baixe o seu arquivo final preenchido no formato Jupyter Notebook (`.ipynb`).
- Na página desta atividade aqui no Google Classroom, clique no botão **"Adicionar ou criar"** -> **"Arquivo"**.
- Faça o upload do seu arquivo `Lista_Exercicios_Visualizacao_Cientifica.ipynb` (e do PDF gerado no Exercício 3, se solicitado).
- Clique no botão **"Entregar"**.

⚠️ **Atenção:** Gráficos sem rótulos de eixos com grandezas físicas e unidades de medida, ou que utilizem o mapa de cores obsoleto *Jet/Rainbow*, sofrerão dedução de pontuação conforme a rubrica de avaliação detalhada abaixo.

Bom trabalho a todos!
Prof. Dr. Ney Lemke
UNESP -- Instituto de Biociências de Botucatu (IBB)
```

---

## 📊 Rubrica de Avaliação Detalhada para o Google Classroom

Configure a rubrica de avaliação no Google Classroom com os 5 critérios e níveis abaixo:

### Critério 1: Exploração Estatística Multivariada (Exercício 1) — Valor: 2,0 Pontos
*Avalia a interpretação de distribuições amostrais e correlações lineares com Seaborn.*
- **Excelente (2,0 pts):** Gera o violin/boxplot com pontos reais sobrepostos (`stripplot`); plota o heatmap de Pearson anotado e centrado em zero (`center=0`); redige interpretação científica correta sobre as correlações observadas.
- **Bom (1,5 pt):** Gera os gráficos corretamente, mas a interpretação conceitual das correlações é incompleta ou genérica.
- **Regular (1,0 pt):** Plota apenas um dos gráficos ou utiliza mapa de cores não divergente no heatmap.
- **Insuficiente (0,0 - 0,5 pt):** Gráficos não executam ou dados não foram higienizados.

### Critério 2: Diagnóstico e Refatoração Tufte (Exercício 2) — Valor: 2,0 Pontos
*Avalia a capacidade de identificar poluição visual e aplicar a interface Orientada a Objetos com alta razão data-ink.*
- **Excelente (2,0 pts):** Identifica com precisão técnica três falhas conceituais no gráfico original (chartjunk, ausência de unidades SI, colormap ruidoso) e refatora o gráfico com código OO elegante, eixos rotulados, paleta sóbria e grade discreta.
- **Bom (1,5 pt):** Diagnóstica os problemas e refatora o gráfico de forma limpa, mas esquece unidades de medida ou utiliza formatação imperativa `plt.plot()`.
- **Regular (1,0 pt):** Refatora parcialmente o gráfico, mantendo elementos ruidosos ou deixando eixos vagos.
- **Insuficiente (0,0 - 0,5 pt):** Não refatora o código ou entrega solução que replica os mesmos vícios visuais do enunciado.

### Critério 3: Padrão de Publicação e Resíduos (Exercício 3) — Valor: 2,5 Pontos
*Avalia o domínio de figuras multipainel acopladas com GridSpec, propagação de incerteza e exportação vetorial.*
- **Excelente (2,5 pts):** Constrói perfeitamente os dois painéis com `GridSpec` sincronizados por `sharex`; plota barras de erro com caps; calcula resíduos com linha zero e limites $\pm 2\sigma$; remove rótulos intermediários do eixo X; exporta em PDF vetorial.
- **Bom (1,8 pt):** Cria os dois painéis e calcula os resíduos, mas não sincroniza os eixos ou esquece de exportar o arquivo PDF.
- **Regular (1,2 pt):** Plota apenas o gráfico de cima ou calcula os resíduos de forma incorreta sem faixas de incerteza.
- **Insuficiente (0,0 - 0,6 pt):** Não utiliza GridSpec ou comete erros graves de sintaxe e cálculo.

### Critério 4: Mapeamento de Campo Físico 2D (Exercício 4) — Valor: 2,0 Pontos
*Avalia o tratamento de malhas contínuas, colormaps perceptualmente uniformes e rotulagem de isolinhas.*
- **Excelente (2,0 pts):** Constrói a malha bidimensional; plota contorno preenchido com mapa perceptual (inferno/magma/viridis); sobrepõe linhas de isodose rotuladas com `clabel`; calibra colorbar com unidades em Gray e aplica proporção isotrópica (`aspect='equal'`).
- **Bom (1,5 pt):** Gera o mapa de contorno correto, mas omite rótulos nas curvas de nível ou esquece de definir `aspect='equal'`.
- **Regular (1,0 pt):** Usa colormap inadequado (*Jet*) ou não plota as linhas de contorno sobrepostas.
- **Insuficiente (0,0 - 0,5 pt):** Malha ou matriz de dose incorretas; ausência de gráfico gerado.

### Critério 5: Visualização Interativa 3D (Exercício 5) — Valor: 1,5 Pontos
*Avalia o domínio de representação de superfícies tridimensionais com Plotly.*
- **Excelente (1,5 pt):** Constrói a superfície Sinc 3D interativa com `go.Surface`, trata adequadamente o ponto $(0,0)$, adiciona curvas de nível projetadas e rotula os três eixos espaciais com unidades.
- **Bom (1,0 pt):** Superfície gerada corretamente, porém sem projeção de contornos ou com títulos de eixos ausentes.
- **Regular (0,6 pt):** Gráfico 3D estático ou erro de singularidade no ponto central.
- **Insuficiente (0,0 - 0,3 pt):** Código não funcional ou ausente.
