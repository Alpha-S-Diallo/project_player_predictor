class Player:
    def __init__(self, name, position, team, shooting, passing, defending, physical, dribbling, pace):
        self.name = name
        self.position = position
        self.team = team
        self.shooting = int(shooting)
        self.passing = int(passing)
        self.defending = int(defending)
        self.physical = int(physical)
        self.dribbling = int(dribbling)
        self.pace = int(pace)
        self.score = 0

    def __repr__(self):
        return f"{self.name} ({self.position}, {self.team})"
    

    