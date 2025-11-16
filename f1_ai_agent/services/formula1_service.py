from services.base_http_client import BaseHTTPClient
from dotenv import load_dotenv
import os

load_dotenv()


class Formula1Service:
    def __init__(self):
        self.client = BaseHTTPClient(base_url=os.environ["F1_BASE_URL"])

    def getCurrentSeasonDrivers(self):
        data = self.client.getCall("current/drivers")
        return data["drivers"]

    def getDriver(self, driverId: str):
        data = self.client.getCall(f"drivers/{driverId}")
        return data["driver"][0]

    def getTeam(self, teamId: str):
        data = self.client.getCall(f"teams/{teamId}")
        return data["team"][0]
