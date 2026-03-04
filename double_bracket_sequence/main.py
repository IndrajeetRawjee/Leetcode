from typing import List
from sys import stdin, stdout

def Solve(ans: str):
    # Dictionary -> map brackets
    # Create arr
    # Append keys to stack. If found values, remove the key
    # if stack is empty after the end, return true
    # if value's match is not found, return false
    counter = 0
    arr = list(ans)
    dict = {  "]":"[",
              ")":"("  } 
    checker = []

    for i in arr:
        if i in dict.values():
             checker.append(i)
        if i in dict.keys() and dict[i] in checker:
            checker.remove(dict[i])
        
        if i in dict.keys() and not dict[i] in checker:
                counter += 1
    return counter


def main():
    data = input()
    print(Solve(data))

if __name__ == "__main__":
    main()