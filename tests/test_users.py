import pytest
import requests

def test_data_endpoint():
    response = requests.get('http://127.0.0.1:8000/data/all')

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, dict)
    assert 'businesses' in data

    businesses = data['businesses']

    assert isinstance(businesses, list)
    assert len(businesses) > 0

    first_business = businesses[0]

    assert isinstance(first_business, dict)
    assert 'name' in first_business
    assert first_business['name'] == 'Teton Elementary'


def test_users_endpoint_valid_credentials():
    response = requests.get(
        'http://127.0.0.1:8000/users/',
        params={
            'username': 'admin',
            'password': 'qwerty'
        }
    )

    assert response.status_code == 200