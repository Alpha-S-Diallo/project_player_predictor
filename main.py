from scoring import score_match, score_fixed_lineup, score_player
import seed
import random
from lineup import generate_lineup
from visualize import show_all

barcelona   = seed.barcelona
real_madrid = seed.real_madrid
atletico    = seed.atletico
liverpool   = seed.liverpool
arsenal     = seed.arsenal
man_city    = seed.man_city
chelsea     = seed.chelsea
tottenham   = seed.tottenham
man_united  = seed.man_united
psg         = seed.psg
lyon        = seed.lyon



# maps each lineup slot to the player position that fills it
SLOT_TO_POSITION = {
    "GK":  "GK",  "RB":  "RB",  "LB":  "LB",
    "RCB": "CB",  "LCB": "CB",
    "CDM": "CDM", "LCM": "CM",  "RCM": "CM",
    "LW":  "LW",  "RW":  "RW",  "ST":  "ST",
}


def simulate_game_n_times(n, team1, team2):
    """Quick summary of who wins across n random simulations."""
    team1_wins, team2_wins = 0, 0
    for _ in range(n):
        result = score_match(team1, team2)
        if result == "Draw":
            continue
        if "Team1" in result[0]:
            team1_wins += 1
        else:
            team2_wins += 1
    return {team1.name: team1_wins, team2.name: team2_wins}


def generate_population(team, size):
    """Create 'size' random valid lineups for the team."""
    return [generate_lineup(team) for _ in range(size)]


def lineup_win_rate(fixed_lineup, opponent, n_sims):
    """
    Test the same fixed lineup against n_sims random opponent lineups.
    Returns win rate as a float between 0.0 and 1.0.
    """
    wins = sum(1 for _ in range(n_sims) if score_fixed_lineup(fixed_lineup, opponent))
    return wins / n_sims


def mutate(lineup, team):
    """
    Find the weakest player in the lineup (lowest score for their slot) and swap
    them for a different valid option at the same position.
    Returns a new lineup with that one change applied.
    """
    new_lineup = dict(lineup)

    # target the slot whose current player scores worst for that role
    worst_slot = min(new_lineup.keys(), key=lambda slot: score_player(new_lineup[slot], slot))
    position = SLOT_TO_POSITION[worst_slot]

    already_used = set(new_lineup.values())
    alternatives = [p for p in team.players if p.position == position and p not in already_used]

    if alternatives:
        new_lineup[worst_slot] = random.choice(alternatives)

    return new_lineup


def find_best_lineup(my_team, opponent, pop_size=20, generations=30, survivors=5, sims=100):
    """
    Evolutionary algorithm that finds the best lineup for my_team against opponent.

    Each generation:
      1. Score every lineup by win rate over 'sims' simulations
      2. Keep the top 'survivors' lineups
      3. Fill back up to pop_size by mutating the survivors
    Returns the best lineup found and its win rate.
    """
    population = generate_population(my_team, pop_size)

    history_rates   = []
    history_lineups = []

    overall_best_rate   = 0
    overall_best_lineup = None

    for gen in range(generations):
        scored = [(lineup_win_rate(lineup, opponent, sims), lineup) for lineup in population]
        scored.sort(key=lambda x: x[0], reverse=True)

        best_rate, best_lineup = scored[0]
        print(f"Generation {gen + 1}: best win rate = {round(best_rate * 100, 1)}%")

        history_rates.append(best_rate)
        history_lineups.append(dict(best_lineup))

        if best_rate > overall_best_rate:
            overall_best_rate   = best_rate
            overall_best_lineup = dict(best_lineup)

        survivors_list = [lineup for _, lineup in scored[:survivors]]

        population = list(survivors_list)
        while len(population) < pop_size:
            parent = random.choice(survivors_list)
            population.append(mutate(parent, my_team))

    print(f"\nBest lineup win rate: {round(overall_best_rate * 100, 1)}%")
    print("Players:")
    for slot, player in overall_best_lineup.items():
        print(f"  {slot}: {player.name}")

    show_all(history_rates, history_lineups)

    return overall_best_lineup, overall_best_rate


find_best_lineup(barcelona, psg)
