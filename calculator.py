def add (R, T): 
    return R + T 

def subtract(R,T):
    return R - T 

def multiply(R,T):
    return R * T 

def divide(R,T):
    return R / T 

print("Please select one of the listed operation.")
print("a. Add")
print("b. Subtract")
print("c. Multiply")
print("d. Divide")

choice = input("Please enter your preferred choice ( a/b/c/d ):").strip()

num_1 = int(input("Please enter your first number: "))
num_2 = int(input("Please enter your second number:"))

if choice == "a":
    print(num_1, "+", num_2, "=", add(num_1, num_2))

elif choice == "b":
    print(num_1, "-", num_2, "=", subtract(num_1, num_2))

elif choice == "c": 
    print(num_1, "*", num_2, "=", multiply(num_1, num_2))

elif choice == "d":
    print(num_1, "/", num_2, "=", divide(num_1, num_2))

else: 
    print("The value youve entered is invalid. Please try again with the correct values.")
    