from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base
from pgvector.sqlalchemy import Vector
from utilities.embedding_function import generate_embedding
from dotenv import load_dotenv

Base = declarative_base()
load_dotenv()

class Confluence_db_entry(Base):
    __tablename__ = "confluence_db_entry"
    id = Column(Integer, primary_key=True, autoincrement=True)
    confluence_id =  Column(Integer, nullable=False, index=True) 
    text = Column(String, nullable=False)
    createdAt = Column(Float, nullable=False)
    embedding = Column(Vector(1536), nullable=False)

    def __init__(self, confluence_id, text, createdAt, **kw):
        super().__init__(**kw)
        self.confluence_id = confluence_id
        self.text = text
        self.createdAt = createdAt
        self.embedding = generate_embedding(text)

    def save(self, session):
        session.add(self)
        session.commit()

    def delete(self, session):
        session.delete(self)
        session.commit()
    


