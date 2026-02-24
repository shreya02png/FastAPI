# This defines:
# User table
# Task table
# Relationships
# Example logic inside (conceptually):
# class User(Base)
# class Task(Base)
# ForeignKey
# relationship()
# Important:
# This file represents how database tables look.


from sqlalchemy import Boolean, Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    hashed_password = Column(String(200),nullable=False)
    
    tasks = relationship("Task", back_populates="owner")
    
class Task(Base):
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    completed = Column(Boolean, default=False)
    
    user_id = Column(Integer, ForeignKey("users.id"))
    
    owner = relationship("User", back_populates="tasks")