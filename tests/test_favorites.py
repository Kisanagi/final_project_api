import allure

FEATURE = "Favorites"


@allure.feature(FEATURE)
@allure.story("List favorites")
class TestListFavorites:
    @allure.title("List favorites returns favorite collection")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_list_favorites(self, favorite_service):
        response = favorite_service.list_favorites()

        assert response.status_code == 200
        body = response.json()
        assert isinstance(body["data"], list)
        if body["data"]:
            favorite = body["data"][0]
            assert favorite["type"] == "favorite"
            assert "note" in favorite["attributes"]
            assert "iata" in favorite["attributes"]["airport"]

    @allure.title("List favorites without token returns 401")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_list_favorites_without_token(self, guest_favorite_service):
        response = guest_favorite_service.list_favorites()

        assert response.status_code == 401
        error = response.json()["errors"][0]
        assert error["status"] == "401"
        assert error["title"] == "Unauthorized"
