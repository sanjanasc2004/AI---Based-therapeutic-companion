import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# ✅ Force the client to use your specific key
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_reply(user_text, sentiment):
    try:
        # We use llama-3.1-8b-instant because it's the most stable free model
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": f"You are a therapeutic companion. The user is {sentiment}."},
                {"role": "user", "content": user_text}
            ],
            temperature=0.7,
            max_tokens=150
        )
        return completion.choices[0].message.content
    except Exception as e:
        print(f"Groq API Error: {e}")
        # Return a custom message so you know if the API failed
        return "I'm listening closely. Can you tell me more about that?"