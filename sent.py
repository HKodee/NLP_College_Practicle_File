import nltk 
nltk.download('punkt-tab')
sentence = "Natural Language Processing is amazing." 
tokens = nltk.word_tokenize(sentence)
print("Word Tokens:", tokens)
