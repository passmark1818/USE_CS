def f(t, k):
    if t < k: return 0
    if t == k: return 1
    if t > k:
        return f(t - 2, k) + f(t // 2, k)
print(f(50, 11) * f(11, 2))
    