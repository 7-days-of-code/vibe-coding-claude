# 7 Days of Code — Vibe Coding com Claude Code

---

## 🗂️ PARTE 1 — Estrutura resumida da trilha

## tema
Construindo, com **Vibe Coding via Claude Code**, uma API que consome dados de personagens de um jogo retrô (Pokémon, via PokéAPI).

## o-que-vai-praticar
Durante os 7 Days de <strong>Vibe Coding com Claude Code</strong>, você vai praticar a construção de uma <strong>API back-end</strong> do zero, usando o Claude Code como par de programação: escrever prompts eficazes, revisar o que a IA gera, consumir dados externos, tratar informações e organizar o código em boas práticas. Tudo isso guiando a IA em vez de copiar e colar — a chance de sair da teoria, aprender a "vibar" com um agente de código e colocar a mão na massa em um projeto que você poderá mostrar no seu portfólio.

## dia-1
No primeiro dia você instala e configura o Claude Code, entende o que é "vibe coding" e cria, junto com a IA, a estrutura inicial do projeto em Python.

## dia-2
Aqui você guia o Claude Code para fazer a primeira <strong>requisição a uma API externa</strong> (a PokéAPI) e aprende a revisar e entender o código que a IA gera.

## dia-3
Nesse dia você pede ao Claude Code para modelar os dados dos personagens e organizar tudo em funções e classes reutilizáveis, refinando o resultado com prompts melhores.

## dia-4
Você usa o Claude Code para criar seus próprios endpoints, começando a montar a sua API com FastAPI.

## dia-5
Hora de pedir para o Claude Code adicionar tratamento de erros e deixar a API mais robusta — e de aprender a desconfiar (com carinho) do que a IA sugere.

## dia-6
Nesse dia você guia o Claude Code na escrita de testes automatizados para garantir que tudo funciona, mesmo depois de tantas mudanças feitas por IA.

## dia-7
No último dia você usa o Claude Code para te ajudar a publicar sua API na internet e fecha o projeto com chave de ouro, com um checklist final de portfólio.

---

## ✉️ PARTE 2 — Conteúdo de cada dia

> Trilha: **Claude Code** (usada nos assuntos como `<Trilha>`)
> Projeto: API em Python (FastAPI) que consome a PokéAPI e serve dados de personagens de um jogo retrô, construída com Vibe Coding.

---

### 📩 E-mail do DIA 1

**Assunto:** `#7DaysOfCode - Claude Code 1/7: 🚀 Seu primeiro vibe coding`

**Preheader:**
Instale o Claude Code, entenda o que é vibe coding e crie a base do seu projeto hoje mesmo.

**Abertura:**
Que bom que você está aqui, [nome]! Nos próximos 7 dias você vai construir uma API de personagens de jogos retrô — só que dessa vez, em vez de escrever cada linha sozinho(a), você vai *guiar* uma IA para fazer isso com você. Bem-vindo(a) ao seu primeiro vibe coding. Vamos começar?

**Gancho (introdução ao tema):**
Você já deve ter ouvido falar em "vibe coding": a ideia de programar descrevendo em português (ou inglês) o que você quer, e deixando um agente como o Claude Code escrever, rodar e ajustar o código para você. Mas tem um detalhe importante: vibe coding não é "deixar a IA fazer tudo e não entender nada". É você no comando, decidindo o que construir, lendo o que foi gerado e pedindo ajustes — a IA é a sua parceira de codificação, não a substituta do seu raciocínio.

**Conceito do dia:**
O Claude Code é um assistente de programação de linha de comando (também disponível como app) que consegue ler seu projeto inteiro, criar arquivos, rodar comandos e iterar com você em um vai e volta de conversa. Hoje você vai instalar essa ferramenta e aprender o básico: como iniciar uma conversa, como pedir para ela criar arquivos, e como revisar o que ela propõe antes de aceitar.

**Desafio do dia:**
1. Instale o Claude Code (ou acesse a versão web/app, conforme o material de apoio).
2. Crie uma pasta chamada `pokedex-api` e abra o Claude Code dentro dela.
3. Peça ao Claude Code, em um único prompt, para: criar um ambiente virtual Python, iniciar um projeto simples com uma pasta `app/`, um arquivo `main.py` com um "Hello, treinador!" e um `README.md` explicando o objetivo do projeto (uma API de personagens de jogo retrô).

Exemplo de prompt para você usar como ponto de partida:
> "Crie a estrutura inicial de um projeto Python chamado pokedex-api, com ambiente virtual, uma pasta app/ com main.py imprimindo 'Hello, treinador!', e um README.md explicando que este projeto será uma API de personagens de jogos retrô."

**Saída esperada:** ao rodar `python app/main.py`, o terminal deve exibir `Hello, treinador!`, e você deve ter um `README.md` com a descrição do projeto.

**Exercício opcional:**
Peça ao Claude Code para explicar, linha por linha, o que ele acabou de criar. Isso ajuda a fixar o que está acontecendo no seu projeto, mesmo sem ter escrito o código à mão.

**Dica:**
Sempre leia o que o Claude Code propõe antes de confirmar. Vibe coding bom é aquele em que você entende o "porquê" de cada mudança — não apenas aceita tudo no automático.

**Extra:**
Curioso(a) para saber mais sobre a origem dos dados que vamos usar? Nesta trilha vamos consumir a PokéAPI, uma API pública e gratuita com informações de personagens de um dos jogos retrô mais icônicos. Dê uma olhada em pokeapi.co antes do Dia 2.

**Solução do dia anterior:**
— (não se aplica no Dia 1) —

**Fechamento:**
Bom trabalho e até amanhã!

---

### 📩 E-mail do DIA 2

**Assunto:** `#7DaysOfCode - Claude Code 2/7: 🔌 Conectando com o mundo retrô`

**Preheader:**
Hoje sua API vai falar com a PokéAPI pela primeira vez — com o Claude Code te ajudando a entender cada resposta.

**Abertura:**
E aí, [nome], conseguiu resolver o desafio de ontem? Se travou em algum ponto, sem problemas — a solução está no fim deste e-mail. Hoje o projeto ganha vida: vamos buscar dados reais de personagens de um jogo retrô.

**Gancho (introdução ao tema):**
Uma API que não conversa com nada é só um esqueleto. Hoje seu projeto vai dar o primeiro sinal de vida, buscando dados de personagens direto da PokéAPI. E, como estamos no modo vibe coding, você vai pedir ao Claude Code para escrever essa requisição — mas com um objetivo claro: sair sabendo *como* uma requisição HTTP funciona, não só *que* ela funciona.

**Conceito do dia:**
Consumir uma API externa envolve fazer uma requisição HTTP (geralmente GET), receber uma resposta em JSON e transformar isso em algo que seu código consegue usar. Em Python, a biblioteca `requests` (ou `httpx`) cuida da parte da requisição; o `.json()` cuida de transformar a resposta em um dicionário.

**Desafio do dia:**
1. Peça ao Claude Code para adicionar a biblioteca `requests` ao projeto e criar uma função `buscar_personagem(nome)` em um novo arquivo `app/pokeapi.py`, que busca um personagem pelo nome na PokéAPI (`https://pokeapi.co/api/v2/pokemon/{nome}`).
2. Chame essa função em `main.py` para buscar o personagem `"pikachu"` e imprimir seu nome e sua altura.
3. Depois que o código funcionar, peça ao Claude Code para explicar, em poucas linhas, o que acontece se você chamar a função com um nome de personagem que não existe.

Exemplo de prompt:
> "Crie uma função buscar_personagem(nome) em app/pokeapi.py que faz uma requisição GET para a PokéAPI e retorna um dicionário com nome e altura do personagem. Depois, use essa função em main.py para buscar 'pikachu' e imprimir os dados."

**Saída esperada:** ao rodar `main.py`, o terminal deve mostrar algo como `Personagem: pikachu | Altura: 4`.

**Exercício opcional:**
Troque `"pikachu"` por outro personagem retrô da sua escolha e veja se a função continua funcionando sem nenhuma alteração no código.

**Dica:**
Se o Claude Code gerar um código muito longo ou confuso, não hesite em responder "isso ficou complexo, pode simplificar?". Pedir simplicidade também é uma habilidade de vibe coding.

**Extra:**
Explore no navegador a URL `https://pokeapi.co/api/v2/pokemon/pikachu` e veja o JSON puro que sua função está consumindo. Entender a "matéria-prima" ajuda muito a debugar depois.

**Solução do dia anterior (Dia 1):**
COLE AQUI O LINK da pasta do Dia 1 no repositório de soluções (ou o código, se for curto)

**Fechamento:**
Bom trabalho e até amanhã!

---

### 📩 E-mail do DIA 3

**Assunto:** `#7DaysOfCode - Claude Code 3/7: 🧩 Dando forma aos personagens`

**Preheader:**
Hoje você organiza os dados da PokéAPI em um modelo próprio, com a ajuda (guiada) do Claude Code.

**Abertura:**
E aí, [nome], conseguiu resolver o desafio de ontem? Sem problemas se não — a solução está no fim deste e-mail. Hoje o projeto sai da bagunça de dicionários soltos e ganha organização de verdade.

**Gancho (introdução ao tema):**
Até agora, seus dados de personagens são só dicionários crus vindos da PokéAPI, com um monte de informação que você nem vai usar. Hoje é dia de modelar: decidir exatamente quais campos importam para o seu projeto e criar uma estrutura própria e reutilizável — e usar o Claude Code para transformar isso em código limpo.

**Conceito do dia:**
Modelar dados significa criar uma representação própria (por exemplo, uma classe ou um `dataclass`) para as informações que você recebe de fora, em vez de espalhar `dicionario["campo"]` pelo código inteiro. Isso deixa o projeto mais fácil de entender, testar e evoluir.

**Desafio do dia:**
1. Peça ao Claude Code para criar um `dataclass` chamado `Personagem` em `app/models.py`, com os campos `nome`, `altura`, `peso` e `tipos` (uma lista de strings).
2. Peça também uma função `montar_personagem(dados_json)` que recebe o JSON cru da PokéAPI e devolve um objeto `Personagem` preenchido.
3. Refatore a função `buscar_personagem` do Dia 2 para usar `montar_personagem` e devolver sempre um objeto `Personagem`, não mais um dicionário solto.

Exemplo de prompt:
> "Crie um dataclass Personagem em app/models.py com nome, altura, peso e tipos. Depois crie uma função montar_personagem(dados_json) que transforma o JSON da PokéAPI nesse dataclass, e ajuste buscar_personagem para usar essa função."

**Saída esperada:** ao imprimir o personagem buscado em `main.py`, você deve ver um objeto `Personagem` com os quatro campos preenchidos corretamente.

**Exercício opcional:**
Peça ao Claude Code para adicionar um método `resumo()` ao `Personagem`, que devolve uma frase como "Pikachu é do tipo elétrico, pesa 6kg e mede 40cm."

**Dica:**
Quando o Claude Code fizer uma refatoração, peça um resumo do que mudou (`o que você alterou em relação à versão anterior?`). Isso evita "código fantasma" que você não sabe explicar depois.

**Extra:**
Dá para ir além: peça ao Claude Code para sugerir se `Personagem` deveria ser um `dataclass` ou um modelo Pydantic, já pensando no FastAPI que vem no Dia 4.

**Solução do dia anterior (Dia 2):**
COLE AQUI O LINK da pasta do Dia 2 no repositório de soluções (ou o código, se for curto)

**Fechamento:**
Bom trabalho e até amanhã!

---

### 📩 E-mail do DIA 4

**Assunto:** `#7DaysOfCode - Claude Code 4/7: 🌐 Sua própria API no ar`

**Preheader:**
Chegou a hora: hoje sua aplicação vira uma API de verdade, com endpoints próprios.

**Abertura:**
E aí, [nome], conseguiu resolver o desafio de ontem? Se não, relaxa — a solução está no fim deste e-mail. Hoje é o dia mais aguardado: sua aplicação vira, de fato, uma API.

**Gancho (introdução ao tema):**
Até aqui você buscou e organizou dados. Mas uma API existe para que *outras aplicações* consumam o que você construiu. Hoje você vai criar seus próprios endpoints com FastAPI, transformando o projeto em algo que qualquer pessoa poderia chamar por HTTP — inclusive você mesmo(a), daqui a pouco, no navegador.

**Conceito do dia:**
Um endpoint é uma "porta de entrada" da sua API: uma combinação de caminho (`/personagens/pikachu`) e verbo HTTP (`GET`) que executa uma função no seu código e devolve uma resposta. O FastAPI facilita muito isso, criando também uma documentação interativa automática.

**Desafio do dia:**
1. Peça ao Claude Code para instalar `fastapi` e `uvicorn` e criar uma aplicação FastAPI em `app/main.py`.
2. Crie o endpoint `GET /personagens/{nome}`, que usa a função `buscar_personagem` para retornar os dados do personagem em JSON.
3. Suba a API localmente e acesse `http://localhost:8000/docs` para testar o endpoint pela documentação automática.

Exemplo de prompt:
> "Transforme app/main.py em uma aplicação FastAPI com um endpoint GET /personagens/{nome} que usa buscar_personagem para retornar os dados do personagem em JSON. Depois me diga como rodar com uvicorn."

**Saída esperada:** ao acessar `http://localhost:8000/personagens/pikachu`, você deve ver um JSON com os dados do personagem.

**Exercício opcional:**
Peça ao Claude Code para criar também um endpoint `GET /personagens/{nome}/resumo`, usando o método `resumo()` que você criou no Dia 3 (se fez o exercício opcional).

**Dica:**
Teste sempre pela tela `/docs` — ela mostra exatamente o que sua API espera receber e devolver, e ajuda muito a pegar erros antes mesmo de escrever testes.

**Extra:**
Peça ao Claude Code para adicionar um endpoint `GET /` com uma mensagem de boas-vindas e um link para `/docs` — um toque pequeno que já deixa sua API com cara de produto de verdade.

**Solução do dia anterior (Dia 3):**
COLE AQUI O LINK da pasta do Dia 3 no repositório de soluções (ou o código, se for curto)

**Fechamento:**
Bom trabalho e até amanhã!

---

### 📩 E-mail do DIA 5

**Assunto:** `#7DaysOfCode - Claude Code 5/7: 🛡️ Blindando sua API`

**Preheader:**
Personagem que não existe, PokéAPI fora do ar: hoje sua API aprende a lidar com o inesperado.

**Abertura:**
E aí, [nome], conseguiu resolver o desafio de ontem? Se travou, sem problemas — a solução está no fim deste e-mail. Hoje vamos deixar sua API preparada para quando as coisas *não* saem como o esperado.

**Gancho (introdução ao tema):**
O que acontece hoje se alguém pedir `/personagens/pokemon-que-nao-existe`? Ou se a PokéAPI estiver fora do ar por um instante? Provavelmente sua API quebra com um erro feio. Hoje é dia de deixar isso bonito e previsível — e também dia de exercitar um espírito crítico com o que a IA sugere.

**Conceito do dia:**
Tratamento de erros em uma API significa antecipar cenários de falha (dado inválido, recurso inexistente, serviço externo indisponível) e responder com códigos de status HTTP adequados (como `404` ou `503`) e mensagens claras, em vez de deixar a aplicação simplesmente quebrar.

**Desafio do dia:**
1. Peça ao Claude Code para tratar o caso em que `buscar_personagem` não encontra o personagem na PokéAPI, lançando uma exceção própria (`PersonagemNaoEncontrado`).
2. No endpoint `/personagens/{nome}`, capture essa exceção e devolva um erro `404` com uma mensagem amigável, como `"Personagem 'x' não encontrado na Pokédex."`.
3. Trate também o caso de falha de conexão com a PokéAPI, devolvendo um erro `503` com a mensagem `"Serviço de personagens indisponível no momento."`.

Exemplo de prompt:
> "Crie uma exceção PersonagemNaoEncontrado e ajuste buscar_personagem para lançá-la quando a PokéAPI retornar 404. No endpoint /personagens/{nome}, capture essa exceção e devolva HTTPException 404 com uma mensagem amigável. Trate também erros de conexão com HTTPException 503."

**Saída esperada:** ao acessar `/personagens/personagem-inexistente`, você deve receber um JSON de erro com status `404`, não um erro 500 genérico.

**Exercício opcional:**
Peça ao Claude Code para revisar o código gerado e apontar qualquer cenário de erro que ainda não foi tratado.

**Dica:**
Nem toda sugestão da IA é a ideal para o seu caso — às vezes ela é genérica demais ou trata só o "caminho feliz". Pergunte sempre: "que outros cenários de erro você não cobriu aqui?".

**Extra:**
Peça ao Claude Code para criar um pequeno "modo de simulação de falha" (por exemplo, uma variável de ambiente que força um erro de conexão), só para você testar o comportamento de erro sem depender da PokéAPI estar realmente fora do ar.

**Solução do dia anterior (Dia 4):**
COLE AQUI O LINK da pasta do Dia 4 no repositório de soluções (ou o código, se for curto)

**Fechamento:**
Bom trabalho e até amanhã!

---

### 📩 E-mail do DIA 6

**Assunto:** `#7DaysOfCode - Claude Code 6/7: 🧪 Testando o que a IA construiu com você`

**Preheader:**
Depois de tanta mudança, hoje é dia de provar que tudo continua funcionando.

**Abertura:**
E aí, [nome], conseguiu resolver o desafio de ontem? Se não, sem problemas — a solução está no fim deste e-mail. Depois de cinco dias de mudanças no projeto, hoje é dia de garantir que nada quebrou pelo caminho.

**Gancho (introdução ao tema):**
Vibe coding acelera muito a escrita de código — mas também acelera a chance de algo passar despercebido. Testes automatizados são a sua rede de segurança: eles avisam rapidinho se uma mudança feita hoje quebrou algo que funcionava ontem, mesmo que boa parte do código tenha sido escrita por uma IA.

**Conceito do dia:**
Um teste automatizado verifica, de forma programática, se uma parte do seu código se comporta como esperado. Com FastAPI, o `TestClient` permite simular requisições à sua API sem precisar subir o servidor de verdade, tornando os testes rápidos e confiáveis.

**Desafio do dia:**
1. Peça ao Claude Code para configurar `pytest` no projeto e criar um arquivo `tests/test_personagens.py`.
2. Escreva, com a ajuda da IA, um teste que verifica se `GET /personagens/pikachu` retorna status `200` e um JSON com o campo `nome` igual a `"pikachu"`.
3. Escreva um segundo teste que verifica se `GET /personagens/personagem-inexistente` retorna status `404`.

Exemplo de prompt:
> "Configure pytest no projeto e crie tests/test_personagens.py com dois testes usando TestClient do FastAPI: um verificando que GET /personagens/pikachu retorna 200 com nome 'pikachu', e outro verificando que GET /personagens/personagem-inexistente retorna 404."

**Saída esperada:** ao rodar `pytest`, os dois testes devem passar.

**Exercício opcional:**
Peça ao Claude Code para sugerir mais um cenário de teste que ainda não está coberto (por exemplo, um personagem com nome em letras maiúsculas).

**Dica:**
Rode os testes *antes* de pedir novas mudanças ao Claude Code e *depois* de cada mudança grande. Isso cria o hábito de usar os testes como uma conversa contínua com a IA, não como uma etapa isolada no fim.

**Extra:**
Se quiser ir além, peça ao Claude Code para configurar a execução automática dos testes toda vez que você salvar um arquivo, usando `pytest-watch` ou similar.

**Solução do dia anterior (Dia 5):**
COLE AQUI O LINK da pasta do Dia 5 no repositório de soluções (ou o código, se for curto)

**Fechamento:**
Bom trabalho e até amanhã!

---

### 📩 E-mail do DIA 7 (último)

**Assunto:** `#7DaysOfCode - Claude Code 7/7: 🚢 Publicando sua Pokédex API`

**Preheader:**
Hoje sua API sai do seu computador e vai para o mundo. Bora publicar?

**Abertura:**
E aí, [nome], conseguiu resolver o desafio de ontem? Se não, sem problemas — a solução está no fim deste e-mail. Chegamos ao último dia: hoje sua API sai do "funciona na minha máquina" e vai para a internet, com o Claude Code te ajudando na configuração final.

**Gancho (introdução ao tema):**
De nada adianta uma API incrível se ela só roda no seu computador. Hoje você vai publicá-la em um serviço de hospedagem gratuito, deixando-a acessível para qualquer pessoa (inclusive recrutadores de olho no seu portfólio) testar pela internet.

**Conceito do dia:**
Publicar (ou "fazer deploy") significa colocar sua aplicação para rodar em um servidor acessível publicamente, geralmente configurando um arquivo de dependências, variáveis de ambiente e um comando de inicialização que o serviço de hospedagem vai executar.

**Desafio do dia:**
1. Peça ao Claude Code para gerar um `requirements.txt` (ou `pyproject.toml`) com todas as dependências do projeto.
2. Peça ajuda para configurar o deploy em um serviço gratuito à sua escolha (Render, Railway ou similar), incluindo o comando de start com `uvicorn`.
3. Depois de publicado, acesse `/docs` no endereço público da sua API e confirme que tudo funciona como na sua máquina.

Exemplo de prompt:
> "Gere um requirements.txt com as dependências do projeto e me explique passo a passo como fazer o deploy dessa API FastAPI no Render, incluindo o comando de start."

**Saída esperada:** um link público (algo como `https://sua-pokedex-api.onrender.com/docs`) onde qualquer pessoa consegue testar sua API.

**Exercício opcional:**
Peça ao Claude Code para gerar um `README.md` final, completo, explicando o projeto, como rodá-lo localmente, os endpoints disponíveis e o link do deploy — pronto para colocar no GitHub.

**Dica:**
Publique também o repositório no GitHub com um nome e descrição claros. Ele passa a ser parte do seu portfólio — e é a prova concreta de que você sabe guiar uma IA em um projeto do início ao fim.

**Extra:**
Compartilhe o link da sua API publicada nas redes sociais marcando a comunidade. Contar o que você construiu é tão importante quanto construir.

**Solução do dia anterior (Dia 6):**
COLE AQUI O LINK da pasta do Dia 6 no repositório de soluções (ou o código, se for curto)

**Fechamento (encerramento da jornada):**
Parabéns por concluir os 7 Days of Code, [nome]! Você saiu de um "Hello, treinador!" para uma API pública, publicada na internet, construída em parceria com uma IA — do jeito certo, entendendo cada passo. Agora é hora de: publicar o projeto (ou dar um upgrade nele) no seu GitHub, adicionar no LinkedIn como destaque, e continuar praticando vibe coding em projetos próprios. Se você curtiu essa jornada, que tal conhecer outras trilhas de 7 Days of Code na Alura e continuar evoluindo?
