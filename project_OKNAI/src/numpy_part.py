import numpy as np


def show_numpy(results, with_finish):
    values = np.array([row["grid"] for row in results])
    average = values.mean()
    above_average = values[values > average]

    table = np.array([[row["grid"], row["finish"]] for row in with_finish])

    print("\nNumPy")
    print(f"Форма массива стартовых мест: {values.shape}")
    print(f"Среднее стартовое место: {average:.2f}")
    print(f"Наибольший номер стартового места: {values.max()}")
    print(f"Значений выше среднего: {len(above_average)}")
    print(f"Форма таблицы стартовых и итоговых мест: {table.shape}")
    print("Первые три строки таблицы:")
    print(table[:3, :2])
