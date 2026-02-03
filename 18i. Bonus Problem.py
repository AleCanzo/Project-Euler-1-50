from sympy import isprime

def R(p):
    prod = 1
    for x in range(p):
        prod = prod * (pow(x, 3) - 3*x + 4)
        #print(x, prod)
        if prod % p == 0:
            return 0
    return prod % p

if __name__ == "__main__":
    for p in range(1_000_000_000, 1_100_000_001):
        if isprime(p):
            print(p)
            print(R(p))