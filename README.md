# Pokédex API

Uma API REST construída com **Python** e **FastAPI** que consome dados de personagens de jogos retrô (Pokémon) via [PokéAPI](https://pokeapi.co).

Projeto desenvolvido durante a trilha **7 Days of Code — Vibe Coding com Claude Code**, da Alura.

## Funcionalidades

- Buscar dados de personagens pelo nome
- Retornar resumo do personagem
- Tratamento de erros (404, 503)
- Documentação interativa automática

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Mensagem de boas-vindas |
| GET | `/personagens/{nome}` | Dados completos do personagem |
| GET | `/personagens/{nome}/resumo` | Resumo em texto do personagem |
| GET | `/docs` | Documentação interativa (Swagger) |

## Como rodar localmente

```bash
# Clonar o repositório
git clone https://github.com/seu-usuario/pokedex-api.git
cd pokedex-api

# Criar e ativar ambiente virtual
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Rodar a aplicação
uvicorn app.main:app --reload
```

Acesse `http://localhost:8000/docs` para testar a API pela documentação interativa.

## Deploy

O projeto está configurado para deploy no [Render](https://render.com). O arquivo `render.yaml` já está incluído.

## Estrutura do projeto

```
pokedex-api/
├── app/
│   ├── __init__.py
│   ├── main.py          # Aplicação FastAPI e endpoints
│   ├── pokeapi.py       # Consumo da PokéAPI
│   ├── models.py        # Modelos de dados (Personagem)
│   └── exceptions.py    # Exceções personalizadas
├── tests/
│   ├── __init__.py
│   └── test_personagens.py
├── requirements.txt
├── Procfile
├── render.yaml
└── README.md
```

## Tecnologias

- **Python 3.11+**
- **FastAPI** — Framework web assíncrono
- **Uvicorn** — Servidor ASGI
- **Requests** — Consumo de APIs externas
- **Pytest** — Testes automatizados
