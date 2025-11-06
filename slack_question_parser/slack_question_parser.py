import os
import asyncio
from dotenv import load_dotenv
from utils.slack_parsing import get_all_initial_messages, handle_threads, merge_consecutive_messages

load_dotenv()

SLACK_TOKEN = os.environ.get("SLACK_API_TOKEN_PARSER")
CHANNEL_ID = os.environ.get("SLACK_CHANNEL_ID")

async def main():
    messages = []
    try:
        messages = await get_all_initial_messages()
        merged_messages = merge_consecutive_messages(messages)
        await handle_threads(merged_messages)

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())
