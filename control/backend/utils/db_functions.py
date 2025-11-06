import asyncpg
import os
from dotenv import load_dotenv
from datetime import datetime, timezone

load_dotenv()

async def get_db_connection():
    return await asyncpg.connect(os.environ["DATABASE_URL"])


async def get_reactions(type: str):
    conn = None
    try:
        conn = await get_db_connection()
        reactions = await conn.fetch("SELECT * FROM reactions_" + type)
        return reactions
    finally:
        if conn:
            await conn.close()
            
async def delete_reactions(type: str) -> bool:
    conn = None
    try:
        conn = await get_db_connection()
        await conn.execute("DELETE FROM reactions_" + type)
        return True
    except Exception as e:
        print(f"Error deleting reactions of type {type}: {e}")
        return False
    finally:
        if conn:
            await conn.close()
            
