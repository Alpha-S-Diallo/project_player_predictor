class Team:
    def __init__(self, name):
        self.name = name
        self.players = []

    def add_player(self, player):
        self.players.append(player)

    def get_players_by_position(self, position):
        # return the players in the team that play in the given position p
        return [p for p in  self.players if p.position == position]

    def __repr__(self):
        return f"{self.name} ({len(self.players)} players)"