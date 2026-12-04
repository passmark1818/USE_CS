def f(t, k):
    if t < k: return 0
    if t == k: return 1
    if t > k:
        return f(t - 2, k) + f(t // 2, k)
print(f(52, 14) * f(14, 2))