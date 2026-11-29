# Guia de Interface — Google Classroom (UNESP)

Use este roteiro ao delegar a publicação ao subagente `browser` em `https://classroom.google.com/`.

## 1. Acesso e Seleção da Turma
1. Navegue para `https://classroom.google.com/`.
2. Verifique se a conta ativa no canto superior direito termina em `@unesp.br` (ou a conta docente do Prof. Ney Lemke).
   - Se abrir tela de login, escolha de conta ou autenticação em duas etapas (2FA), **pare e peça ao usuário** para fazer login na janela do navegador.
3. Na tela inicial de turmas, localize a turma de **Ciência dos Dados** (ex.: *Ciência dos Dados I: Análise Exploratória* / *2026*).
   - Se houver mais de uma turma compatível ou se nenhuma for óbvia, liste os nomes visíveis e peça confirmação ao usuário.

## 2. Criar a Sessão (Tópico)
1. Clique na aba superior **Atividades** (*Classwork*).
2. Verifique se já existe um tópico com o nome solicitado (ex.: `Visualização Científica`).
3. Caso não exista:
   - Clique em **+ Criar** (*+ Create*) → **Tópico** (*Topic*).
   - Digite o nome exato do tópico e clique em **Adicionar** (*Add*).

## 3. Publicar o Material de Aula (Caderno Prático + Slides)
1. Clique em **+ Criar** → **Material**.
2. Preencha:
   - **Título**: conforme o payload (ex.: `Aula 12 - Material de Aula: Visualização Científica em Python`).
   - **Descrição**: texto introdutório explicando a Parte I (exemplos progressivos com `Automobile price data.csv`) e a Parte II (visualização científica avançada).
3. Anexos:
   - Clique no ícone **Link** (corrente) e adicione o link do Google Colab do caderno prático (`Aula12_Pratica.ipynb`).
   - Adicione também o link dos slides em PDF (ou informe se o PDF local precisa ser enviado via upload/push no GitHub).
4. No painel direito:
   - **Tópico**: selecione `Visualização Científica`.
5. Clique em **Postar** (*Post*).

## 4. Publicar a Atividade Avaliativa com Prazo de Entrega
1. Clique em **+ Criar** → **Atividade** (*Assignment*).
2. Preencha:
   - **Título**: conforme o payload (ex.: `Aula 12 - Atividade Avaliativa: Visualização Científica em Python`).
   - **Instruções**: enunciado extraído de `classroom_tarefa.md`.
3. Anexos:
   - Adicione o link do Google Colab para `Lista_Exercicios_Visualizacao_Cientifica.ipynb`.
   - **Nunca anexe** `Gabarito_Visualizacao_Cientifica.ipynb`.
4. No painel direito:
   - **Pontos**: `10` (ou manter padrão se a turma usar `100` — ajustar proporcionalmente se necessário).
   - **Data de entrega** (*Due*): selecione a data exata calculada (`+N` dias, ex.: `07/12/2026`) e horário `23:59`.
   - **Tópico**: selecione `Visualização Científica`.
5. Clique em **Criar atividade** (*Assign*).

## 5. Verificação Final
- Volte à aba **Atividades** e confira a seção do tópico criado:
  - O tópico aparece com o nome correto.
  - O item de **Material** está dentro do tópico.
  - O item de **Atividade** está dentro do tópico exibindo a data de entrega correta.
