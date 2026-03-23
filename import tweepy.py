import tweepy
from textblob import TextBlob
import matplotlib.pyplot as plt

# Step 1: Connect to Twitter API
# (replace with your keys)
auth = tweepy.OAuthHandler("API_KEY", "API_SECRET")
auth.set_access_token("ACCESS_TOKEN", "ACCESS_SECRET")
api = tweepy.API(auth)

# Step 2: Stream tweets
class MyStreamListener(tweepy.StreamListener):
    def on_status(self, status):
        text = status.text
        sentiment = TextBlob(text).sentiment.polarity
        print(f"{text} --> {sentiment}")
        # Step 3: Update visualization here

myStream = tweepy.Stream(auth=api.auth, listener=MyStreamListener())
myStream.filter(track=["AI", "Python"], languages=["en"])