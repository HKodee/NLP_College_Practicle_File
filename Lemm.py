import nltk
from nltk.stem import WordNetLemmatizer 
nltk.download('punkt_tab') 
nltk.download('wordnet')
text = "The children are playing in the gardens." 
tokens = nltk.word_tokenize(text)
lemmatizer = WordNetLemmatizer()
lemmas = [lemmatizer.lemmatize(word) for word in tokens] 
print("Lemmatized Words:", lemmas)
