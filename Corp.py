import nltk
nltk.download('punkt-tab')

corpus = "NLP is amazing. It is used in AI. It helps machines."
sentences = nltk.sent_tokenize(corpus)
print("Sentences:") 
for s in sentences:
    print(s)

