from fastapi import FastAPI, Response
import utils.db_functions as db
from fastapi.middleware.cors import CORSMiddleware
import subprocess
from pydantic import BaseModel
from apscheduler.schedulers.background import BackgroundScheduler

scheduler = BackgroundScheduler()
scheduler.start()
chat_bot_process = None


class IntervalRequest(BaseModel):
    interval: str

origins = [
    "http://localhost:5173", 
]

confluence_parser_interval_id = "confluence_parser"
slack_parser_interval_id = "slack_parser"

app = FastAPI(
    title="Demo FastAPI App",
    description="A simple API with 3 endpoints.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  
    allow_methods=["*"],         # Allows all standard HTTP methods (GET, POST, PUT, DELETE, etc.)
)

def start_slack_parser():
    print("Starting Slack parser...")
    script_dir = "/Users/erikwitt/Desktop/byteBuddy/slack_question_parser"
    subprocess.Popen(["./.venv/bin/python", 
                      "./slack_question_parser.py"],
                     cwd=script_dir)
    
def start_confluence_parser():
    print("Starting Confluence parser...")
    script_dir = "/Users/erikwitt/Desktop/byteBuddy/confluence_parser"
    subprocess.Popen(["./.venv/bin/python", 
                      "./confluence_parser.py"],
                     cwd=script_dir)

@app.post("/parser/confluence/interval", tags=["Confluence Parser"])
async def set_confluence_parser_interval(request: IntervalRequest):
    set_inteval_for_parser(request.interval, "confluence")
    
@app.post("/parser/slack/interval", tags=["Slack Parser"])
async def set_slack_parser_interval(request: IntervalRequest):
    set_inteval_for_parser(request.interval, "slack")

@app.post("/chatbot/start", tags=["Chatbot"])
async def start_chatbot():
    global chat_bot_process
    if chat_bot_process is None:
        chat_bot_process = subprocess.Popen(["../../chat_bot/.venv/bin/python", 
                      "../../chat_bot/chat_bot.py"])
        print("Chatbot started")
    else:
        chat_bot_process.terminate()
        chat_bot_process = None
        print("Chatbot stopped")

@app.post("/parser/confluence/start", tags=["Confluence Parser"])
def call_start_confluence_parser():
    start_confluence_parser()
    
@app.post("/parser/slack/start", tags=["Slack Parser"])
def call_start_slack_parser():
    start_slack_parser()

@app.get("/reaction/positive", tags=["positive reactions"])
async def get_positive_reactions():
    positive_reactions = await db.get_reactions("positive")
    return {"positive_reactions": positive_reactions}

@app.get("/reaction/negative", tags=["negative reactions"])
async def get_negative_reactions():
    negative_reactions = await db.get_reactions("negative")
    return {"negative_reactions": negative_reactions}

@app.delete("/reaction/positive", tags=["positive reactions"])
async def delete_positive_reactions():
    if await db.delete_reactions("positive"):
        return {Response(status_code=200)}
    return {Response(status_code=500)}

@app.delete("/reaction/negative", tags=["negative reactions"])
async def delete_negative_reactions():
    if await db.delete_reactions("negative"):
        return {Response(status_code=200)}
    return {Response(status_code=500)}

def set_inteval_for_parser(interval: str, type: str):
    interval_id = None
    what_parser = None
    if type == "confluence":
        interval_id = confluence_parser_interval_id
        what_parser = start_confluence_parser
    elif type == "slack":
        interval_id = slack_parser_interval_id
        what_parser = start_slack_parser
    try:
        scheduler.remove_job(interval_id)
    except Exception as e:
        pass
    if interval == "täglich":
        scheduler.add_job(what_parser, 'cron', hour=10, minute=0, id=interval_id)   # start at 10:00 every day
    elif interval == "wöchentlich":
        scheduler.add_job(what_parser, 'cron', day_of_week='mon', hour=10, minute=0, id=interval_id)  # start at 10:00 every Monday
    elif interval == "monatlich":
        scheduler.add_job(what_parser, 'cron', day=1, hour=10, minute=0, id=interval_id)  # start at 10:00 on the first day of every month
    
    print(f"Set interval for {type} parser to {interval}")
