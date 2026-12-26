import os
from google import genai

# Initialize the Gemini client using your saved secret
client = genai.Client()

# Ask Gemini to generate the updated content
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Write a short, 2-sentence daily motivational quote formatted in simple HTML <p> tags.",
)

# Save Gemini's answer into a file called daily-quote.html
with open("daily-quote.html", "w", encoding="utf-8") as f:
    f.write(response.text)
