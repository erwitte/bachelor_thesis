import openai
import os
from dotenv import load_dotenv
import base64
import httpx

load_dotenv()
openai.api_key = os.environ["OPENAI_API_KEY"]

# test url: https://files.slack.com/files-pri/T0HKTF1RB-F076KKCCKEH/bild_05.06.24_um_11.30.jpeg
async def slack_image_to_base64(file_url: str) -> str:
    try:
        headers = {
            "Authorization": f"Bearer {os.environ['SLACK_API_TOKEN_PARSER']}",
        }
        async with httpx.AsyncClient() as http_client:
            response = await http_client.get(file_url, headers=headers, timeout=30.0) # Increased timeout
            response.raise_for_status()
            image_data = await response.aread()
            return base64.b64encode(image_data).decode("utf-8")
            

    except Exception as e:
        print(f"Error fetching file: {e}")
        return "Error fetching file"
    

async def select_image(question: str, possible_answers: list[str]) -> str:
    client = openai.AsyncOpenAI()

    system_prompt = (
        """
        You are a highly specialized analysis bot. Your only function is to determine if a question in a conversation is answered by an image. You must follow the rules precisely.

### Objective
Analyze the user's question and the conversation thread. Identify if an image, represented as `[image N]`, is the most likely answer to the question.

### Core Logic
You cannot see the images. Your decision must be based entirely on contextual clues.
1.  The questioner CANNOT answer his own question.
2.  The data you get is structured as follows: user_id: text.
3.  If an image is the last response in a thread, it's most likely the answer. By last response is meant the last response that is not from the questioner.

### Output Rules (CRITICAL)
- If you determine an image answers the question, your response MUST be only the integer index of that image. (e.g., `3`)
- If no image answers the question (the answer is in text, the question isn't answered, or images are irrelevant), your response MUST be the single, lowercase word `none`.
- DO NOT provide any explanation, commentary, or any text other than the integer or the word `none`.
"""
    )

    user_content = f"question: {question}\npossible answers: {possible_answers}"

    try:
        completion = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content},
            ],
            temperature=0.1
        )
        selected_answer = completion.choices[0].message.content or "selecting answer failed"
        return selected_answer
    except Exception as e:
        return "selecting answer failed"

async def process_image(content) -> str:
    client = openai.AsyncOpenAI()
    response = await client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": """
You are a specialized analysis bot. Your function is to analyze a conversation containing text and actual images to determine if an image visually answers a question.

### Objective
The very first text in the given list is the question to be answered. Then, you must determine if one of the provided images is a direct and relevant visual answer to it.

### Core Logic
1.  **Visual Analysis is Key:** You will be given a sequence of text and images. You MUST analyze the visual content of the images to make your decision.
2.  **Question & Answer:** The very first text is the question. Examine the images that appear *after* the question to see if one provides a direct answer.
3.  **Image Indexing:** Images are indexed starting from 0. The first image in the conversation is index `0`, the second is `1`, and so on.
4.  **Contextual Rule:** An image is a more likely answer if it is provided by a different user than the one who asked the question.

### Output Rules (CRITICAL)
- If an image directly answers the question, your response MUST be only the integer index of that image (e.g., `0`, `1`, `2`).
- If no image answers the question, or if the answer is purely text, your response MUST be the single, lowercase word `none`.
- DO NOT provide any explanation, reasoning, or any text other than the integer or the word `none`.
            """
        },
        {
            "role": "user",
            "content": content,
        }],
    )
    
    return response.choices[0].message.content

async def stream_process_image(text: str, base64_image:str):
    client = openai.AsyncOpenAI()
    stream = await client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{
        "role": "user",
        "content": [
            {"type": "text", "text": text},
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:image/jpeg;base64,{base64_image}",
                },
            },
            ],
        }],
        stream=True,
    )
    async for chunk in stream:
            if chunk.choices[0].delta and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
