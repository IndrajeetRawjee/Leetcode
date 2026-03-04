from typing import List
class Solution:
    def exclusiveTime(self, n: int, logs: List[str]) -> List[int]:
        res = [0]*n
        stack = []
        for log in logs:
            log = log.split(':')
            id = int(log[0])
            time = int(log[2])
            if log[1] == "start":
                stack.append((id,time))
            else:
                current_id,current_time = stack.pop()
                cpu_time = time - current_time +1
                res[current_id] += cpu_time
                if len(stack) != 0:
                    res[stack[-1][0]] -= cpu_time
        return res
            

n = 2
logs = ["0:start:0","1:start:2","1:end:5","0:end:6"]

cls = Solution()
print(cls.exclusiveTime(n,logs))
        