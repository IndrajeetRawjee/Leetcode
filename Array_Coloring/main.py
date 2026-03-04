from typing import List
from sys import stdin, stdout
def Solve(arr: List[int]):

    for i in range(len(arr)-1):
        if arr[i]%2 == arr[i+1]%2:
            return "NO"
    return "YES" 


def Main():
    # Read all input at once
    input_data = stdin.read().split()
    if not input_data:
        return

    t = int(input_data[0])
    
    current_idx = 1
    for _ in range(t):

        n = int(input_data[current_idx])
        current_idx += 1
        

        data = [int(x) for x in input_data[current_idx : current_idx + n]]
        current_idx += n

        result = Solve(data)
        print(result)

if __name__ == "__main__":
    Main()