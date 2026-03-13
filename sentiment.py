
positive_words = ['good', 'great', 'excellent', 'amazing', 'wonderful']
negative_words = ['bad', 'terrible', 'awful', 'horribl]e', 'worst']
def analyze_sentiment(review):
    review_words = review.split()
    positive_score = sum(word in positive_words for word in review_words)
    negative_score = sum(word in negative_words for word in review_words)
    print(f"Positive score: {positive_score}, Negative score: {negative_score}")
    if positive_score > negative_score:
        sentiment= 'positive'
    elif negative_score > positive_score:
        sentiment= 'negative'
    else:
        sentiment= 'neutral'
    return {
        'sentiment': sentiment,
        'score': positive_score - negative_score
        
    }