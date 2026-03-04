
class Solution:
    def check_winner(self, s: str):
        split_string = s.split()
        z = 0
        for i in split_string:
            if int(i) == 0: z += 1
        if z == len(split_string) or z == 0:
            return "Bob"
        # first check if all are valid:
        isValid = True
        switches = []
        for i in range(len(split_string)):
            if i < z and int(split_string[i]) != 0: 
                switches.append(i)
                isValid = False
            if i >= z and int(split_string[i]) != 1: 
                switches.append(i)
                isValid = False
        if isValid == False:
            return f"""
Alice
{len(switches)}
{switches}
            """
                
            


s = "10"

cls = Solution()

print(cls.check_winner(s))