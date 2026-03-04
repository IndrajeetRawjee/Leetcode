#Given an array nums, answer multiple queries about the sum of elements
# within a specific range [i, j].
#Example:
# Input: nums = [1, 2, 3, 4, 5, 6], i = 1, j = 3
# Output: 9
from typing import List 
def create_prefix_sum(nums:List[int]):
    prefix_sum_array = []
    current_total = 0
    for i,val in enumerate(nums):
        current_total += val
        prefix_sum_array.append(current_total)
        print(current_total)


create_prefix_sum([8,9,5,6,7,2])
