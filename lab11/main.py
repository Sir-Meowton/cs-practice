import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path(__file__).resolve().parent / "charts"
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]


def plot_library(ax):
    ax.plot(days, visitors, marker="o")
    ax.set_title("Посещения библиотеки за неделю")
    ax.set_xlabel("День недели")
    ax.set_ylabel("Посетители, чел.")
    ax.grid()


def plot_courses(ax):
    bars = ax.bar(courses, students)
    ax.bar_label(bars, padding=3)
    ax.set_title("Запись на факультативы")
    ax.set_xlabel("Факультатив")
    ax.set_ylabel("Студенты, чел.")
    ax.set_ylim(0, 40)


def save_chart(fig, filename):
    fig.tight_layout()
    fig.savefig(charts / filename)
    plt.close(fig)


def main():
    fig, ax = plt.subplots()
    plot_library(ax)
    save_chart(fig, "01_library.png")

    fig, ax = plt.subplots()
    plot_courses(ax)
    save_chart(fig, "02_courses.png")


if __name__ == "__main__":
    main()
