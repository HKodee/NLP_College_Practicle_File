import nltk
nltk.download("punkt")
nltk.download("punkt_tab")

def concordance(text, word, width=30):
    words = nltk.word_tokenize(text.lower())
    target = word.lower()

    for i, w in enumerate(words):
        if w == target:
            start = max(0, i - 5)      # 5 words before
            end = min(len(words), i + 6)  # 5 words after
            context = " ".join(words[start:end])
            print(context)


# Sample text
text = """
Natural Language Processing helps computers understand human language.
Language is an essential part of communication. Understanding language is important.
"""

concordance(text, "language")
