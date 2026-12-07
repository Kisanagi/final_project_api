import allure

from data.data import UNKNOWN_FAVORITE_ID

FEATURE = "Favorites"


@allure.feature(FEATURE)
@allure.story("Favorite detail")
class TestFavoriteDetail:
    @allure.title("Get favorite by id returns the favorite")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_favorite_by_id(self, favorite_service, existing_favorite):
        response = favorite_service.get_favorite(existing_favorite["id"])

        assert response.status_code == 200
        data = response.json()["data"]
        assert data["id"] == existing_favorite["id"]
        assert data["type"] == "favorite"
        assert data["attributes"]["airport"]["iata"] == existing_favorite["attributes"]["airport"]["iata"]

    @allure.title("Get favorite by unknown id returns 404")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_favorite_not_found(self, favorite_service):
        response = favorite_service.get_favorite(UNKNOWN_FAVORITE_ID)

        assert response.status_code == 404
        assert response.json()["errors"][0]["status"] == "404"
