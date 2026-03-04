from typing import List


def Solution(n: int, h: int, l: int, arr:List[int]):
    
    counter = 0

    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            val1 = arr[i]
            val2 = arr[j]
            
            if 1 <= val1 <= h and 1 <= val2 <= l:
                counter +=1      

    return counter
    


def main():
    # Read number of test cases
    try:
        t_str = input()
        if not t_str: return
        t = int(t_str)
    except EOFError:
        return

    for _ in range(t):
        # Read n, h, and l from the first line of the test case
        # map(int, ...) converts the list of strings into integers
        n, h, l = map(int, input().split())
        
        # Read the entire array from the second line
        arr = list(map(int, input().split()))
        
        # Pass the array into your solution
        result = Solution(n, h, l, arr)
        print(result)

if __name__ == "__main__":
    main()