from typing import List
# class Solution:
#     def finalPrices(self, prices: List[int]) -> List[int]:

#         for i in range(len(prices)-1):
#             for j in range(i+1,len(prices)):
#                 if prices[i] > prices[j]:
#                     prices[i] -= prices[j]
#                     break 
#         return prices


class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        output = prices
        stack = []
        for i in range(len(prices)):
            while len(stack)!= 0 and prices[i] <= prices[stack[-1]]:
                index = stack.pop()
                output[index] -= prices[i]
            stack.append(i)
        return output
    
prices = [10,1,1,6]
cls = Solution()
print(cls.finalPrices(prices))
