import matplotlib.pyplot as plt
import matplotlib.patches as patches

SLOT_COORDS = {
    "GK":  (0.5,  0.08),
    "RB":  (0.82, 0.24),
    "RCB": (0.62, 0.22),
    "LCB": (0.38, 0.22),
    "LB":  (0.18, 0.24),
    "CDM": (0.5,  0.42),
    "RCM": (0.72, 0.57),
    "LCM": (0.28, 0.57),
    "RW":  (0.82, 0.74),
    "LW":  (0.18, 0.74),
    "ST":  (0.5,  0.86),
}


def _draw_pitch(ax):
    ax.set_facecolor("#2d8a2d")
    ax.add_patch(patches.Rectangle((0.05, 0.02), 0.90, 0.96, fill=False, edgecolor="white", lw=2))
    ax.axhline(0.5, color="white", lw=1.5, xmin=0.055, xmax=0.945)
    ax.add_patch(patches.Circle((0.5, 0.5), 0.1, fill=False, color="white", lw=1.5))
    ax.add_patch(patches.Rectangle((0.25, 0.02), 0.50, 0.16, fill=False, edgecolor="white", lw=1.5))
    ax.add_patch(patches.Rectangle((0.25, 0.82), 0.50, 0.16, fill=False, edgecolor="white", lw=1.5))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")


def _draw_lineup(ax, lineup, title, changed_slots=None):
    _draw_pitch(ax)
    ax.set_title(title, color="white", fontsize=9, fontweight="bold", pad=5)

    for slot, player in lineup.items():
        x, y = SLOT_COORDS[slot]
        dot_color = "#ffcc00" if changed_slots and slot in changed_slots else "white"

        ax.add_patch(patches.Circle((x, y), 0.072, color=dot_color, zorder=3))
        ax.text(x, y + 0.015, slot, ha="center", va="center",
                fontsize=5.5, fontweight="bold", color="#1a1a1a", zorder=4)

        last_name = player.name.split()[-1]
        ax.text(x, y - 0.09, last_name, ha="center", va="top",
                fontsize=5.5, color="white", zorder=4)


def plot_win_rates(history_rates):
    fig, ax = plt.subplots(figsize=(9, 4))
    fig.patch.set_facecolor("#1a1a2e")
    ax.set_facecolor("#1a1a2e")

    gens = list(range(1, len(history_rates) + 1))
    pct  = [r * 100 for r in history_rates]

    ax.plot(gens, pct, color="#ffcc00", lw=2.5, marker="o", markersize=4)
    ax.fill_between(gens, pct, alpha=0.15, color="#ffcc00")

    ax.set_xlabel("Generation", color="white", fontsize=11)
    ax.set_ylabel("Best Win Rate (%)", color="white", fontsize=11)
    ax.set_title("Win Rate Improvement Over Generations", color="white", fontsize=13, fontweight="bold")
    ax.tick_params(colors="white")
    for spine in ax.spines.values():
        spine.set_color("#444")

    plt.tight_layout()
    plt.savefig("win_rate.png", dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.show()


def plot_evolution(history_lineups, history_rates):
    n = len(history_lineups)
    # pick 4 evenly spaced snapshots
    indices = sorted({0, n // 3, (2 * n) // 3, n - 1})

    fig, axes = plt.subplots(1, len(indices), figsize=(4 * len(indices), 6))
    fig.patch.set_facecolor("#1a1a2e")

    for ax, idx in zip(axes, indices):
        lineup = history_lineups[idx]
        rate   = history_rates[idx]

        # highlight slots that changed compared to the previous snapshot
        if idx == 0:
            changed = None
        else:
            prev = history_lineups[idx - 1]
            changed = {slot for slot in lineup if lineup[slot] != prev.get(slot)}

        _draw_lineup(ax, lineup, f"Gen {idx + 1}  —  {round(rate * 100, 1)}%", changed_slots=changed)

    fig.suptitle(
        "Lineup Evolution  (yellow = player changed from previous snapshot)",
        color="white", fontsize=12, fontweight="bold"
    )
    plt.tight_layout()
    plt.savefig("lineup_evolution.png", dpi=150, bbox_inches="tight", facecolor="#1a1a2e")
    plt.show()


def show_all(history_rates, history_lineups):
    plot_win_rates(history_rates)
    plt.close('all')
    plot_evolution(history_lineups, history_rates)
    plt.close('all')
