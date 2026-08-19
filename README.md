# 7 Days of Code — Prompt Engineering

Bem-vindo ao repositório de soluções e gabaritos da trilha de Prompt Engineering!

## Sobre o Projeto

Este repositório contém as soluções completas dos 7 dias de desafio, onde construímos uma **API de personagens de jogos retrô** (Pokémon) usando Python, FastAPI e a PokéAPI — tudo guiado por Vibe Coding com Claude Code.

## Navegação pelas Soluções (por Branch)

Selecione a branch correspondente no menu superior do GitHub ou clique nos links abaixo para conferir o gabarito e a explicação de cada dia:

| Dia | Branch | Tema |
|-----|--------|------|
| 1 | [`solucao-dia-1`](../../tree/solucao-dia-1) | Estrutura inicial do projeto |
| 2 | [`solucao-dia-2`](../../tree/solucao-dia-2) | Integração com PokéAPI |
| 3 | [`solucao-dia-3`](../../tree/solucao-dia-3) | Modelagem de dados com dataclass |
| 4 | [`solucao-dia-4`](../../tree/solucao-dia-4) | FastAPI e endpoints |
| 5 | [`solucao-dia-5`](../../tree/solucao-dia-5) | Tratamento de erros |
| 6 | [`solucao-dia-6`](../../tree/solucao-dia-6) | Testes automatizados |
| 7 | [`solucao-dia-7`](../../tree/solucao-dia-7) | Deploy e README final |

## O que cada Branch Representa

- **`main`** — Esta branch. Contém apenas este README com a navegação do repositório.
- **`solucao-dia-1`** — Estrutura inicial: `main.py` com "Hello, treinador!" e `README.md` do projeto.
- **`solucao-dia-2`** — Integração com a PokéAPI: função `buscar_personagem()` que consome dados externos.
- **`solucao-dia-3`** — Modelagem: `dataclass Personagem` e função `montar_personagem()`.
- **`solucao-dia-4`** — API REST: FastAPI com endpoints `GET /personagens/{nome}` e `/resumo`.
- **`solucao-dia-5`** — Robustez: exceção `PersonagemNaoEncontrado`, erros 404 e 503.
- **`solucao-dia-6`** — Qualidade: testes automatizados com pytest e TestClient.
- **`solucao-dia-7`** — Produção: configuração de deploy (Render) e documentação final.

## Tecnologias

- Python 3.11+
- FastAPI
- Uvicorn
- Requests
- Pytest
- PokéAPI
