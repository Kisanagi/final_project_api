import allure

from data.data import UNKNOWN_FAVORITE_ID

FEATURE = "Favorites"


@allure.feature(FEATURE)
@allure.story("Delete favorite")
class TestDeleteFavorite:
    @allure.title("Delete existing favorite returns 204 and removes it")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_favorite(self, favorite_service, favorite_factory):
        favorite = favorite_factory()

        response = favorite_service.delete_favorite(favorite["id"])

        assert response.status_code == 204
        assert response.text == ""
        assert favorite_service.get_favorite(favorite["id"]).status_code == 404

    @allure.title("Delete unknown favorite returns 404")
    @allure.severity(allure.severity_level.NORMAL)
    def test_delete_favorite_not_found(self, favorite_service):
        response = favorite_service.delete_favorite(UNKNOWN_FAVORITE_ID)

        assert response.status_code == 404
        assert response.json()["errors"][0]["status"] == "404"
