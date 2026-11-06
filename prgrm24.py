d1 = eval(input("Enter first dictionary: "))
d2 = eval(input("Enter second dictionary: "))

d3 = {**d1, **d2}

print("Merged dictionary:", d3)
