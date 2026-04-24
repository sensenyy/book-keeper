from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse

app = FastAPI()

# 模拟数据库
fake_db = {1: {"id": 1, "title": "测试书", "author": "作者", "status": "available"}}

@app.get("/", response_class=HTMLResponse)
def index():
    book = fake_db[1]
    return f"""
    <html>
    <body>
        <h1>测试编辑功能</h1>
        <p>书名：{book['title']}</p >
        <p>作者：{book['author']}</p >
        <p>状态：{book['status']}</p >
        <a href=" ">点击这里编辑</a >
    </body>
    </html>
    """

@app.get("/books/{book_id}/edit", response_class=HTMLResponse)
def edit_page(book_id: int):
    book = fake_db.get(book_id)
    if not book:
        return "<h2>图书不存在</h2>"
    return f"""
    <html>
    <body>
        <h2>编辑图书 ID: {book_id}</h2>
        <form action="/books/{book_id}/edit" method="post">
            <p>书名：<input type="text" name="title" value="{book['title']}"></p >
            <p>作者：<input type="text" name="author" value="{book['author']}"></p >
            <button type="submit">保存</button>
        </form>
        <a href="/">返回</a >
    </body>
    </html>
    """

@app.post("/books/{book_id}/edit")
def update_book(book_id: int, title: str = Form(...), author: str = Form(...)):
    if book_id in fake_db:
        fake_db[book_id]["title"] = title
        fake_db[book_id]["author"] = author
    return RedirectResponse(url="/", status_code=303)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=8000)