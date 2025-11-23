import nltk
from nltk.corpus import names
import random

nltk.download("names")

# Feature: last letter of the name
def gender_features(name):
    return {"last_letter": name[-1].lower()}

# Load dataset
labeled_names = ([(n, "male") for n in names.words("male.txt")] +
                 [(n, "female") for n in names.words("female.txt")])

random.shuffle(labeled_names)

# Train classifier
featuresets = [(gender_features(n), g) for (n, g) in labeled_names]
train_set = featuresets[:3000]
classifier = nltk.NaiveBayesClassifier.train(train_set)

# Test
name = "Sophia"
print(f"Name: {name}")
print("Predicted gender:", classifier.classify(gender_features(name)))
