from fastapi import FastAPI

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
    personagem = buscar_personagem(nome)
    return {
        "nome": personagem.nome,
        "altura": personagem.altura,
        "peso": personagem.peso,
        "tipos": personagem.tipos,
    }


@app.get("/personagens/{nome}/resumo")
def get_resumo(nome: str):
    personagem = buscar_personagem(nome)
    return {"resumo": personagem.resumo()}
