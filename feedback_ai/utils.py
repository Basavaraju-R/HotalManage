import re

def clean_feedback_text(text):
    """
    Remove HTML tags and special characters from text.
    """
    if not text:
        return ""
    text = re.sub(r'<[^>]*>', '', text)
    return text.strip()
