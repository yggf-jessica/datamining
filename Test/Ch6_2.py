import os
import json
from collections import Counter

input_filename = 'Ch6_data_tweets_Python_Combined110.json'
classes_filename = 'python_classes.json'
print(input_filename)

tweets = []

with open(input_filename, "r", encoding="utf-8") as inf:
    for line in inf:
        print(line)
        if len(line.strip()) == 0:
            continue
        tweets.append(json.loads(line))

print("Loaded {} tweets".format(len(tweets)))

# most commonly used words in the tweets we imported.
print(tweets[:3])










