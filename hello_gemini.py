import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="안녕, 너는 누구야? 한 문장으로 답해줘."
)

print(response.text)
