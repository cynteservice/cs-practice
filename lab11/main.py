import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("lab11/charts")
charts.mkdir(exist_ok=True)

#задан е 1
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig, axes = plt.subplots()
axes.plot(days, visitors)
axes.set_title('Посещения библиотеки за неделю')
axes.set_xlabel('День')
axes.set_ylabel('Посетители')
fig.savefig('lab11/charts/01_library.png')

#задание 2
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, axes = plt.subplots()
graph = axes.bar(courses, students)
axes.bar_label(graph, padding=3)
axes.set_title('Запись на факультативы')
axes.set_xlabel('Факультатив')
axes.set_ylabel('Студенты, чел')
axes.set_ylim(0,40)
fig.savefig('lab11/charts/02_courses.png')

#заданий 3
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

fig, axes = plt.subplots()
axes.hist(travel_minutes, bins=6)
axes.grid()
axes.set_title('Время на дорогу до университета')
axes.set_xlabel('Время, мин')
axes.set_ylabel('Число студентов')
fig.savefig('lab11/charts/03_travel_time.png')

#задание4
study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

fig, axes = plt.subplots()
axes.scatter(study_hours, test_score, alpha=0.7, s=70)
axes.set_title('Подготовка и результат теста')
axes.set_xlabel('Подготовка, часы')
axes.set_ylabel('Баллы')
fig.savefig('lab11/charts/04_study_score.png')

#задание 5
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

axes[0].plot(days, visitors, marker="o")
axes[0].set_title("Посещения библиотеки за неделю")
axes[0].set_xlabel("День недели")
axes[0].set_ylabel("Посетители, чел")

bars = axes[1].bar(courses, students)
axes[1].bar_label(bars, padding=3)
axes[1].set_title("Запись на факультативы")
axes[1].set_xlabel("Факультатив")
axes[1].set_ylabel("Студенты, чел")
axes[1].set_ylim(0, 40)
fig.savefig(charts / "05_two_panels.png")

plt.show()