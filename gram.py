import nltk 
nltk.download('punkt_tab')

text = "Natural language processing enables machines." 
tokens = nltk.word_tokenize(text)
print("Bigrams:", list(nltk.bigrams(tokens))) 
print("Trigrams:", list(nltk.trigrams(tokens)))
