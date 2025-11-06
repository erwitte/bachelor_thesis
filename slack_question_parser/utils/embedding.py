import os
import openai
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.environ["OPENAI_API_KEY"]

async def generate_embedding(text: str) -> list[float]:
    client = openai.AsyncOpenAI()

    response = await client.embeddings.create(
        model="text-embedding-3-small",
        input=text,
        encoding_format="float"
    )
    embedding = response.data[0].embedding
    return embedding
