from typing import List

def find_fib(n: int, memo: List[int]):
    if memo[n] != 0:
        return memo[n]
    if n <= 2: result =  1
    else:
        result = find_fib(n-1, memo) + find_fib(n-2, memo)
    memo[n] = result
    return result
n = 50
memo = [0] * (n+1)
print(find_fib(n,memo ))