import allure

from data.data import INVALID_AIRPORT_ID, VALID_AIRPORT

FEATURE = "Airports"


@allure.feature(FEATURE)
@allure.story("Airport detail")
class TestAirportDetail:
    @allure.title("Get airport by valid id returns matching airport")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_airport_by_id(self, airport_service):
        response = airport_service.get_airport(VALID_AIRPORT["id"])

        assert response.status_code == 200
        data = response.json()["data"]
        assert data["id"] == VALID_AIRPORT["id"]
        assert data["type"] == "airport"
        attributes = data["attributes"]
        assert attributes["name"] == VALID_AIRPORT["name"]
        assert attributes["country"] == VALID_AIRPORT["country"]
        assert attributes["city"] == VALID_AIRPORT["city"]
        assert attributes["iata"] == VALID_AIRPORT["iata"]
        assert attributes["icao"] == VALID_AIRPORT["icao"]
        assert attributes["timezone"] == VALID_AIRPORT["timezone"]
        assert attributes["altitude"] == VALID_AIRPORT["altitude"]
        assert attributes["latitude"] == VALID_AIRPORT["latitude"]
        assert attributes["longitude"] == VALID_AIRPORT["longitude"]

    @allure.title("Get airport by unknown id returns 404")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_airport_unknown_id(self, airport_service):
        response = airport_service.get_airport(INVALID_AIRPORT_ID)

        assert response.status_code == 404
        error = response.json()["errors"][0]
        assert error["status"] == "404"
        assert error["title"] == "Not Found"
