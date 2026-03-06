import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
api_key=os.getenv("OPENAI_API_KEY")
print(api_key)

opneai=OpenAI()
def msg(topic):
    messages=[{"role":"system","content":"you are a helpful assistant"},
          {"role":"user","content":"provide top information about "+topic}]
    #this format for calling open ai model is mandatory
    return messages
res=opneai.chat.completions.create(model="gpt-4.1-mini",messages=msg("latest iran news"))
print(res.choices[0].message.content)


