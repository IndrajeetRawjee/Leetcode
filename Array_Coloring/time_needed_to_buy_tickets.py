from typing import List

class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        #[0,1,2,3,4....,n-1] --> Person
        # [0]*n --> tickets
        # Track movement of kth person goes from 0 to n-1 
        # movement = 0
        # Conditions:
        # Each person can take only one ticket and get back in line for more tickets
        #       if 
        #       if tickets[i] > 1: 
        #            do both dequeue and enqueue
        #            if k == 0: k = n-1 movement += 1
        #            else k -= 1
        #       if ticket[i] == 1: then dequeue [person] 
        #            if k == 0: break
        movement = 0
        i = 0
        while len(tickets) > 0 and tickets[k] > 0:
            if tickets[i] > 1:
                remaining_ticket = tickets.pop(0) - 1
                tickets.append(remaining_ticket)
                movement += 1
                if k == 0:
                    k = len(tickets)-1
                else:
                    k -= 1
            else:
                tickets.pop(0)
                movement += 1
                if k == 0:
                    return movement
                else:
                    k -= 1

        return movement

cls = Solution()
tickets = [2,3,2]
k = 2
print(cls.timeRequiredToBuy(tickets, k))