number = list(map(int, input("Enter numbers: ").split()))
positive = [n for n in number if n > 0]
print("Positive numbers:", positive)

n=int(input("Enter N:"))
squares=[i**2 for i in range(1, n+1)]
print(squares)

word = input("Enter a word:")
vowel = [ch for ch in word if ch.lower() in 'aeiou']
print(vowel)

word = input("enter a word:")
ordinal_values = [ord(ch) for ch in word]
print (ordinal_values)
