from databases import init_db,engine,Base

from models import Book

if __name__ == "__main__":
    init_db()
    Base.metadata.create_all(bind=engine)
    print("数据库和book表创建成功")