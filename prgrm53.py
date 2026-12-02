name = input("Enter your name: ")
if not name.strip():
    print("Invalid name")
else:
    age = int(input("Enter your age: "))
    if age < 0:
        print("Invalid age")
    elif age >= 18:
        print(name, "is eligible to vote")
    else:
        print(name, "is not eligible to vote")
