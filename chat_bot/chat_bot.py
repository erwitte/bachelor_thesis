import os
import asyncio
from slack_bolt.async_app import AsyncApp
from slack_bolt.adapter.socket_mode.aiohttp import AsyncSocketModeHandler
from utils.bm25 import set_up_bm25
from dotenv import load_dotenv
from slack_bolt.adapter.socket_mode.async_handler import AsyncSocketModeHandler
from utils.reactions_database import add_positive_reaction, add_negative_reaction
from utils.slack_answer import stream_slack_answer, handle_channel_messages


load_dotenv()

app = AsyncApp(
    token=os.environ["SLACK_API_TOKEN_BOT"],
    signing_secret=os.environ["SLACK_SIGNING_SECRET"]
)

@app.event("message")
async def handle_message_events(event, client):
    channel = event.get("channel")
    text = event.get("text", "")
    ts = event.get("ts")
    channel_type = event.get("channel_type")
    subtype = event.get("subtype", "")
    bot_id = event.get("bot_id", None)

    if (not subtype or subtype == "file_share") and not bot_id:   
        if channel_type == "im":
            await stream_slack_answer(text, client, channel)

        elif channel_type == "channel":
            await handle_channel_messages(text, client, channel, ts)

@app.event("reaction_added")
async def handle_reactions(event, client, logger):
    # is only triggered if bot is somehow involved
    reaction_name = event.get("reaction")
    item = event.get("item")
    channel_id = item.get("channel")    # first letter of channel_id == D is direct message/im
    message_ts = item.get("ts")
    if channel_id[0] == "D": # Timestamp of the message not of the reaction
        response = await client.reactions_get(
                    channel=channel_id,
                    timestamp=message_ts,
                    full=True # To get the message text as well
                )
        message_details = response.data.get("message")
        message_text = message_details.get("text")
        if reaction_name == "thumbsup" or reaction_name == "thumbsup_all" or reaction_name == "+1" or reaction_name == "white_check_mark":
            await add_positive_reaction(message_text)
        elif reaction_name == "thumbsdown" or reaction_name == "thumbsdown_all" or reaction_name == "-1":
            await add_negative_reaction(message_text)

async def main():
        handler = AsyncSocketModeHandler(app, os.environ["SLACK_SOCKET_MODE_TOKEN"])
        await set_up_bm25()
        await handler.start_async()

if __name__ == "__main__":
    asyncio.run(main())
