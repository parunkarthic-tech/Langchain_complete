import os
from dotenv import load_dotenv
#1. latest
# from google import genai

# 2. deprecated
# import google.generativeai as genai

#3. through langchain

import langchain
print(langchain.__version__)
from langchain_google_genai import ChatGoogleGenerativeAI







load_dotenv()



gemini_key=os.getenv("GEMINI_API_KEY")
print(gemini_key)

# 1.
# client = genai.Client(api_key=gemini_key)

# 2.
# genai.configure(api_key=gemini_key)

# 1.
# response = client.models.generate_content(
#     model="gemini-2.5-flash",
#     contents="Write a poem about the sea in the style of Shakespeare.",
    
    
# )

# print(response.text)


# 2.
# model = genai.GenerativeModel(
#     "gemini-2.5-flash",
#     generation_config={
#         "max_output_tokens": 256,   
#         "temperature": 0.7,
#     }
# )

# response = model.generate_content(
#     "Write a poem about the sea in the style of Shakespeare."   
# )

# print(response.text)


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
    max_output_tokens=1000,
    google_api_key=gemini_key
    
)

response = llm.invoke("write a poem about batman")

print(response.content)