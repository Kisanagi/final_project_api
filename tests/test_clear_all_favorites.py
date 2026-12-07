import allure

FEATURE = "Favorites"


@allure.feature(FEATURE)
@allure.story("Clear all favorites")
class TestClearAllFavorites:
    @allure.title("Clear all favorites empties the favorite collection")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_clear_all_favorites(self, favorite_service):
        snapshot = favorite_service.list_favorites().json()["data"]
        if not snapshot:
            created = favorite_service.create_favorite("HLP", "temporary")
            snapshot = [created.json()["data"]]

        try:
            response = favorite_service.clear_all()

            assert response.status_code == 204
            assert response.text == ""
            assert favorite_service.list_favorites().json()["data"] == []
        finally:
            for favorite in snapshot:
                favorite_service.create_favorite(
                    favorite["attributes"]["airport"]["iata"],
                    favorite["attributes"]["note"],
                )

    @allure.title("Clear all favorites without token returns 401")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_clear_all_favorites_without_token(self, guest_favorite_service):
        response = guest_favorite_service.clear_all()

        assert response.status_code == 401
        assert response.json()["errors"][0]["status"] == "401"
