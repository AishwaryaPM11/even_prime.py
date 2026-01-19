import sys

def even_odd_prime(n):
    even_odd = "Even" if n % 2 == 0 else "Odd"
    if n < 2:
        prime = False
    else:
        prime = all(n % i != 0 for i in range(2, int(n**0.5)+1))
    return even_odd, prime

if __name__ == "__main__":
    if len(sys.argv) > 1:
        n = int(sys.argv[1])
    else:
        n = int(input("Enter number: "))
    print(even_odd_prime(n))