import requests

from app.exceptions import PersonagemNaoEncontrado
from app.models import montar_personagem


def buscar_personagem(nome):
    url = f"https://pokeapi.co/api/v2/pokemon/{nome.lower()}"
    try:
        response = requests.get(url)
    except requests.ConnectionError:
        raise ConnectionError("Serviço de personagens indisponível no momento.")

    if response.status_code == 404:
        raise PersonagemNaoEncontrado(nome)

    response.raise_for_status()
    dados = response.json()
    return montar_personagem(dados)
