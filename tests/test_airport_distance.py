import allure

from data.data import DISTANCE_ROUTE

FEATURE = "Airport distance"


@allure.feature(FEATURE)
@allure.story("Calculate distance")
class TestAirportDistance:
    @allure.title("Calculate distance between two valid airports")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_calculate_distance(self, airport_service):
        response = airport_service.calculate_distance(
            DISTANCE_ROUTE["from"], DISTANCE_ROUTE["to"]
        )

        assert response.status_code == 200
        data = response.json()["data"]
        assert data["id"] == f"{DISTANCE_ROUTE['from']}-{DISTANCE_ROUTE['to']}"
        assert data["type"] == "airport_distance"
        attributes = data["attributes"]
        assert attributes["from_airport"]["iata"] == DISTANCE_ROUTE["from"]
        assert attributes["to_airport"]["iata"] == DISTANCE_ROUTE["to"]
        assert attributes["kilometers"] > 0
        assert attributes["miles"] > 0
        assert attributes["nautical_miles"] > 0

    @allure.title("Calculate distance without parameters returns 422")
    @allure.severity(allure.severity_level.NORMAL)
    def test_calculate_distance_missing_parameters(self, airport_service):
        response = airport_service.client.post("airports/distance", json={})

        assert response.status_code == 422
        error = response.json()["errors"][0]
        assert error["status"] == "422"
        assert error["title"] == "Unable to process request"
