import pandas as pd
from textblob import TextBlob

# Data Load (Sahi path check karlein)
try:
    df = pd.read_csv("data/netflix_titles.csv")
    
    # Sentiment Function
    def get_sentiment(text):
        analysis = TextBlob(str(text))
        if analysis.sentiment.polarity > 0:
            return 'Positive'
        elif analysis.sentiment.polarity == 0:
            return 'Neutral'
        else:
            return 'Negative'

    # Analysis on sample
    sample_df = df[['title', 'description']].head(10).copy()
    sample_df['Sentiment'] = sample_df['description'].apply(get_sentiment)

    print("\n" + "="*40)
    print("TASK 4: SENTIMENT ANALYSIS RESULTS")
    print("="*40)
    print(sample_df)

except Exception as e:
    print(f"Error: {e}")