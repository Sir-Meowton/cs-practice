from load_data import PROJECT_DIR, load_results
from numpy_part import show_numpy
from charts import save_charts


def points_by_team(results):
    totals = {}
    for row in results:
        team = row["team"]
        totals[team] = totals.get(team, 0) + row["points"]
    return totals


def points_by_round(results):
    stages = {}
    for row in results:
        number = row["round"]
        if number not in stages:
            stages[number] = {"round": number, "track": row["track"], "McLaren": 0, "Ferrari": 0}
        if row["team"] in ("McLaren", "Ferrari"):
            stages[number][row["team"]] += row["points"]
    return [stages[number] for number in sorted(stages)]


def scoring_stats(rows):
    scored = sum(1 for row in rows if row["points"] > 0)
    return scored, len(rows), 100 * scored / len(rows)


def places_gained(row):
    return row["grid"] - row["finish"]


def make_report(results, team_points, by_round, with_finish):
    leader = max(team_points, key=team_points.get)
    first_ten = [row for row in results if row["grid"] <= 10 and row["status"] != "DNS"]
    rest = [row for row in results if row["grid"] > 10 and row["status"] != "DNS"]
    first_scored, first_count, first_share = scoring_stats(first_ten)
    rest_scored, rest_count, rest_share = scoring_stats(rest)
    best_gain = max(places_gained(row) for row in with_finish)
    average_gain = sum(places_gained(row) for row in with_finish) / len(with_finish)
    average_points = sum(row["points"] for row in results) / len(results)

    lines = [
        "Формула-1. Результаты Гран-при сезона 2024",
        f"Строк в CSV: {len(results)}",
        f"Среднее число очков на запись: {average_points:.2f}",
        f"Лидер по очкам в Гран-при: {leader}, {team_points[leader]}",
        "",
        "Очки по командам:",
    ]
    for team in sorted(team_points, key=team_points.get, reverse=True):
        lines.append(f"{team}: {team_points[team]}")

    lines.extend(["", "Очки по этапам (McLaren / Ferrari):"])
    for row in by_round:
        lines.append(f'{row["round"]:2}. {row["track"]}: {row["McLaren"]} / {row["Ferrari"]}')

    lines.extend([
        "",
        "Сравнение стартовых групп (DNS исключены):",
        f"Места 1–10: {first_scored} из {first_count} набрали очки ({first_share:.1f}%).",
        f"Места 11 и дальше: {rest_scored} из {rest_count} набрали очки ({rest_share:.1f}%).",
        f"Разница: {first_share - rest_share:.1f} процентного пункта.",
        "",
        f"Записей с числовым местом в итоговом протоколе: {len(with_finish)}",
        f"Среднее изменение позиции (старт минус итог): {average_gain:+.2f}",
        f"Максимальный выигрыш позиций: {best_gain:+d}",
    ])
    for row in with_finish:
        if places_gained(row) == best_gain:
            lines.append(f'{row["driver"]}, {row["track"]}: {row["grid"]} → {row["finish"]}')

    return "\n".join(lines) + "\n"


def main():
    results = load_results()
    with_finish = [row for row in results if row["finish"] is not None and row["status"] != "DNS"]
    team_points = points_by_team(results)
    by_round = points_by_round(results)

    report = make_report(results, team_points, by_round, with_finish)
    results_dir = PROJECT_DIR / "results"
    results_dir.mkdir(exist_ok=True)
    (results_dir / "answers.txt").write_text(report, encoding="utf-8")
    print(report, end="")

    show_numpy(results, with_finish)
    gains = [places_gained(row) for row in with_finish]
    save_charts(PROJECT_DIR / "charts", team_points, by_round, gains, with_finish)


if __name__ == "__main__":
    main()
