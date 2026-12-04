def f(t, k):
    if t > k or t == 18: return 0
    if t == k: return 1
    if t < k:
        return f(t + 1, k) + f(t + 4, k) + f(t * 2, k)
print(f(4, 11) * f(11, 28))