import requests
import pandas
from bs4 import BeautifulSoup #beautifulsoup looks at the individual elements of a site
from hockey import TeamSeason

def scrape_page(form_url):
    #request the site, and error out if not available
    response = requests.get(form_url, timeout=10)
    response.raise_for_status()

    #convert the HTML into a searchable BeautifulSoup object
    soup = BeautifulSoup(response.text, "html.parser")

    #empty list to eventually store team data in
    teams = []

    #go through each team on the current page
    rows = soup.select("tr.team")

    for row in rows:
        name = row.select_one("td.name").get_text(strip=True)
        year = row.select_one("td.year").get_text(strip=True)
        wins = row.select_one("td.wins").get_text(strip=True)
        losses = row.select_one("td.losses").get_text(strip=True)
        overtime_losses = row.select_one("td.ot-losses").get_text(strip=True)
        if overtime_losses == "":
            overtime_losses = 0
        else:
            overtime_losses = int(overtime_losses)
        win_percentage = row.select_one("td.pct").get_text(strip=True)
        goals_for = row.select_one("td.gf").get_text(strip=True)
        goals_against = row.select_one("td.ga").get_text(strip=True)

        team = TeamSeason(
            name,
            year = int(year),
            wins = int(wins),
            losses = int(losses),
            overtime_losses = int(overtime_losses),
            win_percentage = float(win_percentage),
            goals_for = int(goals_for),
            goals_against = int(goals_against)
            )
        
        teams.append(team)
    return teams

# Finds the team with the most wins
def get_wins(team):
    return team.wins


# Finds the team with the highest win percentage
def get_win_percentage(team):
    return team.win_percentage


# Finds the team with the greatest goal differential
def get_goal_differential(team):
    return team.goal_differential()

# collects info from all pages
hockey_info = []
page_number = 1

while True:
    url = f"https://www.scrapethissite.com/pages/forms/?page_num={page_number}"
    page_teams = scrape_page(url)
  
    if len(page_teams) == 0:
        break

    hockey_info.extend(page_teams)
    page_number += 1

# converts objects into dictionaries
team_dictionaries = [team.to_dictionary() for team in hockey_info]

#create DataFrame and CSV
df = pandas.DataFrame(team_dictionaries)

df.to_csv("hockey_team_statistics.csv", index=False)

print("CSV file successfully created!")

# Summary
print("\nHOCKEY TEAM STATISTICS SUMMARY")
print("--------------------------------")

print("Total records collected:", len(hockey_info))

# Count team-seasons with winning records
winning_teams = 0

for team in hockey_info:
    if team.winning_record():
        winning_teams += 1

print("Team-seasons with winning records:", winning_teams)

# Team with most wins
most_wins = max(hockey_info, key=get_wins)

print("\nTeam with most wins:")
print(most_wins.team, most_wins.year, most_wins.wins)


# Team with highest win percentage
highest_percentage = max(hockey_info, key=get_win_percentage)

print("\nTeam with highest win percentage:")
print(highest_percentage.team, highest_percentage.year, highest_percentage.win_percentage)


# Team with greatest goal differential
greatest_differential = max(hockey_info, key=get_goal_differential)

print("\nTeam with greatest goal differential:")
print(
    greatest_differential.team,
    greatest_differential.year,
    greatest_differential.goal_differential()
)