from sympy import isprime

def R(p):
    prod = 1
    for x in range(p):
        prod = prod * (pow(x, 3) - 3*x + 4)
        print(x, prod % p)
        if prod % p == 0:
            return 0
    return prod % p

if __name__ == "__main__":
    p_x = []
    for x in range(1_100_000_001):
        p_x.append(pow(x, 3) - 3*x + 4)
        if x == 100_000_000 or x == 500_000_000: print(x)
        
    for p in range(1_000_000_000, 1_100_000_001):
        print(p)
        if isprime(p):
            #print(p)
            print(R(p))