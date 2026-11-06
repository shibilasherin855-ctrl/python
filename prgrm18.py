numbers = list(map(int, input("Enter numbers: ").split()))

even_numbers = [n for n in numbers if n % 2 == 0]

print("List after removing odd numbers:", even_numbers)
