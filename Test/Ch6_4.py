# --------------------------------------------
# Chapter 6: Social Media Mining (Twitter)
# Bag-of-Words Analysis for Python Tweets
# --------------------------------------------

import json
from collections import Counter

# --------------------------------------------
# 1. Load Twitter file (previously downloaded)
# --------------------------------------------

input_filename = "Ch6_data_tweets_Python_Combined110.json"
print(input_filename)

tweets = []

with open(input_filename, "r", encoding="utf-8") as inf:
    for line in inf:
        line = line.strip()
        if len(line) == 0:
            continue
        try:
            tweets.append(json.loads(line))
        except json.JSONDecodeError:
            continue   # skip bad lines safely

print("Loaded {} tweets".format(len(tweets)))
print(tweets[:3])

# --------------------------------------------
# 2. Bag of Words (clean Twitter text)
# --------------------------------------------

all_words = []

# connecting / stop words
stop_words = {
    "the", "to", "and", "of", "in", "for", "on", "is", "are", "with",
    "a", "an", "this", "that", "it", "as", "be", "by", "from",
    "at", "or", "we", "you", "they", "i", "my", "our", "your",
    "rt", "amp", "has", "did","do", "de","have", "like", "it", "what", "if"
}

for tweet in tweets:
    if "text" not in tweet:
        continue

    text = tweet["text"].lower()
    words = text.split()

    for w in words:
        # remove punctuation
        w = w.strip(".,!?()[]{}:;\"'")

        # remove URLs
        if w.startswith("http"):
            continue

        # remove mentions
        if w.startswith("@"):
            continue

        # convert hashtags to normal words
        w = w.lstrip("#")

        # keep only alphabetic words
        if not w.isalpha():
            continue

        # remove stop words
        if w in stop_words:
            continue

        # remove very short noise (but keep ai, ml)
        if len(w) <= 1:
            continue

        all_words.append(w)

# --------------------------------------------
# 3. Count word frequencies
# --------------------------------------------

c = Counter(all_words)

# --------------------------------------------
# 4. Display top 20 words
# --------------------------------------------

print("\nTop 20 most common words about Python:\n")

for word, count in c.most_common(20):
    print(word, ":", count)