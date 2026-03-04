def add_bit(num1, num2):
    return num1 & num2

def or_bit(num1, num2):
    return num1 | num2

def main():
    # Map input strings to function names
    operations = {
        "and": add_bit,
        "or": or_bit
    }

    func_name = input("Enter operation (and/or): ").strip().lower()
    
    try:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))

        if func_name in operations:
            # Get the function from the dictionary and call it
            result = operations[func_name](num1, num2)
            print(f"Result: {result}")
        else:
            print("Operation not supported.")
    except ValueError:
        print("Please enter valid integers.")

if __name__ == "__main__":
    main()