import requests

from app.models import montar_personagem


def buscar_personagem(nome):
    url = f"https://pokeapi.co/api/v2/pokemon/{nome.lower()}"
    response = requests.get(url)
    response.raise_for_status()
    dados = response.json()
    return montar_personagem(dados)
