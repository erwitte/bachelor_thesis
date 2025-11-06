import os
import openai
from dotenv import load_dotenv
load_dotenv()


async def get_selected_answer(question: str, possible_answers: list[str]) -> str:
    openai.api_key = os.environ.get("OPENAI_API_KEY")
    client = openai.AsyncOpenAI()

    system_prompt = (
        """
        You are a helpful assistant that synthesizes answers. Your task is to return the best answer from the following list of messages.

Follow these rules strictly:
1.  Each given entry consists of the user's ID, followed by a colon and a space, and then the message text. For example: U123ABC: This is a sample message.
2.  Identify the most helpful and conclusive answer in the list. This is often the last message not from the original questioner.
3.  **Rewrite the answer in your own words to be general and impersonal.** During this rewrite, you MUST remove all personal names (like Jakob, Maria, etc.) and conversational greetings (like 'Hi', 'Hallo').
4.  If previous messages contain relevant, non-conflicting details, integrate them into the final answer. If answers are truly conflicting, summarize the different viewpoints.
5.  Do not add any information that is not present in the provided texts.
6.  The final output must be in German and have no text decoration (like markdown or quotes).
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