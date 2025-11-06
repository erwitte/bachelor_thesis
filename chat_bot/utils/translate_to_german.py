import os
import openai
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.environ["OPENAI_API_KEY"]

# translates the query to German and gets user's language
async def translate_to_german(question: str) -> str:
    client = openai.AsyncOpenAI()

    system_prompt = (
        "You are a helpful assistant solely for translations. If the user's text is in German reply the text as is, "
        "if the user's text is not in German translate it to German. Do nothing besides translating the text. If the text does not need translation, correct its spellling. Add ';;' after the translation and add the user's language. "
    )

    try:
        completion = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question},
            ],
            temperature=0,
        )
        translated_query = completion.choices[0].message.content or "generating answer failed"
        return translated_query.rsplit(";;", 1)  # Split into question and language
    
    except Exception as e:
        print("Error calling OpenAI:", e)
        return "generating answer failed"
