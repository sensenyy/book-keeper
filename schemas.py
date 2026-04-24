from pydantic import BaseModel
from typing import Optional
#创建图书时的请求体
class BookCreate(BaseModel):
    title: str
    author: str
    status: Optional[str] = "available"

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    status: str

    class Config:
        from_attributes = True #允许orm对象自动转换