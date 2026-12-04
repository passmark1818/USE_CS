def f(t, e):
    if t < e or t == 7: return 0
    if t == e: return 1
    if t > e:
        return f(t - 1, e) + f(t - 4, e) + f(t // 2, e)
print(f(25, 10) * f(10, 3))