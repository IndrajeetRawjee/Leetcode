import sys

def get_input():
    for line in sys.stdin:
        for word in line.split():
            yield word

def Solve(n):
    # Keep your specific logic for 2
    if n <= 3:
        return n
    
    # Mathematical O(1) replacement for the loop
    # If n is even, result is 0. If n is odd, result is 1.
    return n % 2

def Main():
    tokens = get_input()
    try:
        line = next(tokens)
        t = int(line)
        for _ in range(t):
            n = int(next(tokens))
            print(Solve(n))
    except StopIteration:
        pass

if __name__ == "__main__":
    Main()