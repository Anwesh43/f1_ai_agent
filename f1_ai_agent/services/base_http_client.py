import requests


class BaseHTTPClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def getCall(self, endpoint):
        response = requests.get(f"{self.base_url}/{endpoint}")
        return response.json()
