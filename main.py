def compare_numbers(a, b):
    if a > b:
        print(f"{a} is larger than {b}")
    elif b > a:
        print(f"{b} is larger than {a}")
    else:
        print("Both numbers are equal")

def check_range(num):
    if num >= 10 and num <= 20:
        print(f"{num} is within the range 10 to 20")
    else:
        print(f"{num} is outside the range 10 to 20")

def check_string(text):
    if text != "" and len(text) > 5:
        print("String is not empty and length is greater than 5")
    else:
        print("String is empty or length is 5 or less")

def calculator(num1, num2, operation):
    if operation == "+":
        print("Result:", num1 + num2)
    elif operation == "-":
        print("Result:", num1 - num2)
    elif operation == "*":
        print("Result:", num1 * num2)
    elif operation == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero")
    else:
        print("Invalid operation")

def age_category(age):
    if age < 13:
        print("Child")
    elif age < 20:
        print("Teenager")
    elif age < 60:
        print("Adult")
    else:
        print("Senior")

def login_system(username, password):
    correct_username = "admin"
    correct_password = "1234"
    if username == correct_username and password == correct_password:
        print("Login successful")
    else:
        print("Invalid credentials")

compare_numbers(10, 20)
check_range(15)
check_string("PythonCode")
calculator(10, 5, "+")
age_category(21)
login_system("admin", "1234")