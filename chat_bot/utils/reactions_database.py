from time import time
import asyncpg
import os
from dotenv import load_dotenv

load_dotenv()

async def get_db_connection():
    return await asyncpg.connect(os.environ["DATABASE_URL"])

async def add_negative_reaction(text_content: str):
    sql = "INSERT INTO reactions_negative (timestamp, text) VALUES ($1, $2)"
    conn = None
    try:
        conn = await get_db_connection()
        await conn.execute(sql, time(), text_content)
    finally:
        if conn:
            await conn.close()

async def add_positive_reaction(text_content: str):
    sql = "INSERT INTO reactions_positive (timestamp, text) VALUES ($1, $2)"
    conn = None
    try:
        conn = await get_db_connection()
        await conn.execute(sql, time(), text_content)
    finally:
        if conn:
            await conn.close()
