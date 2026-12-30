from functools import reduce

sentence = "Data Science is fun and Data Analysis is powerful if data is understood well."


words = sentence.rstrip(".").split()

lower_words = list(map(lambda w: w.lower(), words))

word_counts = reduce(lambda acc, w: {**acc, w: acc.get(w, 0) + 1},lower_words,{},)

most_frequent_word = max(word_counts, key=lambda w: word_counts[w])

long_words = list(filter(lambda w: len(w) > 3, lower_words))

print("1) Words:", words)
print("2) Lowercase words:", lower_words)
print("3) Word counts:", word_counts)
print("4) Most frequent word:", most_frequent_word)
print("5) Words with > 3 letters:", long_words)