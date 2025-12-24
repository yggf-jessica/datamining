# Bag of Words -------------------------------

s = """Three Rings for the Elven-kings under the sky,
Seven for the Dwarf-lords in halls of stone,
Nine for Mortal Men, doomed to die,
One for the Dark Lord on his dark throne
In the Land of Mordor where the Shadows lie.
One Ring to rule them all, One Ring to find them,
One Ring to bring them all and in the darkness bind them.
In the Land of Mordor where the Shadows lie.""".lower()

print(s)

# splitting into each word
words = s.split()
print(words)

# stop words (connecting words)
stop_words = {
    "the", "to", "and", "of", "in", "for", "on", "where",
    "them", "all", "his", "under"
}

# remove stop words
filtered_words = []
for w in words:
    if w not in stop_words:
        filtered_words.append(w)

print(filtered_words)

# counts the number of times each word is used.
from collections import Counter
c = Counter(filtered_words)
print(c)

# gives the list of the top most frequently occurring words.
print(c.most_common(7))








