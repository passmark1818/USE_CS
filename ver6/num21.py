def f(x, y):
    if (x == 3 or x == 5) and y <= 49: return True
    if x == 5 and y > 49: return False
    if y <= 49: return False
    
    if x % 2 == 0:
        return f(x + 1, y - 2) or f(x + 1, y - 5) or f(x + 1, y // 3)
    else:
        return f(x + 1, y - 2) and f(x + 1, y - 5) and f(x + 1, y // 3) 
def f1(x, y):
    if x == 3 and y <= 49: return True
    if x == 3 and y > 49: return False
    if y <= 49: return False
    
    if x % 2 == 0:
        return f1(x + 1, y - 2) or f1(x + 1, y - 5) or f1(x + 1, y // 3)
    else:
        return f1(x + 1, y - 2) and f1(x + 1, y - 5) and f1(x + 1, y // 3) 
for y in range(50, 1000):
    if f(1, y) and not f1(1, y):
        print(y) 
