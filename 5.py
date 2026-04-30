N = int(input("Сколько предметов можно взять? "))
values = [int(x) for x in input("Введите ценности предметов через пробел: ").split()]
values.sort(reverse=True)
selected = values[:N]
total = sum(selected)
print(total)