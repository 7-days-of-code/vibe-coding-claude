from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

from app.main import app
from app.exceptions import PersonagemNaoEncontrado

client = TestClient(app)


@patch("app.pokeapi.buscar_personagem")
def test_get_personagem_pikachu(mock_buscar):
    mock_buscar.return_value = MagicMock(
        nome="pikachu", altura=4, peso=6, tipos=["electric"]
    )
    response = client.get("/personagens/pikachu")
    assert response.status_code == 200
    data = response.json()
    assert data["nome"] == "pikachu"


@patch("app.pokeapi.buscar_personagem")
def test_get_personagem_inexistente(mock_buscar):
    mock_buscar.side_effect = PersonagemNaoEncontrado("xyz")
    response = client.get("/personagens/xyz")
    assert response.status_code == 404


@patch("app.pokeapi.buscar_personagem")
def test_get_resumo(mock_buscar):
    mock_personagem = MagicMock(
        nome="pikachu",
        altura=4,
        peso=6,
        tipos=["electric"],
    )
    mock_personagem.resumo.return_value = (
        "Pikachu é do tipo electric, pesa 6kg e mede 40cm."
    )
    mock_buscar.return_value = mock_personagem
    response = client.get("/personagens/pikachu/resumo")
    assert response.status_code == 200
    assert "resumo" in response.json()
