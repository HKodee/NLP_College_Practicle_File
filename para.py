import nltk
nltk.download('punkt_tab')
text = "NLP helps machines understand language. NLP is powerful."
tokens = nltk.word_tokenize(text)
types = set(tokens)
ttr = len(types) / len(tokens)
print("Tokens:", len(tokens))
print("Types:", len(types))
print("TTR:", ttr)
