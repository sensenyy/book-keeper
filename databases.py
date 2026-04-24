from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base

# 连接字符串格式：mysql+pymysql://用户名:密码@主机:端口/数据库名
DATABASE_URL = "mysql+pymysql://root:070717@localhost:3306/bookkeeper_db"

# 创建引擎，echo=True 会在控制台打印 SQL 语句（方便调试）
engine = create_engine(DATABASE_URL, echo=True)

# 创建会话工厂，用于后续操作数据库
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 创建基类，所有模型（表）都要继承它
Base = declarative_base()

# 这个函数用来创建数据库（如果不存在的话）
def init_db():
    temp_engine = create_engine("mysql+pymysql://root:070717@localhost:3306")
    with temp_engine.connect() as conn:
        conn.execute(text("CREATE DATABASE IF NOT EXISTS bookkeeper_db"))
        conn.commit()