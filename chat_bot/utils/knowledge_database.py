import os
import asyncpg
from utils.embedding import generate_embedding
from dotenv import load_dotenv

load_dotenv()
LIMIT = 5

async def get_db_connection():
    return await asyncpg.connect(os.environ["DATABASE_URL"])

async def find_similar_questions_slack(question: str) -> str:
    embedding = await generate_embedding(question)
    try:
        conn = await get_db_connection()
        # gets the closest slack questions and answers based on the embedding via cosine distance
        result = await conn.fetch(
            """
            SELECT id, question, answer, embedding
            FROM "SlackQA_jinaai"
            ORDER BY embedding <=> $1 ASC
            LIMIT $2
            """,
            str(embedding),
            LIMIT
        )
        await conn.close()

        if result:
            answers = [row['question'] + " " +row["answer"] for row in result]
            return answers
        return ["no answer found"]
    except Exception as e:
        print("Error executing query:", e)
        return ["no answer found"]

async def find_text_confluence(question: str) -> str:
    embedding = await generate_embedding(question)
    try:
        conn = await get_db_connection()
        # gets the closest confluence texts based on the embedding via cosine distance
        result = await conn.fetch(
            """
            SELECT id, text, embedding
            FROM "confluence_db_entry_jinaai"
            ORDER BY embedding <=> $1 ASC
            LIMIT $2
            """,
            str(embedding),
            LIMIT
        )
        await conn.close()

        if result:
            texts = [row['text'] for row in result]
            return texts
        return ["no answer found"]
    except Exception as e:
        print("Error executing query:", e)
        return "no answer found"

# used to load the documents for bm25
async def load_slack_documents_from_db() -> list:
    conn = await get_db_connection()

    rows = await conn.fetch('SELECT id, question, answer FROM "SlackQA"')
    await conn.close()
    slack_data = []

    for row in rows:
        slack_data.append(
            {
                "id": str(row["id"]),
                "question": row["question"],
                "answer": row["answer"],
            }
        )

    return slack_data

# used to load the documents for bm25
async def load_confluence_documents_from_db() -> list:
    conn = await get_db_connection()

    rows = await conn.fetch('SELECT id, text FROM "confluence_db_entry"')
    await conn.close()

    confluence_data = []
    for row in rows:
        confluence_data.append(
            {
                "id": str(row["id"]),
                "text": row["text"],
            }
        )

    return confluence_data

async def get_images(documments: list) -> list:
    conn = await get_db_connection()
    images = []
    for document in documments:
        question = document.split(" : ", 1)[0]
        rows = await conn.fetch(
            """
            SELECT image
            FROM "SlackQA"
            WHERE question LIKE $1
            """,
            question
        )
        if rows:
            images.extend([row['image'] for row in rows if row['image'] is not None])
    await conn.close()
    return images
