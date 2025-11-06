from dotenv import load_dotenv
import os
from slack_sdk.web.async_client import AsyncWebClient
import asyncio
from entities.SlackQA import SlackQA, get_session
from utils.image_processing import process_image, slack_image_to_base64
from utils.process_answer import get_selected_answer
from time import time

load_dotenv()

SLACK_TOKEN = os.environ.get("SLACK_API_TOKEN_PARSER")
CHANNEL_ID = os.environ.get("SLACK_CHANNEL_ID")

TIME_LIMIT = 120  # seconds for messages to be consecutive

client = AsyncWebClient(token=SLACK_TOKEN)

async def get_all_initial_messages() -> list[dict]:
    # index 0 of messages will be the latest message,  index max -1 will be the oldest message
    messages = []
    cursor = None
    while True:
        history_response = await client.conversations_history(
            channel=CHANNEL_ID, cursor=cursor
        )
        messages.extend(history_response.get("messages"))

        # Check if there are more pages to fetch
        if history_response.get("has_more"):
            cursor = history_response.get("response_metadata", {}).get("next_cursor")
            print("in 'get_all_initial_messages', going to sleep for 61 seconds to avoid rate limits")
            await asyncio.sleep(61) 
        else:
            break

    print("Finished processing all initial messages in the channel.")
    return messages

def merge_consecutive_messages(messages: list[dict]) -> list[dict]:
    # my_list[start : stop : step] -> creates reverse copy
    messages_oldest_to_newest = messages[::-1]
    merged_messages = [messages_oldest_to_newest[0]]
    for current_message in messages_oldest_to_newest[1:]:
        # [-1] -> gets second to last item in list
        last_merged_message = merged_messages[-1]

        is_same_user = last_merged_message.get("user") == current_message.get("user")
        if is_same_user:
            timestamp_distance = float(current_message.get("ts")) - float(last_merged_message.get("ts"))

            if timestamp_distance < TIME_LIMIT:
                text_from_older_message = last_merged_message.get("text", "")
                
                # 2. Make a copy of the newer message to avoid modifying the original list.
                updated_message = current_message.copy()
                
                # 3. Combine the texts, with the older text first.
                updated_message["text"] = text_from_older_message + "\n" + updated_message.get("text", "")
                
                # 4. Replace the last item in merged_messages with our updated message.
                merged_messages[-1] = updated_message
            else:
                # Same user, but too much time has passed. Start a new message.
                merged_messages.append(current_message)
        else:
            # Different user. Start a new message.
            merged_messages.append(current_message)
            
    return merged_messages

async def get_image(thread_response, index_to_get: int) -> str:
    current_index: int = 0
    for response in thread_response.data.get("messages", []):
        if response.get("files"):
            file_id = response.get("files")[0].get("id")
            file_info = await client.files_info(file=file_id)
            # if file is not  image  the file gets omitted
            file_mimetype = file_info["file"]["filetype"]
            if file_mimetype != "jpg" and file_mimetype != "png":
                continue
            if current_index == index_to_get:
                file_url = file_info["file"]["url_private"]
                return await slack_image_to_base64(file_url)
            else:
                current_index += 1

async def handle_threads(messages:list[dict]):
    session = get_session()
    messages = omit_previous_entries(messages)
    for message in messages:
        message_ts = message.get("ts")
        thread_ts = message.get("thread_ts")

        # thread_ts == None -> no replies
        if thread_ts != None:
            thread_response = await client.conversations_replies(channel=CHANNEL_ID, ts=message_ts)
            print("in 'handle_threads', going to sleep for 61 seconds to avoid rate limits")
            await asyncio.sleep(61)
                    
            image_in_thread = False
            extracted_thread = []
            for response in thread_response.data.get("messages", []):
                extracted_thread.append(f"{response.get("user")}: {response.get("text")}")
                # deleted images dont have a name
                # anstatt .get(name) get("url_private")
                if response.get("files") and response.get("files")[0].get("name") != None:
                    image_in_thread = True
                # files in here
                #print(f"{response.get("user")}: {response.get("text")}")
            
            image_api_content = []           
            if image_in_thread:
                for response in thread_response.get("messages", []):
                    image_api_content.append(
                        {
                            "type": "text",
                            "text": f"{response.get("user")}: {response.get("text")}"
                        },
                    )
                    if response.get("files"):
                        file_id = response.get("files")[0].get("id")
                        file_info = await client.files_info(file=file_id)
                        # if file is not  image  the file gets omitted
                        file_mimetype = file_info["file"]["filetype"]
                        if file_mimetype != "jpg" and file_mimetype != "png":
                            continue
                        file_url = file_info["file"]["url_private"]
                        image_api_content.append(
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{await slack_image_to_base64(file_url)}",
                                },
                            },
                        )

            image_index = "none"            
            if image_in_thread:
                image_index = await process_image(image_api_content)

            processed_answer = await get_selected_answer(extracted_thread[0], extracted_thread[1:])
            new_entry = None
            if image_index != "none":
                selected_image = await get_image(thread_response, int(image_index))
                new_entry = await SlackQA.create(extracted_thread[0], processed_answer, image=selected_image)
            else:
                new_entry = await SlackQA.create(extracted_thread[0], processed_answer)
                
            new_entry.save(session) 
            
def omit_previous_entries(messages: list[dict]) -> list[dict]:
    latest_timestamp = SlackQA.get_latest_timestamp()
    if latest_timestamp == 0:
        print("No previous entries found, returning all messages.")
        return messages

    filtered_messages = []
    for message in messages:
        print("hemlo")
        if float(message.get("ts")) > latest_timestamp:
            filtered_messages.append(message)
    
    return filtered_messages
            
