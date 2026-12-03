stroka = input("Введите текст: ").lower()
stroka = stroka.replace(",", " ").replace(".", " ").replace("!", " ").replace("?", " ").replace("-", " ").replace(";", " ").replace('"', " ").replace(':', " ")
words = stroka.split() 
print("Слова по отдельности", words)

count = 0
for word in words:
    count += 1
print("Количество слов:", count)

print("Частота слов:")
unique_words = []
for word in words:
    if word not in unique_words: 
        unique_words.append(word)
        count_word = words.count(word)
        print(word, ":", count_word)

max_count = 0
for word in words:
    if words.count(word) > max_count:
        max_count = words.count(word)

most_common_words = []
for word in words:
    if words.count(word) == max_count and word not in most_common_words:
        most_common_words.append(word)
print("Самые частые:", most_common_words)

shortest = words[0]
longest = words[0]
for word in words:
    if len(word) < len(shortest):
        shortest = word
    if len(word) > len(longest):
        longest = word
print("Самое короткое:", shortest)
print("Самое длинное:", longest)

new_words = []
for word in unique_words: 
    if len(word) >= 3:
        new_words.append(word)
print("Слова от 3 букв:", new_words)