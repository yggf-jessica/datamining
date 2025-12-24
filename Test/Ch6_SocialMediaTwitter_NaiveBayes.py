import tweepy
import json


bearer_token="AAAAAAAAAAAAAAAAAAAAAJvA6AEAAAAAlEgnZHouUsSMjAbyTcg90g4%2F0sk%3D8zS967LwSLu0UbJHQ3AccX1olMJ5Iig3aFB3xUVQucSSuis8KP"
consumer_key="fukOO6xgFSvvnt2anfjf3p56a"
consumer_secret="DjYrdX4HPN1r9ElHVbhf0ydNb3m3k05WSPsD2QmG5nOA8WGJdm"
access_token="1501562608591126533-LWSBZr19JQhuX2AHcEVb0tEJmhzY9L"
access_token_secret="Iq7z5soVf2AS5VdxqWSNxSi8c7oLq6OQ8NqVHGnBALy9K"

client = tweepy.Client(
    bearer_token=bearer_token,
    consumer_key=consumer_key,
    consumer_secret=consumer_secret,
    access_token=access_token,
    access_token_secret=access_token_secret
)

# Output file, wait for 15 mins before downloading another 10 or 20 sets of data, max 100.
#output_filename = r'D:\ABAC\CSX.ITX.4202_DataMining\PythonCodes\Ch6_SocialMediaTwitter_NaiveBayes\data_tweets_Python.json'
#output_filename = r'D:\ABAC\CSX.ITX.4202_DataMining\PythonCodes\Ch6_SocialMediaTwitter_NaiveBayes\data_tweets_DonaldTrump.json'
output_filename = r'data_tweets_ElonMusk.json'
print(output_filename)

#query = "python -is:retweet" #*2
#query = "Donald Trump -is:retweet" #*2
query = "Elon Musk -is:retweet" #*3

tweets = client.search_recent_tweets(query=query, max_results=20)
with open(output_filename, "a") as f:
    for tweet in tweets.data:
        f.write(json.dumps(tweet.data))
        f.write("\n\n")
print("Saved tweets!")






