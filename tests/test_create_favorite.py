import allure

from data.data import FAVORITE_NOTE, INVALID_AIRPORT_ID

FEATURE = "Favorites"


@allure.feature(FEATURE)
@allure.story("Create favorite")
class TestCreateFavorite:
    @allure.title("Create favorite with note returns created favorite")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_favorite_with_note(self, favorite_factory):
        favorite = favorite_factory(note=FAVORITE_NOTE)

        assert favorite["type"] == "favorite"
        assert favorite["attributes"]["note"] == FAVORITE_NOTE
        assert favorite["attributes"]["airport"]["iata"]

    @allure.title("Create favorite with invalid airport returns 422")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_favorite_invalid_airport(self, favorite_service):
        response = favorite_service.create_favorite(INVALID_AIRPORT_ID, FAVORITE_NOTE)

        assert response.status_code == 422
        error = response.json()["errors"][0]
        assert error["status"] == "422"
        assert error["title"] == "Unable to process request"
