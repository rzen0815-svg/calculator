def add(a, b):
    return a + b

def minus(a, b):
    return a - b

def times(a, b):
    return a * b

def divide(a, b):
    return a / b


symbol = {
    "+": add,
    "-": minus,
    "*": times,
    "/": divide
}


def calculator(a, b, c):
    return symbol[c](a, b)


def run_calculator():
    all_running = True

    while all_running:
        # 捕获输入错误
        try:
            first_number = int(input("The first number:\n"))
        except ValueError:
            print("Invalid number! Please enter an integer.")
            continue  # 重新开始这一轮

        should_continue = True

        while should_continue:
            thesymbol = input("Pick an operation (+ - * /):\n")

            # 检查符号是否合法
            if thesymbol not in symbol:
                print("Invalid symbol! Please enter +, -, *, or /")
                continue

            try:
                second_number = int(input("The second number:\n"))
            except ValueError:
                print("Invalid number! Please enter an integer.")
                continue

            # 捕获除零错误
            try:
                result = calculator(first_number, second_number, thesymbol)
            except ZeroDivisionError:
                print("Cannot divide by zero!")
                continue

            print(f"Result: {result}")

            b = input("'y' to continue, 'n' to restart, 'q' to quit:\n")

            if b == "y":
                first_number = result
            elif b == "n":
                should_continue = False
            elif b == "q":
                should_continue = False
                all_running = False
            else:
                print("Invalid choice! Continuing with the result by default.")
                first_number = result


run_calculator()
