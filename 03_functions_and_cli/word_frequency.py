"""
Problem: Word Frequency Counter
Write a function word_frequency(sentence, min_length=3) that:
1. Converts all words to lowercase and strips punctuation from their edges.
2. Counts the frequency of each word with length >= min_length.
3. Returns a dictionary mapping each valid word to its count.
"""


def word_frequency(sentence, min_length=3):
    words = sentence.lower().split()
    freq = {}

    for word in words:
        clean_word = word.strip(":;-!?,.\"'")
        if len(clean_word) >= min_length:
            freq[clean_word] = freq.get(clean_word, 0) + 1

    return freq


sample_text = "My name, Harshsoni ! 1st year. My class is 101. Harshsoni is my original name."
print(word_frequency(sample_text))
