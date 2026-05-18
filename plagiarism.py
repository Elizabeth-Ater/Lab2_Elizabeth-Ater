"""
Plagiarism Detector

This program compares two text files (essay1.txt and essay2.txt)
to check similarity using word frequency and set operations.
It cleans text, counts words, finds common words, and calculates
a plagiarism percentage.
"""

# This fuction is used to remove punctuation like commas, full stops
import string

# This function reads a file, cleans the text, and returns a list of words
def read_and_clean(filename):
    try:
        # open and read file content
        with open(filename, "r") as file:
            text = file.read().lower()

        # remove punctuation marks
        text = text.translate(str.maketrans("", "", string.punctuation))

        # split text into words
        words = text.split()

        return words

    except FileNotFoundError:
        print("File not found:", filename)
        return []

# This function counts how many times each word appears
def word_frequency(words):
    freq = {}

    for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1

    return freq

# This function checks how many times a word appears in both essays
def search_word(word, freq1, freq2):
    word = word.lower()

    count1 = freq1.get(word, 0)
    count2 = freq2.get(word, 0)

    if count1 == 0 and count2 == 0:
        return False

    print("\nSearch Result:")
    print("Essay 1 count:", count1)
    print("Essay 2 count:", count2)

    return True

# This function compares both essays using sets
def plagiarism_percentage(freq1, freq2):
    set1 = set(freq1.keys())
    set2 = set(freq2.keys())

    common_words = set1 & set2
    all_words = set1 | set2

    if len(all_words) == 0:
        return 0

    return (len(common_words) / len(all_words)) * 100

# MAIN CODE FOR THE PROGRAM

print("=== PLAGIARISM DETECTOR ===")

# read both essay files
essay1_words = read_and_clean("essay1.txt")
essay2_words = read_and_clean("essay2.txt")

# check if files are valid
if not essay1_words or not essay2_words:
    print("Missing or empty file.")
    exit()

# create frequency dictionaries
freq1 = word_frequency(essay1_words)
freq2 = word_frequency(essay2_words)

# USED TO SHOW COMMON WORDS

print("\nCommon Words:")

common = set(freq1.keys()) & set(freq2.keys())

for word in common:
    print(word, "-> Essay 1:", freq1[word], "| Essay 2:", freq2[word])

# USED TO SEARCH FOR WORDS

user_word = input("\nEnter a word to search: ")
result = search_word(user_word, freq1, freq2)

print("Found:", result)

# FINAL RESULT

percentage = plagiarism_percentage(freq1, freq2)

print("\nPlagiarism Percentage:", round(percentage, 2), "%")

if percentage >= 50:
    print("Plagiarism Detected ")
else:
    print("No Plagiarism Detected ")
