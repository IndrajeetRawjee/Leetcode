from typing import List
# class Solution:
#     def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
#         # find range
#         answer_range = list(range(1,len(nums)+1))
#         seen = set(nums)
#         for i in range(len(nums)):
#             if nums[i] in answer_range :
#                 print(nums[i])
#                 print(answer_range.pop(answer_range.index(nums[i])))
#         return answer_range

class Solution:
    def buildArray(self, target: List[int], n: int) -> List[str]:
        #[1,2]
        #[]
        counter = 0
        res = []
        for i in range(1,n+1):
            if counter == len(target):
                break
            res.append("Push")
            if target[counter] != i:
                counter += 1
            else: res.append("Pop")
            
        return res
                


target = [1,2]
n = 4

cls = Solution()
print(cls.buildArray(target,n))