from fastapi import FastAPI, HTTPException

from app.exceptions import PersonagemNaoEncontrado
from app.pokeapi import buscar_personagem

app = FastAPI(title="Pokédex API", version="1.0.0")


@app.get("/")
def root():
    return {
        "mensagem": "Bem-vindo à Pokédex API!",
        "docs": "/docs",
    }


@app.get("/personagens/{nome}")
def get_personagem(nome: str):
    try:
        personagem = buscar_personagem(nome)
    except PersonagemNaoEncontrado as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=str(e))

    return {
        "nome": personagem.nome,
        "altura": personagem.altura,
        "peso": personagem.peso,
        "tipos": personagem.tipos,
    }


@app.get("/personagens/{nome}/resumo")
def get_resumo(nome: str):
    try:
        personagem = buscar_personagem(nome)
    except PersonagemNaoEncontrado as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=str(e))

    return {"resumo": personagem.resumo()}
