from app.pokeapi import buscar_personagem


def main():
    personagem = buscar_personagem("pikachu")
    print(f"Personagem: {personagem['nome']} | Altura: {personagem['altura']}")


if __name__ == "__main__":
    main()
