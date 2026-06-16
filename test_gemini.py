import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
print("API KEY:", api_key)

if not api_key:
    raise Exception("API KEY NOT LOADED")

client = genai.Client(api_key=api_key)

try:
    response = client.models.generate_content(
        model="gemini-3.1-pro-preview",   
        contents="Say hello"
    )

    if hasattr(response, "text") and response.text:
        print("SUCCESS:", response.text)
    else:
        print("SUCCESS but no text:", response)

except Exception as e:
    import traceback
    traceback.print_exc()
    print("ERROR:", e)