try:
    n = int(input("Enter a number: "))
    if n >= 0:
        print("Number is:", n)
    else:
        raise ValueError("Negative number is not allowed")
except ValueError as e:
    print("Error:", e)
