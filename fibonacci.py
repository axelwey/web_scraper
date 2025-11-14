def fib(n):
    print(f"functie aangeroepen met: {n}")
    if n <= 0:
        return "Geef een positief getal in."
    if n==1 or n==2:
        return 1
    return fib(n-1)+fib(n-2)
    
for getal in range(11):
    print(f"fib({getal}): {fib(int(getal))}")

