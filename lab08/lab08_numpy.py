import numpy as np

# Задания 1 и 2. Массивы и срезы вектора.
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours:", hours)
print("shape, ndim, size, dtype:", hours.shape, hours.ndim, hours.size, hours.dtype)
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Индексы 2–5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("Обратный порядок:", hours[::-1])

# Задание 3. Строки и столбцы таблицы.
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])
print("shape, ndim, size:", temperatures.shape, temperatures.ndim, temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
print("Фрагмент 2 на 2:\n", temperatures[:2, 1:3])

# Задание 4. Прямоугольные срезы.
matrix = np.arange(1, 26).reshape(5, 5)
first_rows = matrix[:3]
last_rows = matrix[-2:]
first_columns = matrix[:, :2]
rectangle = matrix[1:4, 2:5]
corner = matrix[-2:, -2:]

print("Первые три строки:\n", first_rows, "\nФорма:", first_rows.shape)
print("Последние две строки:\n", last_rows, "\nФорма:", last_rows.shape)
print("Первые два столбца:\n", first_columns, "\nФорма:", first_columns.shape)
print("Прямоугольник:\n", rectangle, "\nФорма:", rectangle.shape)
print("Правый нижний угол:\n", corner, "\nФорма:", corner.shape)
