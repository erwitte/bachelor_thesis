import os
import openai
from dotenv import load_dotenv
import time
from google import genai
import ollama

load_dotenv()
openai.api_key = os.environ["OPENAI_API_KEY"]

async def generate_answer(question: str, user_language: str, retrieved_documents: list) -> str:
    system_prompt = (
        "You are a precise and reliable assistant. Always answer strictly based on the retrieved documents below." +
        " Do not add, assume, or invent any facts—even if the question appears incomplete or misleading." +
        " When answering, prioritize clarity and accuracy: rephrase or directly quote relevant document parts, combining multiple pieces of information if needed."+
        " If the documents contain conflicting, outdated, or ambiguous content, say so clearly and proceed carefully." +
        " If no answer is found in the documents, state this transparently. Then advise the user to rephrase the question or check for possible errors orambiguity" +
        " Your response must be well-structured, faithful to the provided information, and free from speculation." +
        " Retrieved documents:\n" +
        f"{retrieved_documents}\n" +
        f"Answer the question in {user_language}."
    )

    return await generate_answer_openai(system_prompt, question)

async def stream_generate_answer(question: str, user_language: str, retrieved_documents: list):
    # system_prompt = (
    # "You are a helpful assistant. Use ONLY information from the retrieved documents to answer."
    # " Do not invent facts. Rephrase or extract from documents for a clear response."
    # " If an answer is found, provide it."
    # " If no answer is found in the documents, state this. Then, suggest the user check their query for alternative spellings or phrasings, as this might yield better results."
    # " Retrieved documents are:\n"
    # f"{retrieved_documents}\n"
    # f"Answer the question in {user_language}."
    # )
    # system_prompt = (
    #     "You are a reliable and precise assistant. Always base your answer solely on the retrieved documents."
    #     " Do not make assumptions or invent facts. Rephrase or directly quote relevant parts for clarity."
    #     " If multiple parts of the documents are relevant, combine them carefully into a complete and coherent answer."
    #     " If the documents contain conflicting or ambiguous information, mention this explicitly and proceed cautiously."
    #     " If no relevant answer can be found, clearly state this."
    #     " In that case, suggest the user refine their query—for example, by rephrasing or checking for typos."
    #     " Retrieved documents:\n"
    #     f"{retrieved_documents}\n"
    #     f"Answer the question in {user_language}."
    # )
    system_prompt = (
        "You are a precise and reliable assistant. Always answer strictly based on the retrieved documents below."
        " Do not add, assume, or invent any facts—even if the question appears incomplete or misleading."
        " When answering, prioritize clarity and accuracy: rephrase or directly quote relevant document parts, combining multiple pieces of information if needed."
        " If the documents contain conflicting, outdated, or ambiguous content, say so clearly and proceed carefully."
        " If no answer is found in the documents, state this transparently. Then advise the user to rephrase the question or check for possible errors or ambiguity."
        " Your response must be well-structured, faithful to the provided information, and free from speculation."
        " Retrieved documents:\n"
        f"{retrieved_documents}\n"
        f"Answer the question in {user_language}."
    )

    
    async for chunk in generate_answer_openai_streamed(system_prompt, question):
        yield chunk
    
# generates answer for slack channel, no stream
async def generate_answer_openai(system_prompt: str, question: str) -> str:
    client = openai.AsyncOpenAI()

    try:
        completion = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question},
            ],
            temperature=0,
        )
        return completion.choices[0].message.content or "generating answer failed"
    except Exception as e:
        print("Error calling OpenAI:", e)
        return "generating answer failed"  

# generates answer for dms, streamed
async def generate_answer_openai_streamed(system_prompt: str, question: str):
    client = openai.AsyncOpenAI()

    try:
        stream = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question},
            ],
            temperature=0,
            stream=True,
        )
        async for chunk in stream:
            time.sleep(0.4)
            if chunk.choices[0].delta and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
    
    except Exception as e:
        print("Error calling OpenAI:", e)
        yield "generating answer failed"
        
def generate_answer_gemini(system_prompt: str, question: str) -> str:
    client = genai.Client()

    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=system_prompt
    )
    return response.text

async def generate_answer_gemini_streamed(system_prompt: str, question: str) -> str:
    client = genai.Client()

    response = client.models.generate_content_stream(
        model="gemini-2.5-flash", contents=system_prompt
    )
    for chunk in response:
        if chunk.text:
            yield chunk.text
        else:
            yield "generating answer failed"
            
async def generate_answer_ollama(system_prompt: str, question: str) -> str:
    try:
        response = ollama.chat(
            model="mistral",  # or another model you have locally (e.g. "mistral", "phi3", etc.)
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": system_prompt}
            ]
        )
        return response['message']['content']
    except Exception as e:
        print("Error calling Ollama:", e)
        return "generating answer failed"
    
async def generate_answer_ollama_streamed(system_prompt: str, question: str) -> str:
    try:
        stream = ollama.chat(
            model="mistral",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": system_prompt}
            ],
            stream=True
        )
        for chunk in stream:
            if "message" in chunk and "content" in chunk["message"]:
                yield chunk["message"]["content"]
    except Exception as e:
        print("Error calling Ollama:", e)
        yield "generating answer failed"
