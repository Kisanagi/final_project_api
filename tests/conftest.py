import pytest

from data.data import CANDIDATE_AIRPORT_IDS, FAVORITE_NOTE, VALID_CREDENTIALS
from services.airport_service import AirportService
from services.base_client import APIClient
from services.favorite_service import FavoriteService
from services.token_service import TokenService


@pytest.fixture(scope="session")
def auth_client(guest_client):
    login = guest_client.post(
        "tokens",
        data={
            "email": VALID_CREDENTIALS["email"],
            "password": VALID_CREDENTIALS["password"],
        },
    )
    assert login.status_code == 200, login.text
    client = APIClient(token=login.json()["token"])
    yield client
    client.close()


@pytest.fixture(scope="session")
def guest_client():
    client = APIClient()
    yield client
    client.close()


@pytest.fixture(scope="session")
def airport_service(auth_client):
    return AirportService(auth_client)


@pytest.fixture(scope="session")
def token_service(guest_client):
    return TokenService(guest_client)


@pytest.fixture(scope="session")
def favorite_service(auth_client):
    return FavoriteService(auth_client)


@pytest.fixture(scope="session")
def guest_favorite_service(guest_client):
    return FavoriteService(guest_client)


@pytest.fixture
def favorite_factory(favorite_service):
    created_ids = []

    def _create(airport_id=None, note=FAVORITE_NOTE):
        if airport_id is None:
            used = {
                item["attributes"]["airport"]["iata"]
                for item in favorite_service.list_favorites().json()["data"]
            }
            airport_id = next(
                code for code in CANDIDATE_AIRPORT_IDS if code not in used
            )
        response = favorite_service.create_favorite(airport_id, note)
        assert response.status_code == 201, response.text
        favorite = response.json()["data"]
        created_ids.append(favorite["id"])
        return favorite

    yield _create

    for favorite_id in created_ids:
        favorite_service.delete_favorite(favorite_id)


@pytest.fixture
def existing_favorite(favorite_factory):
    return favorite_factory()
