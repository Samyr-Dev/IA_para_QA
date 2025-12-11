import pytest
import requests

BASE_URL = "https://barrigarest.wcaquino.me"


@pytest.fixture
def token():
    """Fixture que realiza login e retorna o token de autenticação."""
    url = f"{BASE_URL}/signin"
    payload = {"email": "a@a", "senha": "a"}

    resp = requests.post(url, json=payload)
    assert resp.status_code == 200, "Falha ao autenticar"

    return resp.json()["token"]


@pytest.fixture
def auth_header(token):
    """Retorna o header padrão com o token JWT."""
    return {"Authorization": f"JWT {token}"}


def test_criar_conta(auth_header):
    """Teste: Criar uma conta com sucesso."""
    url = f"{BASE_URL}/contas"
    payload = {"nome": "Conta Pytest"}

    resp = requests.post(url, json=payload, headers=auth_header)

    assert resp.status_code in [201, 400]

    if resp.status_code == 201:
        body = resp.json()
        assert "id" in body
        assert body["nome"] == "Conta Pytest"
        print("Conta criada com ID:", body["id"])

    elif resp.status_code == 400:
        assert resp.json()["error"] == "Já existe uma conta com esse nome!"
        print("Conta já existia. OK.")


def test_listar_contas(auth_header):
    """Teste: Listar contas existentes."""
    url = f"{BASE_URL}/contas"

    resp = requests.get(url, headers=auth_header)
    assert resp.status_code == 200

    contas = resp.json()
    assert isinstance(contas, list)
    print("Total de contas:", len(contas))


@pytest.fixture
def conta_temporaria(auth_header):
    """Cria uma conta temporária para testes e remove ao final."""
    # Criar conta
    url = f"{BASE_URL}/contas"
    payload = {"nome": "Conta Temporária Pytest"}

    resp = requests.post(url, json=payload, headers=auth_header)
    assert resp.status_code == 201, f"Erro ao criar conta: {resp.text}"

    conta = resp.json()
    conta_id = conta["id"]

    yield conta  # entrega a conta para o teste usar

    # Remover conta após o teste
    del_resp = requests.delete(f"{BASE_URL}/contas/{conta_id}", headers=auth_header)
    assert del_resp.status_code == 204, "Erro ao remover conta temporária"


def test_atualizar_conta(auth_header, conta_temporaria):
    """Teste: Atualizar o nome de uma conta."""
    conta = conta_temporaria
    novo_nome = "Conta Atualizada Pytest"

    url = f"{BASE_URL}/contas/{conta['id']}"
    payload = {"nome": novo_nome}

    resp = requests.put(url, json=payload, headers=auth_header)
    assert resp.status_code == 200

    body = resp.json()
    assert body["nome"] == novo_nome


def test_remover_conta(auth_header, conta_temporaria):
    """Teste: Remover conta (feito pela fixture)."""
    # Aqui o teste literalmente só existe
    # para acionar a fixture que criará e depois removerá a conta
    assert True
