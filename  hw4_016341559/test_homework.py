import unittest
import pandas as pd
from social_media_analysis import extract_hashtags, extract_mentions, clean_post_content, get_sentiment, get_avg_engagement, get_top_users_by_engagement, get_top_hashtags, get_textblob_sentiment, classify_sentiment


class TestSocialMediaAnalysis(unittest.TestCase):

    def test_clean_post_content(self):
        test_text = "Check this out! @user #cool https://example.com"
        cleaned_text = clean_post_content(test_text)
        extracted_hastags = extract_hashtags(test_text)
        extracted_mentions = extract_mentions(test_text)
        self.assertNotIn("@user", cleaned_text)
        self.assertNotIn("#cool", cleaned_text)
        self.assertNotIn("https", cleaned_text)
        self.assertNotIn("!", cleaned_text)
        self.assertIn("#cool", extracted_hastags)
        self.assertIn("@user", extracted_mentions)

    def test_sentiment_analysis(self):
        test_text = "I love this product!"
        sentiment = get_sentiment(test_text)
        self.assertGreater(sentiment, 0)

    def test_avg_engagement(self):
        # Simulate a small DataFrame for testing
        test_data = {
            'user_id': [1001, 1001, 1002, 1003],
            'likes': [120, 305, 95, 200],
            'shares': [50, 405, 30, 75],
        }
        test_df = pd.DataFrame(test_data)
        result = get_avg_engagement(test_df)
        check_against = test_df.groupby('user_id')[['likes', 'shares']].mean()
        self.assertEqual(
            check_against['likes'].tolist(), result['likes'].tolist())

    def test_top_users_by_engagement(self):
        # Test data with known top users
        test_data = {
            'user_id': [1001, 1001, 1002, 1002, 1003],
            'likes': [100, 200, 50, 60, 300],
            'shares': [20, 30, 10, 15, 50],
        }
        test_df = pd.DataFrame(test_data)
        top_users = get_top_users_by_engagement(test_df)
        # User 1003 should be top (350 total), then 1001 (175 avg), then 1002 (67.5 avg)
        self.assertEqual(top_users.index[0], 1003)
        self.assertEqual(len(top_users), 3)

    def test_top_hashtags(self):
        # Test data with hashtags
        test_data = {
            'Hashtags': [['#tech', '#apple'], ['#tech', '#nike'], ['#apple'], ['#fitness'], ['#tech']]
        }
        test_df = pd.DataFrame(test_data)
        top_hashtags = get_top_hashtags(test_df)
        # #tech should be most frequent (3 times)
        self.assertEqual(top_hashtags.index[0], '#tech')
        self.assertEqual(top_hashtags.iloc[0], 3)

    def test_textblob_sentiment(self):
        # Test positive sentiment
        positive_text = "I love this amazing product!"
        sentiment = get_textblob_sentiment(positive_text)
        self.assertGreater(sentiment, 0)

        # Test negative sentiment
        negative_text = "This is terrible and awful"
        sentiment = get_textblob_sentiment(negative_text)
        self.assertLess(sentiment, 0)

        # Test neutral/empty text
        neutral_text = "No Text"
        sentiment = get_textblob_sentiment(neutral_text)
        self.assertEqual(sentiment, 0.0)

    def test_classify_sentiment(self):
        # Test positive classification
        self.assertEqual(classify_sentiment(0.5), "positive")

        # Test negative classification
        self.assertEqual(classify_sentiment(-0.5), "negative")

        # Test neutral classification
        self.assertEqual(classify_sentiment(0.05), "neutral")
        self.assertEqual(classify_sentiment(-0.05), "neutral")


if __name__ == '__main__':
    unittest.main()
