"""
word_occurrences.py

Example: use dictionary to count number of times each word appears in a text.
"""

import nltk

def count_word_occurrences(text):
    words = nltk.word_tokenize(text)
    counts = {}
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts
    

def read_file(filename):
    with open(filename, "r") as input_file:
        text = input_file.read()
        return text

def main():
    gettysburg = read_file("gettysburg_address.txt")
    print(count_word_occurrences(gettysburg))


if __name__ == '__main__':
    main()
