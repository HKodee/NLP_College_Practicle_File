text = "NLP helps machines understand language. NLP is powerful and language is important."

# Convert to lowercase
text = text.lower()

# Remove punctuation
punct = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
for p in punct:
    text = text.replace(p, "")

# Split into words
words = text.split()

# Count frequencies
freq = {}

for w in words:
    freq[w] = freq.get(w, 0) + 1

# Display result
print("Word Frequencies:\n")
for word, count in freq.items():
    print(word, ":", count)
