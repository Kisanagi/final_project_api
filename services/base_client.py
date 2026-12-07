import allure
import requests

from config.config import BASE_URL, DEFAULT_TIMEOUT


class APIClient:
    def __init__(self, base_url=BASE_URL, token=None, timeout=DEFAULT_TIMEOUT):
        self.base_url = base_url.rstrip("/") + "/"
        self.timeout = timeout
        self.session = requests.Session()
        if token:
            self.session.headers.update({"Authorization": f"Bearer token={token}"})

    def request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint.lstrip('/')}"
        kwargs.setdefault("timeout", self.timeout)
        response = self.session.request(method, url, **kwargs)
        self._attach_to_allure(method, url, kwargs, response)
        return response

    def get(self, endpoint, **kwargs):
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self.request("POST", endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self.request("DELETE", endpoint, **kwargs)

    def close(self):
        self.session.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    @staticmethod
    def _attach_to_allure(method, url, kwargs, response):
        try:
            allure.attach(
                f"{method} {url}\nparams={kwargs.get('params')}\njson={kwargs.get('json')}\ndata={kwargs.get('data')}",
                name="Request",
                attachment_type=allure.attachment_type.TEXT,
            )
            allure.attach(
                f"status={response.status_code}\nheaders={dict(response.headers)}\nbody={response.text[:5000]}",
                name="Response",
                attachment_type=allure.attachment_type.TEXT,
            )
        except Exception:
            pass
