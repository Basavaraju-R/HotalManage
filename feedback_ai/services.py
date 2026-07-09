from .models import AISentimentReport
from decimal import Decimal

class AISentimentService:
    POSITIVE_WORDS = ['good', 'great', 'excellent', 'amazing', 'perfect', 'love', 'friendly', 'clean', 'delicious', 'comfortable']
    NEGATIVE_WORDS = ['bad', 'poor', 'dirty', 'slow', 'rude', 'cold', 'expensive', 'terrible', 'worst', 'angry', 'broken']

    @classmethod
    def analyze_text_sentiment(cls, feedback_instance):
        text = feedback_instance.feedback_text.lower()
        rating = feedback_instance.rating
        
        pos_count = sum(text.count(word) for word in cls.POSITIVE_WORDS)
        neg_count = sum(text.count(word) for word in cls.NEGATIVE_WORDS)
        
        # Calculate sentiment category
        sentiment = 'NEUTRAL'
        confidence = Decimal('0.5000')
        
        # Incorporate star rating in sentiment calculation
        score = pos_count - neg_count
        if rating >= 4:
            score += 2
        elif rating <= 2:
            score -= 2

        if score > 0:
            sentiment = 'POSITIVE'
            confidence = Decimal(str(min(0.5 + (score * 0.1), 0.99)))
        elif score < 0:
            sentiment = 'NEGATIVE'
            confidence = Decimal(str(min(0.5 + (abs(score) * 0.1), 0.99)))
        else:
            sentiment = 'NEUTRAL'
            confidence = Decimal('0.6500')

        # Simple key phrase extraction
        detected_phrases = []
        words = text.split()
        for i, word in enumerate(words):
            cleaned_word = word.strip('.,!?;:"')
            if cleaned_word in cls.POSITIVE_WORDS or cleaned_word in cls.NEGATIVE_WORDS:
                # Add context (previous/next word)
                context = words[max(0, i-1):min(len(words), i+2)]
                detected_phrases.append(" ".join(context))

        key_phrases = ", ".join(set(detected_phrases))[:200]

        report, created = AISentimentReport.objects.update_or_create(
            feedback=feedback_instance,
            defaults={
                'sentiment': sentiment,
                'confidence_score': confidence,
                'key_phrases': key_phrases or "N/A"
            }
        )
        return report
