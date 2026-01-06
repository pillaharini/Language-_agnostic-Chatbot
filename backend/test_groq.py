from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
print(f"Loaded Key: {api_key[:5]}... (Length: {len(api_key) if api_key else 0})")

client = Groq(api_key=api_key)

try:
    print("Attempting to call GROQ API...")
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": "Say hello!"}
        ],
        temperature=0.7,
        max_tokens=1024,
    )
    print("Success!")
    print("Response:", completion.choices[0].message.content)
except Exception as e:
    print("FAILED!")
    print(e)
