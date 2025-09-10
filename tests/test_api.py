import pytest
from main import app as flask_app


@pytest.fixture
def app():
    """
    Test fixture for the Flask app.
    """
    yield flask_app


@pytest.fixture
def client(app):
    """
    Test client for the Flask app.
    """
    return app.test_client()


def test_get_dolar_quote(client):
    """
    Tests the /api/v1/cotacao/dolar endpoint.
    """
    response = client.get('/api/v1/cotacao/dolar')
    assert response.status_code == 200
    assert response.json == {"moeda": "Dolar", "valor": 5.25}


def test_get_euro_quote(client):
    """
    Tests the /api/v1/cotacao/euro endpoint.
    """
    response = client.get('/api/v1/cotacao/euro')
    assert response.status_code == 200
    assert response.json == {"moeda": "Euro", "valor": 6.15}


def test_get_quote_not_found(client):
    """
    Tests an invalid endpoint to ensure it returns 404.
    """
    response = client.get('/api/v1/cotacao/invalid')
    assert response.status_code == 404
