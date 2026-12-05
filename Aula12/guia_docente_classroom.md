# 👨‍🏫 Guia do Docente: Gestão e Encaminhamento ao Google Classroom (Aula 12)

**Disciplina:** Ciência dos Dados I: Análise Exploratória (Edição 2026)  
**Docente Responsável:** Prof. Dr. Ney Lemke  
**Instituição:** UNESP -- Instituto de Biociências de Botucatu (IBB)

---

## 🎯 Visão Geral da Aula 12: Visualização Científica em Python

Esta aula foi desenhada para proporcionar aos estudantes de graduação uma formação sólida, rigorosa e contemporânea em comunicação visual de dados quantitativos, diferenciando explicitamente a **visualização científica** de dashboards corporativos comuns.

O material da pasta `Aula12` é composto por:
1. **Lâminas Teóricas Beamer (LaTeX)**: `slides_aula12.tex` (compilável em PDF widescreen 16:9, padrão institucional da UNESP);
2. **Caderno Prático Mestre (Notebook de Aula)**: `Aula12_Pratica.ipynb` e `Visualizacao_Cientifica_Python.ipynb` (com teoria, exemplos executáveis e comparativo de alternativas);
3. **Caderno de Exercícios do Aluno**: `Lista_Exercicios_Visualizacao_Cientifica.ipynb` (com estrutura pronta para entrega e badges do Google Colab);
4. **Gabarito Oficial do Docente**: `Gabarito_Visualizacao_Cientifica.ipynb` (com códigos completos, gráficos de referência e notas de pontuação);
5. **Modelo de Tarefa e Rubrica**: `classroom_tarefa.md` (textos e rubrica prontos para uso imediato).

---

## 🚀 Método 1: Publicação Manual via Interface Web do Google Classroom (Recomendado)

Siga os passos abaixo para disponibilizar o material na turma do Google Classroom em menos de 5 minutos:

### Passo 1: Criar o Tópico da Disciplina
1. Acesse o **[Google Classroom](https://classroom.google.com/)** com sua conta institucional `@unesp.br`;
2. Selecione a turma correspondente de Ciência dos Dados;
3. Clique na aba superior **"Atividades"** (*Classwork*);
4. Clique no botão **"+ Criar"** -> **"Tópico"**;
5. Digite: `Aula 12: Visualização Científica em Python` e confirme.

---

### Passo 2: Publicar o Material de Estudo (Slides e Caderno Mestre)
1. Na aba **"Atividades"**, clique em **"+ Criar"** -> **"Material"**;
2. **Título:** `Aula 12 - Material de Aula: Visualização Científica Baseada em Python`;
3. **Descrição:**
   ```text
   Caros alunos,
   
   Disponibilizamos abaixo o material completo da Aula 12 sobre Visualização Científica em Python.
   
   - Lâminas da Aula (PDF): Conceitos teóricos, princípios de Edward Tufte, teoria das cores e publicação internacional.
   - Caderno Prático de Aula (Jupyter Notebook): Exemplos executáveis com Matplotlib OO, Seaborn, Plotly e alternativas avançadas.
   
   Acessem o caderno diretamente no Google Colab através do link anexo.
   ```
4. **Anexos:**
   - Clique em **Link** e cole a URL do Google Colab para o caderno mestre:
     `https://colab.research.google.com/github/neylemkeunesp/CienciaDados2026/blob/main/Aula12/Aula12_Pratica.ipynb`
   - Clique em **Upload / Arquivo** e anexe os slides compilados em PDF (`slides_aula12.pdf`);
5. **Configurações Laterais:**
   - **Para:** Selecione a turma e todos os alunos;
   - **Tópico:** Selecione `Aula 12: Visualização Científica em Python`;
6. Clique no botão azul **"Postar"**.

---

### Passo 3: Criar a Atividade com a Lista de Exercícios Avaliativa
1. Na aba **"Atividades"**, clique em **"+ Criar"** -> **"Atividade"** (*Assignment*);
2. **Título:** `Aula 12 - Atividade Avaliativa: Visualização Científica Baseada em Python`;
3. **Instruções:** Copie o texto completo contido no arquivo [`classroom_tarefa.md`](classroom_tarefa.md#descrição--instruções-para-o-aluno-copiar-e-colar-no-classroom);
4. **Anexos da Atividade:**
   - Adicione o link direto do Colab para a lista do aluno:
     `https://colab.research.google.com/github/neylemkeunesp/CienciaDados2026/blob/main/Aula12/Lista_Exercicios_Visualizacao_Cientifica.ipynb`
   - *Opcional:* Faça o upload do arquivo `Lista_Exercicios_Visualizacao_Cientifica.ipynb` anexando-o diretamente;
5. **Configurações do Painel Lateral:**
   - **Pontos:** `10,0` (ou `100`);
   - **Data de entrega:** Defina o prazo final e horário (ex.: 23h59);
   - **Tópico:** `Aula 12: Visualização Científica em Python`;
6. **Configuração da Rubrica de Avaliação:**
   - Clique no botão **"+ Rubrica"** (ou *Critérios de avaliação*) -> **"Criar critérios de avaliação"**;
   - Adicione os 5 critérios detalhados no arquivo [`classroom_tarefa.md`](classroom_tarefa.md#rubrica-de-avaliação-detalhada-para-o-google-classroom):
     1. *Exploração Estatística Multivariada (Ex. 1)*: 2,0 pts
     2. *Diagnóstico e Refatoração Tufte (Ex. 2)*: 2,0 pts
     3. *Padrão de Publicação e Resíduos (Ex. 3)*: 2,5 pts
     4. *Mapeamento de Campo Físico 2D (Ex. 4)*: 2,0 pts
     5. *Visualização Interativa 3D (Ex. 5)*: 1,5 pts
   - Salve a rubrica.
7. Clique em **"Criar atividade"** (ou agende para o horário desejado).

---

## 🤖 Método 2: Automação via Google Classroom API (Script Python)

Caso prefira criar a postagem programaticamente via script Python com a **Google Classroom API**, fornecemos abaixo o script de referência utilizando as credenciais institucionais do Google Workspace da UNESP:

```python
"""
Script de publicacao automatica da Aula 12 no Google Classroom via Python API.
Requer: google-api-python-client, google-auth-httplib2, google-auth-oauthlib
"""
import os
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

SCOPES = ['https://www.googleapis.com/auth/classroom.coursework.students']

def criar_tarefa_classroom(course_id, credentials_path='token.json'):
    creds = Credentials.from_authorized_user_file(credentials_path, SCOPES)
    service = build('classroom', 'v1', credentials=creds)
    
    corpo_tarefa = {
        'title': 'Aula 12 - Atividade Avaliativa: Visualização Científica Baseada em Python',
        'description': (
            'Prezados alunos,\n\n'
            'Resolvam a lista prática de exercícios da Aula 12 no Google Colab e submetam o caderno preenchido:\n'
            'https://colab.research.google.com/github/neylemkeunesp/CienciaDados2026/blob/main/Aula12/Lista_Exercicios_Visualizacao_Cientifica.ipynb\n\n'
            'Consultem a rubrica anexa para os critérios detalhados de avaliação.'
        ),
        'maxPoints': 10,
        'workType': 'ASSIGNMENT',
        'state': 'PUBLISHED',
        'materials': [
            {
                'link': {
                    'url': 'https://colab.research.google.com/github/neylemkeunesp/CienciaDados2026/blob/main/Aula12/Lista_Exercicios_Visualizacao_Cientifica.ipynb',
                    'title': 'Caderno de Exercícios no Google Colab (Aula 12)'
                }
            }
        ]
    }
    
    tarefa_criada = service.courses().courseWork().create(
        courseId=course_id,
        body=corpo_tarefa
    ).execute()
    
    print(f"✔ Tarefa publicada com sucesso! ID: {tarefa_criada.get('id')}")

if __name__ == '__main__':
    COURSE_ID = 'SEU_COURSE_ID_AQUI'
    # criar_tarefa_classroom(COURSE_ID)
```

---

## 🔍 Diretrizes de Correção e Feedback aos Alunos

Ao corrigir as submissões no Google Classroom, utilize o caderno [`Gabarito_Visualizacao_Cientifica.ipynb`](Gabarito_Visualizacao_Cientifica.ipynb). As principais diretrizes pedagógicas a observar são:

1. **Rigor nos Eixos:** Nunca aceite gráficos com rótulos genéricos (`x`, `y`, `dados`). Exija grandeza e unidade no Sistema Internacional;
2. **Incerteza:** Verifique se as barras de erro foram plotadas no Exercício 3 e se o aluno calculou os resíduos corretamente em relação à curva teórica, e não em relação à média dos dados;
3. **Colormaps:** Penalize o uso de `jet` ou `rainbow` no Exercício 4; parabenize o uso de `inferno`, `magma` ou `viridis`;
4. **Feedback Qualitativo:** Aponte se o código utilizou a interface OO (`fig, ax`) ou o estilo procedural legado (`plt.plot`), incentivando as boas práticas da engenharia de software científico.
