"""
GROQ Service
Handles interactions with the GROQ API for fallback and enhanced responses.
"""
from groq import Groq
from ..core.config import settings

class GroqService:
    def __init__(self):
        self.client = None
        if settings.GROQ_API_KEY:
            try:
                self.client = Groq(api_key=settings.GROQ_API_KEY)
            except Exception as e:
                print(f"Error initializing GROQ client: {e}")

    def get_response(self, prompt: str, system_prompt: str = None) -> str:
        """
        Get response from GROQ API.
        """
        if not self.client:
            return None

        try:
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            
            messages.append({"role": "user", "content": prompt})

            completion = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",  # Updated to supported model
                messages=messages,
                temperature=0.7,
                max_tokens=1024,
            )

            return completion.choices[0].message.content
        except Exception as e:
            print(f"Error calling GROQ API: {e}")
            return None

# Singleton instance
print(f"DEBUG: Initializing GroqService with API Key: {settings.GROQ_API_KEY[:5]}..." if settings.GROQ_API_KEY else "DEBUG: No GROQ API Key found")
groq_service = GroqService()
