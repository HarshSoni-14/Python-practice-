"""
Problem: Vowel Counter & Palindrome Checker
Take a word as input from the user. Using a loop, count the total number of vowels (a, e, i, o, u) ignoring case, and check whether the word is a palindrome (ignoring case).
"""

word = input("Enter a word: ")
clean_word = word.strip().lower()
vowels = ["a", "e", "i", "o", "u"]
count = 0

for char in clean_word:
    if char in vowels:
        count += 1

print(f"Total vowels in '{word}': {count}")

if clean_word == clean_word[::-1]:
    print(f"'{word}' is a palindrome.")
else:
    print(f"'{word}' is not a palindrome.")
  
