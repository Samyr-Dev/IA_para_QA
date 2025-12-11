import pytest
from barriga_api import app, contas


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture(autouse=True)
def reset_data():
    contas.clear()


@pytest.fixture
def auth_token(client):
    response = client.post(
        '/signin', json={'email': 'user@mail.com', 'senha': '123456'})
    assert response.status_code == 200
    return response.get_json()['token']


def test_signin_success(client):
    response = client.post(
        '/signin', json={'email': 'user@mail.com', 'senha': '123456'})
    assert response.status_code == 200
    data = response.get_json()
    assert 'token' in data


def test_signin_failure(client):
    response = client.post(
        '/signin', json={'email': 'user@mail.com', 'senha': 'wrong'})
    assert response.status_code == 401
    data = response.get_json()
    assert 'error' in data


def test_criar_conta_success(client, auth_token):
    response = client.post(
        '/contas', json={'nome': 'Conta Teste'}, headers={'Authorization': f'Bearer {auth_token}'})
    assert response.status_code == 201
    data = response.get_json()
    assert data['nome'] == 'Conta Teste'
    assert data['id'] == 1


def test_criar_conta_duplicate(client, auth_token):
    # Create first
    client.post('/contas', json={'nome': 'Conta Teste'},
                headers={'Authorization': f'Bearer {auth_token}'})
    # Try duplicate
    response = client.post(
        '/contas', json={'nome': 'Conta Teste'}, headers={'Authorization': f'Bearer {auth_token}'})
    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data


def test_criar_conta_no_token(client):
    response = client.post('/contas', json={'nome': 'Conta Teste'})
    assert response.status_code == 401


def test_listar_contas(client, auth_token):
    # Create a account
    client.post('/contas', json={'nome': 'Conta Teste'},
                headers={'Authorization': f'Bearer {auth_token}'})

    response = client.get(
        '/contas', headers={'Authorization': f'Bearer {auth_token}'})
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 1
    assert data[0]['nome'] == 'Conta Teste'


def test_listar_contas_no_token(client):
    response = client.get('/contas')
    assert response.status_code == 401


def test_atualizar_conta(client, auth_token):
    # Create a account
    client.post('/contas', json={'nome': 'Conta Teste'},
                headers={'Authorization': f'Bearer {auth_token}'})

    response = client.put(
        '/contas/1', json={'nome': 'Conta Atualizada'}, headers={'Authorization': f'Bearer {auth_token}'})
    assert response.status_code == 200
    data = response.get_json()
    assert data['nome'] == 'Conta Atualizada'


def test_atualizar_conta_not_found(client, auth_token):
    response = client.put(
        '/contas/999', json={'nome': 'Conta Atualizada'}, headers={'Authorization': f'Bearer {auth_token}'})
    assert response.status_code == 404


def test_atualizar_conta_no_token(client):
    response = client.put('/contas/1', json={'nome': 'Conta Atualizada'})
    assert response.status_code == 401


def test_remover_conta(client, auth_token):
    # Create a account
    client.post('/contas', json={'nome': 'Conta Teste'},
                headers={'Authorization': f'Bearer {auth_token}'})

    response = client.delete(
        '/contas/1', headers={'Authorization': f'Bearer {auth_token}'})
    assert response.status_code == 204

    # Check list is empty
    response = client.get(
        '/contas', headers={'Authorization': f'Bearer {auth_token}'})
    data = response.get_json()
    assert len(data) == 0


def test_remover_conta_not_found(client, auth_token):
    response = client.delete(
        '/contas/999', headers={'Authorization': f'Bearer {auth_token}'})
    assert response.status_code == 404


def test_remover_conta_no_token(client):
    response = client.delete('/contas/1')
    assert response.status_code == 401


def test_resetar_contas(client, auth_token):
    # Create a account
    client.post('/contas', json={'nome': 'Conta Teste'},
                headers={'Authorization': f'Bearer {auth_token}'})

    response = client.get(
        '/reset', headers={'Authorization': f'Bearer {auth_token}'})
    assert response.status_code == 200

    # Check list is empty
    response = client.get(
        '/contas', headers={'Authorization': f'Bearer {auth_token}'})
    data = response.get_json()
    assert len(data) == 0


def test_resetar_no_token(client):
    response = client.get('/reset')
    assert response.status_code == 401
