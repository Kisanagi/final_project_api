class AirportService:
    def __init__(self, client):
        self.client = client

    def list_airports(self, page=None):
        params = {"page": page} if page is not None else None
        return self.client.get("airports", params=params)

    def get_airport(self, airport_id):
        return self.client.get(f"airports/{airport_id}")

    def calculate_distance(self, from_airport, to_airport):
        payload = {"from": from_airport, "to": to_airport}
        return self.client.post("airports/distance", json=payload)
