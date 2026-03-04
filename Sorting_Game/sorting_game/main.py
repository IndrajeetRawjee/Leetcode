from sys import stdin

def check_winner():
    # Read n (length) - we often don't need it in Python, but we must consume it
    try:
        line1 = stdin.readline()
        if not line1: return
        n = int(line1.strip())
        
        # Read the string
        s = stdin.readline().strip()
    except ValueError:
        return
    split_string = list(s)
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
            switches.append(i+1)
            isValid = False
        if i >= z and int(split_string[i]) != 1: 
            switches.append(i+1)
            isValid = False
    if isValid == False:
        return f"""
Alice
{len(switches)}
{switches}
        """
                
            


def main():

# Read number of test cases
    line = stdin.readline()
    if line:
        t = int(line.strip())
        for _ in range(t):
            print(check_winner())


if __name__ == "__main__":
    main()