import os
from dotenv import load_dotenv
from google import genai

# .env 파일에 적어둔 값들을 환경변수로 불러옴
load_dotenv()

# GEMINI_API_KEY 환경변수를 자동으로 읽어서 클라이언트를 만듦
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="안녕, 너는 누구야? 한 문장으로 답해줘."
)

print(response.text)
