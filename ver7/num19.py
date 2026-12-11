def f(x, y):
    if x == 3 and y <= 21: return True
    if x == 3 and y > 21: return False
    if y <= 21: return False
    if x % 2 == 0:
        return f(x + 1, y - 3) or f(x + 1, y - 7) or f(x + 1, y // 4)
    else:
        return f(x + 1, y - 3) and f(x + 1, y - 7) and f(x + 1, y // 4)
for y in range(22, 1000):
    if f(1, y):
        print(y)