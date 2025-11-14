def deler(n,m):
    print(f"n={n} m={m}")
    if m==0:
        return n
    return deler(m,n%m)

test_paren = [(14, 21), (20, 8), (18, 27), (100, 25), (81, 57), (10, 6), (270, 192)]

for a, b in test_paren:
    print(f"deler({a}, {b}) = {deler(a, b)}")