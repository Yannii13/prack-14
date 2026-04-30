matrix = [
    [3, 7, 2],
    [5, 1, 9],
    [6, 2, 4]
]
max_value = matrix[0][0]
max_i = 0  # строка
max_j = 0  # столбец
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if matrix[i][j] > max_value:
            max_value = matrix[i][j]
            max_i = i
            max_j = j
print(f"Максимальный элемент: {max_value}")
print(f"Его позиция: строка {max_i}, столбец {max_j}")