import pandas as pd
import re
from datetime import datetime
import numpy as np
from textblob import TextBlob
import matplotlib.pyplot as plt
from wordcloud import WordCloud


def clean_post_content(text):
    """clean post content by removing urls, mentions, hashtags, punctuation, and emojis"""
    if pd.isna(text):
        return "No Text"

    # remove urls
    text = re.sub(
        r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)

    # remove mentions
    text = re.sub(r'@\w+', '', text)

    # remove hashtags
    text = re.sub(r'#\w+', '', text)

    # remove punctuation
    text = re.sub(r'[^\w\s]', '', text)

    # remove emojis
    emoji_pattern = re.compile("["
                               u"\U0001F600-\U0001F64F"  # emoticons
                               u"\U0001F300-\U0001F5FF"  # symbols & pictographs
                               u"\U0001F680-\U0001F6FF"  # transport & map symbols
                               u"\U0001F1E0-\U0001F1FF"  # flags (iOS)
                               u"\U00002702-\U000027B0"
                               u"\U000024C2-\U0001F251"
                               "]+", flags=re.UNICODE)
    text = emoji_pattern.sub('', text)

    # clean up extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()

    return text if text else "No Text"


def extract_hashtags(text):
    """extract hashtags from text"""
    if pd.isna(text):
        return []
    hashtags = re.findall(r'#\w+', text)
    return hashtags


def extract_mentions(text):
    """extract mentions from text"""
    if pd.isna(text):
        return []
    mentions = re.findall(r'@\w+', text)
    return mentions


def get_sentiment(text):
    """uses textblob to compute sentiment polarity"""
    if pd.isna(text) or text == "No Text":
        return 0.0

    blob = TextBlob(text)
    return blob.sentiment.polarity


def get_avg_engagement(df):
    """accepts dataframe with user_id, likes, shares and returns average likes and shares per user"""
    return df.groupby('user_id')[['likes', 'shares']].mean()


def get_top_users_by_engagement(df):
    """identify top 3 users by total engagement"""
    user_avg = get_avg_engagement(df)
    user_avg['total_engagement'] = user_avg['likes'] + user_avg['shares']
    top_users = user_avg.nlargest(3, 'total_engagement')
    return top_users


def get_top_hashtags(df):
    """determine top 5 hashtags by frequency"""
    all_hashtags = []
    for hashtag_list in df['Hashtags']:
        all_hashtags.extend(hashtag_list)

    hashtag_counts = pd.Series(all_hashtags).value_counts()
    return hashtag_counts.head(5)


def get_textblob_sentiment(text):
    """use textblob to calculate sentiment score for each post"""
    if pd.isna(text) or text == "No Text":
        return 0.0

    blob = TextBlob(text)
    return blob.sentiment.polarity


def classify_sentiment(polarity):
    """classify post as positive, neutral, or negative based on polarity"""
    if polarity > 0.1:
        return "positive"
    elif polarity < -0.1:
        return "negative"
    else:
        return "neutral"


def print_sentiment_analysis(df):
    """print overall sentiment distribution and average sentiment score per user"""
    # calculate sentiment scores
    df['sentiment_score'] = df['cleaned_post_content'].apply(
        get_textblob_sentiment)
    df['sentiment_class'] = df['sentiment_score'].apply(classify_sentiment)

    # overall sentiment distribution
    print("Overall Sentiment Distribution:")
    sentiment_counts = df['sentiment_class'].value_counts()
    print(sentiment_counts)
    print()

    # average sentiment score per user
    print("Average Sentiment Score per User:")
    user_sentiment = df.groupby('user_id')['sentiment_score'].mean()
    print(user_sentiment)
    print()

    return df


def process_social_media_data(file_path):
    """main function to process the social media data"""
    # load data
    df = pd.read_csv(file_path)

    # convert post_date to datetime
    df['post_date'] = pd.to_datetime(df['post_date'])

    # handle missing values
    df['likes'] = df['likes'].fillna(df['likes'].median())
    df['shares'] = df['shares'].fillna(df['shares'].mean())
    df['post_content'] = df['post_content'].fillna("No Text")

    # create cleaned post content
    df['cleaned_post_content'] = df['post_content'].apply(clean_post_content)

    # extract hashtags
    df['Hashtags'] = df['post_content'].apply(extract_hashtags)

    return df


def create_wordcloud(df):
    """generate word cloud of hashtags and save as wordcloud.png"""
    all_hashtags = []
    for hashtag_list in df['Hashtags']:
        all_hashtags.extend(hashtag_list)

    hashtag_text = ' '.join(all_hashtags)

    wordcloud = WordCloud(width=800, height=400,
                          background_color='white').generate(hashtag_text)

    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title('Word Cloud of Hashtags', fontsize=16)
    plt.tight_layout()
    plt.savefig('wordcloud.png', dpi=300, bbox_inches='tight')
    plt.close()


def create_monthly_posts_plot(df):
    """generate monthly posts line plot and save as monthly_posts.png"""
    df['month'] = df['post_date'].dt.to_period('M')
    monthly_counts = df.groupby('month').size()

    plt.figure(figsize=(12, 6))
    plt.plot(range(len(monthly_counts)),
             monthly_counts.values, marker='o', linewidth=2)
    plt.xlabel('Month')
    plt.ylabel('Number of Posts')
    plt.title('Monthly Posts Count')
    plt.xticks(range(len(monthly_counts)), [
               str(month) for month in monthly_counts.index], rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('monthly_posts.png', dpi=300, bbox_inches='tight')
    plt.close()


def create_likes_vs_shares_plot(df):
    """generate likes vs shares scatter plot and save as likes_vs_shares.png"""
    plt.figure(figsize=(10, 8))
    plt.scatter(df['likes'], df['shares'], alpha=0.6, s=50)
    plt.xlabel('Likes')
    plt.ylabel('Shares')
    plt.title('Likes vs Shares Scatter Plot')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('likes_vs_shares.png', dpi=300, bbox_inches='tight')
    plt.close()


def create_avg_sentiment_bar_chart(df):
    """generate average sentiment per user bar chart and save as avg_sentiment_per_user.png"""
    df['sentiment_score'] = df['cleaned_post_content'].apply(get_sentiment)
    user_sentiment = df.groupby('user_id')['sentiment_score'].mean()

    plt.figure(figsize=(15, 8))
    user_sentiment.plot(kind='bar')
    plt.xlabel('User ID')
    plt.ylabel('Average Sentiment Score')
    plt.title('Average Sentiment Score per User')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('avg_sentiment_per_user.png', dpi=300, bbox_inches='tight')
    plt.close()


def generate_all_visualizations(df):
    """generate all required visualizations"""
    create_wordcloud(df)
    create_monthly_posts_plot(df)
    create_likes_vs_shares_plot(df)
    create_avg_sentiment_bar_chart(df)
    print("All visualizations saved successfully!")
