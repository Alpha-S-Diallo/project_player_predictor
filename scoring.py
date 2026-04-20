import lineup
from lineup import generate_lineup
import team
import random


ATTACK_POSITIONS = {"ST", "LW", "RW"}
MID_POSITIONS    = {"LCM", "RCM"}
DEFENSE_POSITIONS = {"LCB", "RCB", "LB", "RB", "GK", "CDM"}

role_weights = {
    "GK":  {"shooting": 0.0, "passing": 0.1, "defending": 0.5, "physical": 0.3, "dribbling": 0.0, "pace": 0.1},
    "RB":  {"shooting": 0.1, "passing": 0.2, "defending": 0.3, "physical": 0.2, "dribbling": 0.1, "pace": 0.1},
    "LCB": {"shooting": 0.0, "passing": 0.1, "defending": 0.5, "physical": 0.3, "dribbling": 0.0, "pace": 0.1},
    "RCB": {"shooting": 0.0, "passing": 0.1, "defending": 0.5, "physical": 0.3, "dribbling": 0.0, "pace": 0.1},
    "LB":  {"shooting": 0.1, "passing": 0.2, "defending": 0.3, "physical": 0.2, "dribbling": 0.1, "pace": 0.1},
    "CDM": {"shooting": 0.0, "passing": 0.2, "defending": 0.4, "physical": 0.2, "dribbling": 0.1, "pace": 0.1},
    "LCM": {"shooting": 0.1, "passing": 0.3, "defending": 0.1, "physical": 0.1, "dribbling": 0.3, "pace": 0.1},
    "RCM": {"shooting": 0.1, "passing": 0.3, "defending": 0.1, "physical": 0.1, "dribbling": 0.3, "pace": 0.1},
    "LW":  {"shooting": 0.2, "passing": 0.1, "defending": 0.0, "physical": 0.1, "dribbling": 0.3, "pace": 0.3},
    "RW":  {"shooting": 0.2, "passing": 0.1, "defending": 0.0, "physical": 0.1, "dribbling": 0.3, "pace": 0.3},
    "ST":  {"shooting": 0.5, "passing": 0.1, "defending": 0.0, "physical": 0.2, "dribbling": 0.1, "pace": 0.1},
}



def score_player(player,position):
    weights = role_weights[position]
    score = (player.shooting * weights["shooting"] +
             player.passing * weights["passing"] +
             player.defending * weights["defending"] +
             player.physical * weights["physical"] +
             player.dribbling * weights["dribbling"] +
             player.pace * weights["pace"])
    return score




def score_team(team):
    lineup = generate_lineup(team)
    total_score = 0
    for position, player in lineup.items():
        player_score = score_player(player, position)
        total_score += player_score
    return total_score



def player_attack_value(player):
    return player.shooting * 0.4 + player.pace * 0.3 + player.dribbling * 0.3

def player_defense_value(player):
    return player.defending * 0.5 + player.physical * 0.3 + player.pace * 0.2

def lineup_attack(lineup):
    total = 0
    for pos, player in lineup.items():
        if pos in ATTACK_POSITIONS:
            total += player_attack_value(player)
        elif pos in MID_POSITIONS:
            total += player_attack_value(player) * 0.5
    return total

def lineup_defense(lineup):
    total = 0
    for pos, player in lineup.items():
        if pos in DEFENSE_POSITIONS:
            total += player_defense_value(player)
        elif pos in MID_POSITIONS:
            total += player_defense_value(player) * 0.5
    return total

def score_fixed_lineup(fixed_lineup, opponent_team):
    """Test a fixed lineup against a random opponent lineup. Returns True if fixed lineup wins."""
    opponent_lineup = generate_lineup(opponent_team)

    my_net = lineup_attack(fixed_lineup) - lineup_defense(opponent_lineup) * 0.7
    opp_net = lineup_attack(opponent_lineup) - lineup_defense(fixed_lineup) * 0.7

    my_net += random.gauss(0, 10)
    opp_net += random.gauss(0, 10)

    return my_net > opp_net


def score_match(team1, team2):
    lineup1 = generate_lineup(team1)
    lineup2 = generate_lineup(team2)

    # each team's attack is reduced by the opponent's defense
    team1_net = lineup_attack(lineup1) - lineup_defense(lineup2) * 0.7
    team2_net = lineup_attack(lineup2) - lineup_defense(lineup1) * 0.7

    # random noise so upsets can happen
    team1_net += random.gauss(0, 10)
    team2_net += random.gauss(0, 10)


    if team1_net > team2_net:
        return (team1.name+" Team1", round(team1_net, 1), round(team2_net, 1),lineup1,lineup2)
    
    elif team2_net > team1_net:
        return (team2.name+" Team2", round(team2_net, 1), round(team1_net, 1),lineup2,lineup1)
    else:
        return "Draw"
    




