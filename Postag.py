import nltk

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("averaged_perceptron_tagger")

text = "NLP makes computers understand language."

words = nltk.word_tokenize(text)
pos_tags = nltk.pos_tag(words)

print("POS Tags:")
print(pos_tags)
