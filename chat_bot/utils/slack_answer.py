from utils.process_answers import generate_answer, stream_generate_answer
from utils.bundle_answers import get_reranked_retrieved_data
from utils.translate_to_german import translate_to_german
import asyncio
from io import BytesIO
import base64

PAUSE_TIME = 15  # in seconds

async def generate_slack_answer(user_text: str) -> str:
    user_text, user_language = await translate_to_german(user_text)       # [0] is the question, [1] is the user's language
    print(f"User text after translation: {user_text}, User language: {user_language}")
    retrieved_documents, images = await get_reranked_retrieved_data(user_text)
    generated_answer = await generate_answer(user_text, user_language, retrieved_documents)
    return generated_answer, images

async def check_if_already_answered(client, channel_id: str, ts: str) -> bool:
    replies = await client.conversations_replies(channel=channel_id, ts=ts)
    return len(replies.get("messages", [])) > 1

async def stream_slack_answer(user_text: str, client, channel: str):
    message_ts = 0
    user_text, user_language = await translate_to_german(user_text)       # [0] is the question, [1] is the user's language
    print(f"User text after translation: {user_text}, User language: {user_language}")
    retrieved_documents, images = await get_reranked_retrieved_data(user_text)
    accumulated_text = ""
    async for chunk in stream_generate_answer(user_text, user_language, retrieved_documents):
        accumulated_text += chunk
        # stream needs initial message to update
        if message_ts == 0:
            post_response = await client.chat_postMessage(
                channel=channel,
                text=accumulated_text
            )
            message_ts = post_response.get("ts")
        await client.chat_update(channel=channel, ts=message_ts, text=accumulated_text)
    for image in images:
        file_bytes = BytesIO(base64.b64decode(image))
        await client.files_upload_v2(
            file=file_bytes,
            filename="Slack image",
            channel=channel,
        )

async def handle_channel_messages(text: str, client, channel: str, ts: str):
    await asyncio.sleep(PAUSE_TIME)
    already_answered = await check_if_already_answered(client, channel, ts)
    if already_answered:
        return
    reply, images = await generate_slack_answer(text)
    await client.chat_postMessage(channel=channel, text=reply, thread_ts=ts)
    # sends all images associdated with the slack question
    for image in images:
        file_bytes = BytesIO(base64.b64decode(image))
        await client.files_upload_v2(
            file=file_bytes,
            filename="Slack image",
            channel=channel,
            thread_ts=ts,
        )
    