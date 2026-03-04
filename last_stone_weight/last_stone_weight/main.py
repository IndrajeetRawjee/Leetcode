from typing import List

class Solution:
    def lastStoneWeight(self, stones: List[int]):
        n = len(stones)
        val = 0
        for i in range(n//2-1,-1,-1):
            self.Heapify(stones,n,i, val)
        return stones 
    
    def Heapify(self, arr: List[int],n,i, val):
        largest = i
        left = (2 * i) + 1
        right = (2 * i) + 2

        if left < n and arr[left] > arr[largest]:
            largest = left
        if right < n and arr[right] > arr[largest]:
            largest = right
        second_index  = 0
        if left < n and right < n and arr[right] > arr[left]:
            second_index = right
        else:
            second_index = left

        # crash largest and second largest

        if largest != i:
            swap = arr[i]
            arr[i] = arr[largest] - arr[second_index]
            arr[largest] = swap
            arr.pop(second_index) 
            val += arr[largest]
            self.Heapify(arr, n, largest, val)


stones = [2,7,4,1,8,1]
cls = Solution()

print(cls.lastStoneWeight(stones))