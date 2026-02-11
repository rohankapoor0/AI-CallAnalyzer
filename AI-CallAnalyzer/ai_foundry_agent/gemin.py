# gemini_module.py
import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()

genai.configure(api_key=os.environ["API_KEY"])

def generate_text(prompt):

    model = genai.GenerativeModel('gemini-2.0-flash')

    response = model.generate_content(prompt)
    return response.text

def summarize_transcript(transcript):
    prompt = f"""
        You are an expert summarizer. 
        Please provide a short summary of the following call transcript between an applicant and a counsellor. 
        Focus on the key topics discussed, the main concerns raised by the applicant, and any advice or actions suggested by the counsellor.
        Answer in 3-5 sentences.

        Transcript:
        {transcript}
        """
    return generate_text(prompt)

def analyze_sentiment(transcript):
    prompt = f"""
        You are an expert in sentiment analysis. 
        Analyze the following call transcript and describe the overall emotional tone of the applicant's responses. 
        Identify the key emotions (e.g., frustration, sadness, hope) and any noticeable changes in sentiment throughout the conversation.
        First give a score from 0-10 based on applicant's sentiment, then answer in 3 sentences, do not format the text.

        Transcript:
        {transcript}
        """
    return generate_text(prompt)

def extract_information(transcript):
    prompt = f"""
        You are an experienced counsellor and communication coach. 
        Review the following call transcript between an applicant and a counsellor. 
        Based on the conversation, retrieve the following information about the applicants:
        Number of Applicants, Names of Applicants, Ages of Applicants, Occupations, Qualifications, Current Locations, Visa Status 
        Answer in points, and do not format the text.

        Transcript:
        {transcript}
        """
    return generate_text(prompt)
