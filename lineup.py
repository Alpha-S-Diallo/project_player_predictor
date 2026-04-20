import random

def get_candidates(team, position, used):
    """
    Goes through every player on the team and returns a list of players
    who play the given position and have not already been picked.
    """
    candidates = []
    for player in team.players:
        if player.position == position and player not in used:
            candidates.append(player)
    return candidates


def pick(team, position, used):
    """
    Gets the list of eligible players for a position, picks one randomly,
    adds them to the used list so they cant be picked again, and returns them.
    """
    candidates = get_candidates(team, position, used)
    chosen = random.choice(candidates)
    used.append(chosen)
    return chosen


def generate_lineup(team):
    """
    Builds a random valid 4-3-3 lineup from the given team.
    Each slot is filled with a randomly chosen eligible player.
    No player can appear in more than one slot.
    Returns a dictionary mapping each position slot to a player.
    """
    used = []

    lineup = {
        "GK":  pick(team, "GK",  used),
        "RB":  pick(team, "RB",  used),
        "RCB": pick(team, "CB",  used),
        "LCB": pick(team, "CB",  used),
        "LB":  pick(team, "LB",  used),
        "CDM": pick(team, "CDM", used),
        "LCM": pick(team, "CM",  used),
        "RCM": pick(team, "CM",  used),
        "LW":  pick(team, "LW",  used),
        "RW":  pick(team, "RW",  used),
        "ST":  pick(team, "ST",  used),
    }

    return lineup