from typing import List
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        largest_rect_area = 0
        stack = []
        
        for i in range(len(heights)):
            
            cur_rect_area = heights[i]
            joint_stack_area = 0
            if len(stack) != 0:
                joint_stack_area = min(heights[i],stack[-1]) * 2
                
            if cur_rect_area > joint_stack_area:
                stack.pop()    
            stack.append(heights[i])

        return largest_rect_area
    

heights = [2,1,5,6,2,3]
cls = Solution()

print(cls.largestRectangleArea(heights))