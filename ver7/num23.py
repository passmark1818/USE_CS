def f(t, k):
    if t > k: return 0
    if t == k: return 1
    if t < k:
        return f(t + 1, k) + f(t * 2, k) + f(t * 3, k)
print(f(3, 9) * f(9, 30))