import string

def word_frequency(text):
    result = {}
    punctuation = string.punctuation + "«»—…"
    for raw_word in text.split():
        word = raw_word.strip(punctuation).lower()
        if word:
            result[word] = result.get(word, 0) + 1
    return result