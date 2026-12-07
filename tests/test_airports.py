import allure

from data.data import INVALID_PAGE

FEATURE = "Airports"


@allure.feature(FEATURE)
@allure.story("List airports")
class TestListAirports:
    @allure.title("List airports returns paginated airport data")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_list_airports(self, airport_service):
        response = airport_service.list_airports()

        assert response.status_code == 200
        body = response.json()
        assert len(body["data"]) > 0
        assert len(body["data"]) <= 30
        assert body["data"][0]["type"] == "airport"
        attributes = body["data"][0]["attributes"]
        for field in ("name", "iata", "icao", "city", "country", "latitude", "longitude", "altitude", "timezone"):
            assert field in attributes
        for link in ("first", "last", "next", "prev", "self"):
            assert link in body["links"]

    @allure.title("List airports with invalid page returns not found")
    @allure.severity(allure.severity_level.NORMAL)
    def test_list_airports_invalid_page(self, airport_service):
        response = airport_service.list_airports(page=INVALID_PAGE)

        assert response.status_code == 404
