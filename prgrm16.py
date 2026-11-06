list1 = input("Enter colors in list1: ").split()
list2 = input("Enter colors in list2: ").split()

result = [x for x in list1 if x not in list2]

print("Colors not in list2:", result)
