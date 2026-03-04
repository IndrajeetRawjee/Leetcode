from typing import List

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        output = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while len(stack) != 0 and temperatures[i] > temperatures[stack[-1]]:
                index = stack.pop()
                output[index] += i
            stack.append(i)
        return output


temperatures = [73,74,75,71,69,72,76,73]
cls = Solution()
print(cls.dailyTemperatures(temperatures))