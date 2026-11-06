words = input("Enter words separated by spaces:").split()
longest_word = max(words, key=len)

print("Longest word:",longest_word)
print("Length of the longest word:", len(longest_word))
