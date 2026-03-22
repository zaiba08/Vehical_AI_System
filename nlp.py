from transformers import pipeline

classifier = pipeline("zero-shot-classification")

labels = ["insurance claim", "repair request", "general inquiry"]

def detect_intent(text):
    result = classifier(text, labels)
    return result["labels"][0]
