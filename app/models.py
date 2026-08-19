from dataclasses import dataclass


@dataclass
class Personagem:
    nome: str
    altura: int
    peso: int
    tipos: list[str]

    def resumo(self):
        tipos_str = ", ".join(self.tipos)
        return (
            f"{self.nome.title()} é do tipo {tipos_str}, "
            f"pesa {self.peso}kg e mede {self.altura}cm."
        )


def montar_personagem(dados_json):
    return Personagem(
        nome=dados_json["name"],
        altura=dados_json["height"],
        peso=dados_json["weight"],
        tipos=[t["type"]["name"] for t in dados_json["types"]],
    )
