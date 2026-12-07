import os

BASE_URL = os.getenv("AIRPORTGAP_BASE_URL", "https://airportgap.com/api/")
DEFAULT_TIMEOUT = float(os.getenv("AIRPORTGAP_TIMEOUT", "15"))
