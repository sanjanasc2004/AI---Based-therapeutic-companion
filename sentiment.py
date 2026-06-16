from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def analyze_sentiment(text):
    score = analyzer.polarity_scores(text)["compound"]
    
    # Mapping VADER scores to your Companion's emotional categories
    if score >= 0.05:
        return "Happy"
    elif score <= -0.6:  # Very negative (Anger/Distress)
        return "Angry"
    elif score <= -0.05: # Generally negative
        return "Sad"
    else:
        return "Neutral"