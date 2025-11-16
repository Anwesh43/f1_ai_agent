from services.formula1_service import Formula1Service
from pydantic import BaseModel
from typing import List


class Formula1Driver(BaseModel):
    firstName: str
    lastName: str
    birthday: str
    nationality: str
    driverId: str
    url: str
    rank: int


class Formula1TeamDriver(Formula1Driver):
    teamId: str


class Formula1Team(BaseModel):
    name: str
    nationality: str
    firstAppearance: int
    constructorsChampionships: int
    driversChampionships: int
    url: str


f1Service = Formula1Service()


def getCurrentSeasonDrivers() -> List[Formula1TeamDriver]:
    print("Calling getCurrentSeasonDrivers tool")
    drivers = f1Service.getCurrentSeasonDrivers()
    result: List[Formula1Driver] = []
    rank = 1
    for driver in drivers:
        result.append(Formula1TeamDriver(firstName=driver["name"], lastName=driver["surname"],
                      nationality=driver["nationality"], birthday=driver["birthday"], teamId=driver["teamId"], rank=rank, url=driver["url"],
                      driverId=driver["driverId"]))
        rank = rank + 1
    return result


def getTeam(teamId: str) -> Formula1Team:
    print("calling getTeam tool")
    team = f1Service.getTeam(teamId=teamId)
    constructorsChampionships = 0
    driversChampionships = 0
    if team["constructorsChampionships"] is not None:
        constructorsChampionships = team["constructorsChampionships"]
    if team["driversChampionships"] is not None:
        driversChampionships = team["driversChampionships"]
    return Formula1Team(
        name=team["teamName"],
        nationality=team["teamNationality"],
        firstAppearance=team["firstAppeareance"],
        constructorsChampionships=constructorsChampionships,
        driversChampionships=driversChampionships,
        url=team["url"]
    )
