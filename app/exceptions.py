class PersonagemNaoEncontrado(Exception):
    def __init__(self, nome: str):
        self.nome = nome
        super().__init__(f"Personagem '{nome}' não encontrado na Pokédex.")
