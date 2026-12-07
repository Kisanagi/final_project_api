import allure

from data.data import UPDATED_FAVORITE_NOTE, UNKNOWN_FAVORITE_ID

FEATURE = "Favorites"


@allure.feature(FEATURE)
@allure.story("Update favorite")
class TestUpdateFavorite:
    @allure.title("Update favorite note returns updated favorite")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_update_favorite_note(self, favorite_service, existing_favorite):
        response = favorite_service.update_favorite(
            existing_favorite["id"], UPDATED_FAVORITE_NOTE
        )

        assert response.status_code == 200
        data = response.json()["data"]
        assert data["id"] == existing_favorite["id"]
        assert data["attributes"]["note"] == UPDATED_FAVORITE_NOTE

    @allure.title("Update unknown favorite returns 404")
    @allure.severity(allure.severity_level.NORMAL)
    def test_update_favorite_not_found(self, favorite_service):
        response = favorite_service.update_favorite(
            UNKNOWN_FAVORITE_ID, UPDATED_FAVORITE_NOTE
        )

        assert response.status_code == 404
        assert response.json()["errors"][0]["status"] == "404"
