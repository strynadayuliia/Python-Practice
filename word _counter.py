import string

sentence = input("Enter a sentence: ")
sentence = sentence.lower()
wordList = sentence.split()

wordCounts = {}

for word in wordList:
    word = word.strip(string.punctuation)
    if word == "":
        continue

    if word in wordCounts:
        wordCounts[word] = wordCounts[word] + 1
    else:
        wordCounts[word] = 1

print("")
for word in wordCounts:
    print(word, ":", wordCounts[word])

mostCommonWord = ""
highestCount = 0

for word in wordCounts:
    if wordCounts[word] > highestCount:
        highestCount = wordCounts[word]
        mostCommonWord = word

print("")
if highestCount > 0:
    print("The most common word is", mostCommonWord, "which appears", highestCount, "times")
else:
    print("No words were entered")
