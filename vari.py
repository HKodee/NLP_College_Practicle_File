import nltk
from nltk.corpus import wordnet
from nltk.stem import WordNetLemmatizer
root = "stay"
variants = [ root,
root + "s", root + "ing", root + "ed"
]
print("Morphological Variants:", variants)
