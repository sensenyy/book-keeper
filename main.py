from fastapi import FastAPI, Depends, HTTPException, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session
from databases import SessionLocal
from schemas import BookCreate
import crud

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", response_class=HTMLResponse)
def index(title: str = None, author: str = None, db: Session = Depends(get_db)):
    books = crud.get_books(db, title=title, author=author)
    rows = ""
    for book in books:
        status_text = "在架" if book.status == "available" else "借出"
        status_class = "badge-available" if book.status == "available" else "badge-borrowed"
        rows += f"""
        <tr>
            <td>{book.id}</td>
            <td><strong>{book.title}</strong></td>
            <td>{book.author}</td>
            <td><span class="badge {status_class}">{status_text}</span></td>
            <td class="actions">
                <a href=" " class="btn-edit">编辑</a >
                <form action="/books/{book.id}/delete" method="post" onsubmit="return confirm('确定删除吗？');" style="display:inline;">
                    <button type="submit" class="btn-del">删除</button>
                </form>
            </td>
        </tr>
        """
    search_title = title if title else ""
    search_author = author if author else ""
    html_content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>墨屿·书斋 | 图书管理</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300;400;500;600&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: 'Inter', sans-serif;
            background: linear-gradient(145deg, #e9e6e0 0%, #d9d2c5 100%);
            min-height: 100vh;
            padding: 2rem 1.5rem;
            color: #2c2b28;
        }}
        .glass-container {{
            max-width: 1400px;
            margin: 0 auto;
            background: rgba(245, 240, 235, 0.5);
            backdrop-filter: blur(14px);
            border-radius: 2rem;
            padding: 2rem;
            box-shadow: 0 25px 45px -12px rgba(0, 0, 0, 0.2), inset 0 1px 0 rgba(255,255,255,0.6);
            border: 1px solid rgba(255,255,245,0.4);
        }}
        .nav-bar {{
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            flex-wrap: wrap;
            margin-bottom: 2.5rem;
            padding-bottom: 0.75rem;
            border-bottom: 1px solid rgba(120, 100, 80, 0.2);
        }}
        .logo {{
            font-size: 1.8rem;
            font-weight: 600;
            background: linear-gradient(135deg, #5e5b56, #3a3834);
            background-clip: text;
            -webkit-background-clip: text;
            color: transparent;
        }}
        .logo i {{ color: #9b7b5c; margin-right: 0.3rem; }}
        .nav-links a {{
            text-decoration: none;
            color: #5a554e;
            font-weight: 500;
            margin-left: 1.8rem;
            transition: 0.2s;
        }}
        .nav-links a:hover {{ color: #9b7b5c; }}
        .grid-2cols {{
            display: grid;
            grid-template-columns: 1fr 1.8fr;
            gap: 1.8rem;
            align-items: start;
        }}
        .card {{
            background: rgba(255, 252, 245, 0.75);
            backdrop-filter: blur(8px);
            border-radius: 28px;
            padding: 1.5rem;
            box-shadow: 0 12px 28px -8px rgba(0, 0, 0, 0.08);
            transition: all 0.25s ease;
            height: 100%;
        }}
        .card:hover {{
            transform: translateY(-4px);
            background: rgba(255, 254, 250, 0.85);
            box-shadow: 0 20px 32px -12px rgba(0, 0, 0, 0.12);
        }}
        input, select, .btn-primary, .btn-secondary {{
            border-radius: 60px;
            border: 1px solid rgba(140, 120, 100, 0.25);
            background: rgba(255,255,245,0.7);
            padding: 0.6rem 1rem;
            font-family: inherit;
            font-size: 0.9rem;
            transition: 0.2s;
            outline: none;
            width: 100%;
            margin-bottom: 1rem;
        }}
        input:focus, select:focus {{
            border-color: #b29a7c;
            box-shadow: 0 0 0 3px rgba(178, 154, 124, 0.2);
            background: white;
        }}
        .btn-primary {{
            background: #9b7b5c;
            color: white;
            border: none;
            cursor: pointer;
            font-weight: 500;
        }}
        .btn-primary:hover {{ background: #83694f; transform: translateY(-2px); }}
        .btn-secondary {{
            background: #e2d9d0;
            color: #4a423a;
            border: none;
            cursor: pointer;
        }}
        .book-table {{
            width: 100%;
            border-collapse: separate;
            border-spacing: 0 8px;
        }}
        .book-table th {{
            text-align: left;
            font-weight: 600;
            color: #6b6258;
            font-size: 0.8rem;
            text-transform: uppercase;
            padding-bottom: 0.5rem;
        }}
        .book-table td {{
            background: rgba(250, 245, 240, 0.6);
            padding: 0.8rem;
            border-radius: 20px;
        }}
        .book-table tr:hover td {{
            background: rgba(245, 235, 225, 0.9);
        }}
        .badge {{
            display: inline-block;
            padding: 0.2rem 0.8rem;
            border-radius: 100px;
            font-size: 0.75rem;
            font-weight: 500;
        }}
        .badge-available {{ background: #cbdcd0; color: #2d5a3b; }}
        .badge-borrowed {{ background: #f0dfce; color: #b1622c; }}
        .actions {{
            display: flex;
            gap: 0.5rem;
            align-items: center;
        }}
        .btn-edit, .btn-del {{
            text-decoration: none;
            padding: 0.2rem 0.8rem;
            border-radius: 40px;
            font-size: 0.8rem;
            background: rgba(0,0,0,0.05);
            color: #5a4a3a;
            transition: 0.2s;
            border: none;
            cursor: pointer;
        }}
        .btn-edit:hover {{ background: #9b7b5c; color: white; }}
        .btn-del:hover {{ background: #c9ad8c; color: white; }}
        footer {{
            margin-top: 2rem;
            text-align: center;
            font-size: 0.75rem;
            color: #8f897f;
        }}
        @media (max-width: 800px) {{
            .grid-2cols {{ grid-template-columns: 1fr; }}
            body {{ padding: 1rem; }}
            .glass-container {{ padding: 1.2rem; }}
        }}
        .search-row {{
            display: flex;
            gap: 0.5rem;
            align-items: center;
            flex-wrap: wrap;
        }}
        .search-row input {{ margin-bottom: 0; flex: 1; min-width: 120px; }}
        .search-row button, .search-row a {{ margin-bottom: 0; white-space: nowrap; }}
    </style>
</head>
<body>
<div class="glass-container">
    <div class="nav-bar">
        <div class="logo"><i class="fas fa-book-open"></i> 墨屿·书斋</div>
        <div class="nav-links"><a href="/"><i class="fas fa-home"></i> 书库</a ></div>
    </div>
    <div class="grid-2cols">
        <div class="card">
            <h3 style="margin-bottom: 1rem;"><i class="fas fa-plus-circle"></i> 添新卷</h3>
            <form action="/books/" method="post">
                <input type="text" name="title" placeholder="书名 *" required>
                <input type="text" name="author" placeholder="作者 *" required>
                <select name="status">
                    <option value="available">在架</option>
                    <option value="borrowed">借出</option>
                </select>
                <button type="submit" class="btn-primary">录入书架</button>
            </form>
            <hr style="margin: 1.5rem 0; border-color: rgba(0,0,0,0.05);">
            <h3 style="margin-bottom: 1rem;"><i class="fas fa-search"></i> 寻书</h3>
            <form action="/" method="get" class="search-row">
                <input type="text" name="title" placeholder="按书名搜索" value="{search_title}">
                <input type="text" name="author" placeholder="按作者搜索" value="{search_author}">
                <button type="submit" class="btn-secondary">筛选</button>
                <a href="/" style="text-decoration: none; padding: 0.4rem 1rem; background: #ddd2c5; border-radius: 60px;">清除</a >
            </form>
        </div>
        <div class="card">
            <h3 style="margin-bottom: 1rem;"><i class="fas fa-list-ul"></i> 藏书阁</h3>
            <table class="book-table">
                <thead>
                    <tr><th>ID</th><th>书名</th><th>作者</th><th>状态</th><th>操作</th></tr>
                </thead>
                <tbody>
                    {rows}
                </tbody>
            </table>
        </div>
    </div>
    <footer>极简 · 温润 · 沉浸阅读</footer>
</div>
</body>
</html>
"""
    return HTMLResponse(content=html_content)

@app.get("/books/{book_id}/edit", response_class=HTMLResponse)
def edit_page(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="图书不存在")
    selected_available = "selected" if book.status == "available" else ""
    selected_borrowed = "selected" if book.status == "borrowed" else ""
    edit_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>编辑 · 墨屿</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
    <style>
        * {{ margin:0; padding:0; box-sizing:border-box; }}
        body {{
            font-family: 'Inter', sans-serif;
            background: linear-gradient(145deg, #e9e6e0 0%, #d9d2c5 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 2rem;
        }}
        .card {{
            max-width: 600px;
            width: 100%;
            background: rgba(255, 252, 245, 0.85);
            backdrop-filter: blur(12px);
            border-radius: 2rem;
            padding: 2rem;
            box-shadow: 0 25px 45px -12px rgba(0,0,0,0.2);
        }}
        h3 {{ margin-bottom: 1.5rem; color: #4a3b2c; }}
        input, select {{
            width: 100%;
            padding: 0.7rem 1rem;
            margin-bottom: 1.2rem;
            border-radius: 60px;
            border: 1px solid #ddd0c0;
            background: rgba(255,255,245,0.9);
            font-family: inherit;
        }}
        .btn-group {{
            display: flex;
            gap: 1rem;
            justify-content: flex-end;
        }}
        .btn {{
            padding: 0.6rem 1.5rem;
            border-radius: 60px;
            border: none;
            cursor: pointer;
            font-weight: 500;
            text-decoration: none;
            display: inline-block;
            text-align: center;
        }}
        .btn-primary {{ background: #9b7b5c; color: white; }}
        .btn-secondary {{ background: #e2d9d0; color: #4a423a; }}
    </style>
</head>
<body>
<div class="card">
    <h3><i class="fas fa-feather-alt"></i> 润色书卷</h3>
    <form action="/books/{book.id}/edit" method="post">
        <input type="text" name="title" value="{book.title}" required placeholder="书名">
        <input type="text" name="author" value="{book.author}" required placeholder="作者">
        <select name="status">
            <option value="available" {selected_available}>在架</option>
            <option value="borrowed" {selected_borrowed}>借出</option>
        </select>
        <div class="btn-group">
            <a href="/" class="btn btn-secondary">取消</a >
            <button type="submit" class="btn btn-primary">保存修改</button>
        </div>
    </form>
</div>
</body>
</html>
"""
    return HTMLResponse(content=edit_html)

@app.post("/books/")
def add_book(title: str = Form(...), author: str = Form(...), status: str = Form("available"), db: Session = Depends(get_db)):
    book_data = BookCreate(title=title, author=author, status=status)
    crud.create_book(db, book_data)
    return RedirectResponse(url="/", status_code=303)

@app.post("/books/{book_id}/edit")
def update_book(book_id: int, title: str = Form(...), author: str = Form(...), status: str = Form(...), db: Session = Depends(get_db)):
    book_data = BookCreate(title=title, author=author, status=status)
    crud.update_book(db, book_id, book_data)
    return RedirectResponse(url="/", status_code=303)

@app.post("/books/{book_id}/delete")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    crud.delete_book(db, book_id)
    return RedirectResponse(url="/", status_code=303)

@app.post("/api/books/", response_model=BookCreate)
def api_create_book(book: BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(db, book)

@app.get("/api/books/")
def api_list_books(title: str = None, author: str = None, db: Session = Depends(get_db)):
    return crud.get_books(db, title=title, author=author)