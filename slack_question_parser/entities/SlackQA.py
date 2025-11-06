from sqlalchemy import create_engine, Column, Integer, String, Float, func
from sqlalchemy.orm import declarative_base, sessionmaker
from pgvector.sqlalchemy import Vector
from utils.embedding import generate_embedding
from dotenv import load_dotenv
import os
from time import time

Base = declarative_base()
load_dotenv()
engine = create_engine(os.environ.get("DATABASE_URL"))
Session = sessionmaker(bind=engine)

def get_session():
    return Session()

class SlackQA(Base):
    __tablename__ = "SlackQA"
    id = Column(Integer, primary_key=True, autoincrement=True)
    question =  Column(String, nullable=False) 
    answer = Column(String, nullable=False)
    createdAt = Column(Float, nullable=False)
    embedding = Column(Vector(1536), nullable=False)
    image = Column(String, nullable=True)  # Optional field for image
    # todo 
    def __init__(self, question, answer, embedding, image, **kw):
        super().__init__(**kw)
        self.question = question
        self.answer = answer
        self.createdAt = time()
        self.embedding = embedding
        self.image = image if image else None
        
    @classmethod
    async def create(cls, question, answer, image=None):
        split_question = question.split(": ", 1)
        question = split_question[1]
        embedding = await generate_embedding(question)
        return cls(question, answer, embedding, image)

    def save(self, session):
        session.add(self)
        session.commit()

    def delete(self, session):
        session.delete(self)
        session.commit()

    @classmethod
    def get_latest_timestamp(cls) -> float | None:
        session = get_session()
        latest_timestamp = session.query(func.max(cls.createdAt)).scalar()
        session.close()
        return latest_timestamp if latest_timestamp is not None else 0
