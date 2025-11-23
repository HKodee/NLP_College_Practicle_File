import re
text = "NLP!!! makes TEXT Normalization EASY???" 
normalized = re.sub(r'[^\w\s]', '', text.lower())

print("Normalized Text:", normalized)
