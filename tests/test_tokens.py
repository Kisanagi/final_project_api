import allure

from data.data import INVALID_CREDENTIALS, VALID_CREDENTIALS

FEATURE = "Authentication"


@allure.feature(FEATURE)
@allure.story("Create token")
class TestTokens:
    @allure.title("Create token with valid credentials returns token")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_token_valid_credentials(self, token_service):
        response = token_service.create_token(
            VALID_CREDENTIALS["email"], VALID_CREDENTIALS["password"]
        )

        assert response.status_code == 200
        token = response.json()["token"]
        assert isinstance(token, str)
        assert token

    @allure.title("Create token with invalid credentials returns 401")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_token_invalid_credentials(self, token_service):
        response = token_service.create_token(
            INVALID_CREDENTIALS["email"], INVALID_CREDENTIALS["password"]
        )

        assert response.status_code == 401
        error = response.json()["errors"][0]
        assert error["status"] == "401"
        assert error["title"] == "Unauthorized"
