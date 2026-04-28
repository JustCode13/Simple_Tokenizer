def get_input():
    expression = input("Enter an expression: ")
    if not expression or expression.isspace():
        print("Input cannot be empty. Please enter a valid expression.")
        return get_input()
    expression = expression.strip()
    return expression
