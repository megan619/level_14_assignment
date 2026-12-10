class TeamSeason:
    def __init__(
        self,
        team, 
        year,
        wins,
        losses,
        overtime_losses,
        win_percentage,
        goals_for,
        goals_against
    ):

        self.team = team
        self.year = year
        self.wins = wins
        self.losses = losses
        self.overtime_losses = overtime_losses
        self.win_percentage = win_percentage
        self.goals_for = goals_for
        self.goals_against = goals_against

    def goal_differential(self):
        return self.goals_for - self.goals_against

    # A winning record means more wins than total losses.
    # Overtime losses are counted as losses.
    def winning_record(self):
        return self.wins > self.losses + self.overtime_losses

    # Converts the team object into a dictionary.
    # Pandas will use these dictionaries to create rows.
    def to_dictionary(self):
        return {
            "Team": self.team,
            "Year": self.year,
            "Wins": self.wins,
            "Losses": self.losses,
            "Overtime Losses": self.overtime_losses,
            "Win Percentage": self.win_percentage,
            "Goals For": self.goals_for,
            "Goals Against": self.goals_against
        }

    