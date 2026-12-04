def f(t, k):
    if t > k: return 0
    if t == k: return 1
    if t < k:
        return f(t + 1, k) + f(t * 2, k) + f(t * 3, k)
print(f(2, 8) * f(8, 30))