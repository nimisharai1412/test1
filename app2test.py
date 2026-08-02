
import google.generativeai as genai
import os
from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

print("API Key Loaded:", api_key is not None)

genai.configure(api_key=api_key)
import google.generativeai as genai

# for model in genai.list_models():
#     if "generateContent" in model.supported_generation_methods:
#         print(model.name)

model = genai.GenerativeModel("gemini-flash-latest")

response = model.generate_content("Say hello.")


print(response.text)


