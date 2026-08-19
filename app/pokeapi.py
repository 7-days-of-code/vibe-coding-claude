import requests


def buscar_personagem(nome):
    url = f"https://pokeapi.co/api/v2/pokemon/{nome.lower()}"
    response = requests.get(url)
    response.raise_for_status()
    dados = response.json()
    return {
        "nome": dados["name"],
        "altura": dados["height"],
    }
