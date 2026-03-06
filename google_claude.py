from google import genai
from dotenv import load_dotenv
import os
load_dotenv()
my_g_key=os.getenv("GOOGLE_API_KEY")
print(my_g_key)
client=genai.Client()
contents=[{"role":"user","parts":[{"text":"tell me about life"}]},
          {"role":"model","parts":[{"text":"life is beautiful for the one wo enjoys it"}]}]
res=client.models.generate_content(model="gemini-2.5-flash"
                                   ,contents=contents)
print(res.text)

