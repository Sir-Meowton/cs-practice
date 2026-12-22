import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def save_charts(folder, team_points, by_round, gains, with_finish):
    folder.mkdir(exist_ok=True)

    fig, ax = plt.subplots(figsize=(11, 4))
    rounds = [row["round"] for row in by_round]
    for team in ("McLaren", "Ferrari"):
        ax.plot(rounds, [row[team] for row in by_round], marker="o", label=team)
    ax.set(title="Очки McLaren и Ferrari по этапам", xlabel="Номер этапа", ylabel="Очки")
    ax.set_xticks(rounds)
    ax.legend()
    ax.grid(axis="y", alpha=0.25)
    fig.savefig(folder / "points_by_round.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    ranked = sorted(team_points, key=team_points.get)
    ax.barh(ranked, [team_points[team] for team in ranked], color="#326e91")
    ax.set(title="Очки команд в Гран-при сезона 2024", xlabel="Очки", ylabel="Команда")
    ax.set_xlim(left=0)
    fig.savefig(folder / "points_by_team.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4))
    bins = [place - 0.5 for place in range(min(gains), max(gains) + 2)]
    ax.hist(gains, bins=bins, color="#326e91", edgecolor="white")
    ax.axvline(0, color="#333333", linestyle="--")
    ax.set(title="Распределение изменений позиции", xlabel="Мест отыграно", ylabel="Число результатов")
    fig.savefig(folder / "places_gained.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 6))
    start = [row["grid"] for row in with_finish]
    finish = [row["finish"] for row in with_finish]
    last_place = max(max(start), max(finish))
    ax.scatter(start, finish, alpha=0.28, color="#326e91")
    ax.plot([1, last_place], [1, last_place], linestyle="--", color="#333333")
    ax.set(title="Стартовое и итоговое места", xlabel="Место на старте", ylabel="Место в протоколе")
    ax.set_aspect("equal")
    fig.savefig(folder / "start_vs_finish.png", dpi=160, bbox_inches="tight")
    plt.close(fig)
