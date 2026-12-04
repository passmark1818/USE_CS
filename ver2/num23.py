def f(t, e):
    if t > e: return 0
    if t == e: return 1
    if t < e:
        if t % 10 > t // 10 % 10:
            m = str(t)
            mn = int(m[0] + m[2] + m[1])
            return f(mn, e) + f(t + 1, e)
        else:
            return f(t + 1, e)
print(f(110, 154))
    