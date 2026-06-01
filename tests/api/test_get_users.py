import requests


def test_get_users():

    response = requests.get(
        "https://reqres.in/api/users?page=2"
    )

    print(response.json())

    assert response.status_code == 200
    