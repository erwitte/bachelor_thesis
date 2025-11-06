import os
import openai
from dotenv import load_dotenv
import ollama

load_dotenv()
openai.api_key = os.environ["OPENAI_API_KEY"]


async def generate_embedding(text: str) -> list[float]:
    return jinaai(text)

async def open_ai_small(text: str) -> list[float]:
    client = openai.AsyncOpenAI()

    response = await client.embeddings.create(
        model="text-embedding-3-small",
        input=text,
        encoding_format="float"
    )
    embedding = response.data[0].embedding
    return embedding

def gemini(text: str) -> list[float]:
    to_send = [text]  # Gemini expects a list of strings
    embedding = model.get_embeddings(to_send)
    return embedding[0].values

def jinaai(text: str) -> list:
    response = ollama.embed(
        model="jina/jina-embeddings-v2-base-de",
        input=text,
    )
    
    return response["embeddings"][0]

async def open_ai_large(text: str) -> list[float]:
    client = openai.AsyncOpenAI()

    response = await client.embeddings.create(
        model="text-embedding-3-large",
        input=text,
        encoding_format="float"
    )
    embedding = response.data[0].embedding
    return embedding
