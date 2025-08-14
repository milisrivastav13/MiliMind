# preprocess.py
import re

# Basic list of English stopwords
STOPWORDS = {
    "i","me","my","myself","we","our","ours","ourselves","you","your","yours",
    "yourself","yourselves","he","him","his","himself","she","her","hers",
    "herself","it","its","itself","they","them","their","theirs","themselves",
    "what","which","who","whom","this","that","these","those","am","is","are",
    "was","were","be","been","being","have","has","had","having","do","does",
    "did","doing","a","an","the","and","but","if","or","because","as","until",
    "while","of","at","by","for","with","about","against","between","into",
    "through","during","before","after","above","below","to","from","up","down",
    "in","out","on","off","over","under","again","further","then","once","here",
    "there","when","where","why","how","all","any","both","each","few","more",
    "most","other","some","such","no","nor","not","only","own","same","so",
    "than","too","very","s","t","can","will","just","don","should","now"
}

def clean_text(text):
    """Lowercase and remove punctuation"""
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def tokenize_and_remove_stopwords(text):
    """Split text into words and remove stopwords"""
    tokens = text.split()
    filtered_tokens = [word for word in tokens if word not in STOPWORDS]
    return filtered_tokens

def preprocess_input(user_input):
    cleaned = clean_text(user_input)
    tokens = tokenize_and_remove_stopwords(cleaned)
    return {
        "cleaned_text": cleaned,
        "tokens": tokens
    }

# Example test
if __name__ == "__main__":
    sample = "The Bird Robot is Sleeping peacefully!!!"
    result = preprocess_input(sample)
    print("Cleaned Text:", result["cleaned_text"])
    print("Tokens:", result["tokens"])