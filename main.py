import art

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operation ={
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculator():
    print(art.logo)
    first_number = float(input("Enter first number: "))

    choice = True

    while choice:

        for symbol in operation:
            print(symbol)
        math_operation = input("enter operation: ")

        second_number = float(input("Enter second number: "))

        output = operation[math_operation](first_number,second_number)
        print(f"{first_number} {math_operation} {second_number} = {output}")

        choose= input(f"Type 'y' to continue calculating with {output}, or type 'n' to start a new calculation ")

        if choose == "y":
            first_number = output

        else:
            choice = False
            print("\n"*20)
            calculator()


calculator()


