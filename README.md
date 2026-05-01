# Football Lineup Optimizer

Finds the best possible starting lineup for a football team against a specific opponent using an evolutionary algorithm. Produces two visualizations: a win-rate chart and a lineup evolution diagram.

---

## What it does

1. Generates 20 random valid 4-3-3 lineups for your team
2. Tests each lineup against 100 random opponent lineups and scores it by win rate
3. Keeps the top 5 lineups and mutates them to create the next generation
4. Repeats for 30 generations, printing the best win rate each time
5. Outputs the best lineup found, saves `win_rate.png` and `lineup_evolution.png`

---

## How to run

```bash
python main.py
```

To change the matchup, edit the last line of `main.py`:

```python
find_best_lineup(barcelona, arsenal)   # change either team here
```

Available teams: `barcelona`, `real_madrid`, `atletico`, `liverpool`, `arsenal`, `man_city`, `chelsea`, `tottenham`, `man_united`, `psg`, `lyon`

---

## Files

| File | What it does |
|------|-------------|
| `main.py` | Entry point — runs the optimizer and prints results |
| `seed.py` | All 11 teams and their players with real stats |
| `players_class.py` | `Player` class with attributes (shooting, passing, defending, physical, dribbling, pace) |
| `team.py` | `Team` class that holds a squad of players |
| `lineup.py` | Builds a random valid 4-3-3 from a team's squad |
| `scoring.py` | Calculates attack/defense values and simulates match outcomes |
| `visualize.py` | Draws the win-rate chart and pitch diagrams using matplotlib |

---

## Formation

The optimizer uses a fixed **4-3-3** shape:

```
         LW   ST   RW
       LCM   CDM   RCM
    LB   LCB   RCB   RB
               GK
```

---

## Requirements

Python 3.10+ with `matplotlib`. Install with:

```bash
pip install matplotlib
```
