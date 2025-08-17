# Agent1_feedback.py

from transformers import pipeline, set_seed

# Setup sentiment analysis pipeline (CPU)
sentiment_analyzer = pipeline("sentiment-analysis", device=-1)
set_seed(42)

# Setup text generation pipeline (DialoGPT-small, CPU)
text_generator = pipeline(
    "text-generation",
    model="microsoft/DialoGPT-small",
    device=-1,
    pad_token_id=50256
)

def detect_sentiment(feedback_text: str) -> str:
    """Analyze the sentiment of the feedback and return 'positive' or 'negative'."""
    result = sentiment_analyzer(feedback_text, truncation=True)[0]
    return result['label'].lower()

def generate_reply(feedback_text: str, sentiment: str) -> str:
    """Generate a polite AI reply based on the feedback and sentiment."""
    prompt = f"Reply politely and positively to this restaurant feedback: '{feedback_text}'"
    reply_text = text_generator(
        prompt,
        max_new_tokens=50,
        do_sample=True,
        top_p=0.9,
        temperature=0.7
    )[0]['generated_text']
    
    # Keep only the generated part after prompt
    if prompt in reply_text:
        reply_text = reply_text.split(prompt)[-1].strip()
    
    return reply_text
