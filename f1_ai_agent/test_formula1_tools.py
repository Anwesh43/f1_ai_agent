from tools.formula1_tools import getCurrentSeasonDrivers, getTeam, Formula1Team
from typing import List
drivers = getCurrentSeasonDrivers()


teams: List[Formula1Team] = []

print("XXXXXX------Drivers------XXXXXX")
for driver in drivers:
    print("Driver Name", f"{driver.firstName} {driver.lastName}")
    print("Driver nationality", f"{driver.nationality}")
    print("Driver birthday", driver.birthday)
    if driver.teamId is not None:
        teams.append(getTeam(driver.teamId))
    else:
        teams.append(None)

print("XXXXXX------Teams------XXXXXX")
for team in teams:
    if team is None:
        continue
    print("Team Name", team.name)
    print("Team nationality", team.nationality)
    print("Team championships won", team.constructorsChampionships)
