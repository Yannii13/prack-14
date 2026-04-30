import random
m = [[random.randint(1,20) for _ in range(4)] for _ in range(5)]
for r in m: print(r)
row_sums = [sum(r) for r in m]
print("Суммы строк:", row_sums)
print("Общая сумма:", sum(row_sums))
max_idx = row_sums.index(max(row_sums))
print(f"Макс. строка {max_idx}: {m[max_idx]}, сумма={row_sums[max_idx]}")