# Word Count / Frequency Count using MapReduce

# User Input
text = input("Enter a sentence: ")

# MAP PHASE
print("\nMAP OUTPUT")
mapped_data = []

words = text.split()

for word in words:
    pair = (word.lower(), 1)
    mapped_data.append(pair)
    print(pair)

# REDUCE PHASE
print("\nREDUCE OUTPUT (Word Frequency Count)")

word_count = {}

for word, count in mapped_data:
    word_count[word] = word_count.get(word, 0) + count

for word, total in word_count.items():
    print(word, ":", total)
