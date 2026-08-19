from app.pokeapi import buscar_personagem


def main():
    personagem = buscar_personagem("pikachu")
    print(personagem)
    print(personagem.resumo())


if __name__ == "__main__":
    main()
