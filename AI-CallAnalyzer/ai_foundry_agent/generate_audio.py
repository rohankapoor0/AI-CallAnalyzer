from gtts import gTTS

conversation = """
Good afternoon! Thank you for reaching out to Global Visa Solutions. How can I assist you today?

Hi, I’m looking to migrate to Australia with my wife, and I need some guidance on the process.

Of course! May I have your names, please?

Sure. My name is Raj Malhotra, and my wife’s name is Priya Malhotra.

Thank you, Raj. Can you provide me with your ages?

I’m 32, and Priya is 30.

Got it. Now, could you tell me about your current occupations and qualifications?

I’m a software engineer with a Master’s degree in Computer Science, and Priya is a marketing specialist with a Bachelor's degree in Business Administration.

That’s great. And where are you currently located?

We’re both in Mumbai, India.

Understood. Do you already have any visa applications in progress, or are you starting fresh?

We haven’t applied yet. We’re looking for the best visa option that suits us.

No problem. Based on your profiles, you may qualify for the Skilled Independent Visa (subclass 189) or the Skilled Nominated Visa (subclass 190). I can help you assess your eligibility and guide you through the application process.

That sounds good. What’s the next step?

The first step is to assess your points for skilled migration. I’ll send you a form to fill out with more details, and then we can proceed accordingly.

That works. Thank you for your help!

My pleasure! I’ll send you the details shortly. Looking forward to assisting you both.

"""

tts = gTTS(conversation, lang="en")
tts.save("sample_audio.mp3")

print("Audio file saved")
