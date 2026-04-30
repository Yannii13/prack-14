import random
orig = [[random.randint(-10,10) for _ in range(5)] for _ in range(4)]
print("Исходный:", orig)
filt = [[x for x in row if x > 0] for row in orig]
print("Отфильтрованный:", filt)
