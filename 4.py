import random
m = [[random.randint(0,9) for _ in range(5)] for _ in range(4)]
for r in m: print(r)
x = int(input("Введите число для поиска:"))
pos = [(i,j) for i in range(len(m)) for j in range(len(m[i])) if m[i][j]==x]
if pos:
    print(f"Найдено {len(pos)} раз(а):")
    for i,j in pos:
        print(f"({i},{j})")
else:
    print("Не найдено")