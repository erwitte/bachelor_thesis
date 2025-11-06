import openai
import os
from dotenv import load_dotenv

load_dotenv()

def generate_embedding(text):
    openai.api_key = os.environ["OPENAI_API_TOKEN"]
    response = openai.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    if response.data and len(response.data) > 0:
        return response.data[0].embedding
