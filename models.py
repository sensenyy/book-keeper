from sqlalchemy import Column,Integer,String,Enum

from databases import Base

class Book( Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), index=True, nullable=False)
    author = Column(String(50), index=True, nullable=False)
    status = Column(Enum("available", "borrowed", name = "status"), default="available", nullable=False)