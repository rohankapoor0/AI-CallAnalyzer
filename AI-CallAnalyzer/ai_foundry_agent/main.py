from gemin import summarize_transcript, analyze_sentiment, extract_information
from whisper_module import transcribe_audio


def process_audio(filepath):
    
    transcript = transcribe_audio(filepath)
    
    summary = summarize_transcript(transcript)
    print("\nSummary:\n", summary)
    
    sentiment = analyze_sentiment(transcript)
    print("\nSentiment Analysis:\n", sentiment)
    
    suggestions = extract_information(transcript)
    print("\nCounsellor Response Suggestions:\n", suggestions)

    response = {
        "summary": summary,
        "sentiment": sentiment,
        "suggestion": suggestions
    }

    return response