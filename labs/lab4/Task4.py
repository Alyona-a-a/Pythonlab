def is_pangram(text):
    alphabet = set("abcdefghijklmnopqrstuvwxyz")
    letters = set()
    for char in text.lower():
        if char in alphabet:
            letters.add(char)
    return len(letters) == 26