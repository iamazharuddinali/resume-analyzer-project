from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from db import Base, engine
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    email = Column(String(100), unique=True)
    password = Column(String(100))

class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    resume_text = Column(Text)
    result = Column(Text)
    goal = Column(String(200))
    analyzed_at = Column(DateTime, default=datetime.now)

Base.metadata.create_all(bind=engine)
print("Tables created successfully!")