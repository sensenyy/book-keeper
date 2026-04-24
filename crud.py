from fastapi import HTTPException

from sqlalchemy.orm import Session
from models import Book
from schemas import BookCreate,BookResponse

#获取所有图书
def get_books(db:Session,title:str = None,author:str = None):
    query = db.query(Book)
    if title:
        query = query.filter(Book.title.contains(title))
    if author:
        query = query.filter(Book.author.contains(author))
    return query.all()

#获取指定图书
def get_book(db:Session,book_id:int):
    return db.query(Book).filter(Book.id == book_id).first()

#创建图书
def create_book(db:Session,book:BookCreate):
    db_book = Book(title=book.title,author=book.author,status=book.status)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

#更新图书
def update_book(db:Session,book_id:int,book:BookCreate):
    db_book = get_book(db,book_id)
    if db_book:
        db_book.title = book.title
        db_book.author = book.author
        db_book.status = book.status
        db.commit()
        db.refresh(db_book)
        return db_book
    else:
        return None

#删除图书
def delete_book(db:Session,book_id:int):
    db_book = get_book(db,book_id)
    if db_book:
        db.delete(db_book)
        db.commit()
        return db_book
    else:
        return None
