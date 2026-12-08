from fastapi import FastAPI
app = FastAPI()

BOOKS = [
    {'title': 'Title one', 'author': 'author one', 'category': 'science'},
    {'title': 'Title two', 'author': 'author two', 'category': 'fiction'},
    {'title': 'Title three', 'author': 'author three', 'category': 'history'},
    {'title': 'Title four', 'author': 'author four', 'category': 'science'},
    {'title': 'Title five', 'author': 'author five', 'category': 'fantasy'},
    {'title': 'Title six', 'author': 'author six', 'category': 'biography'},
]

@app.get("/")
async def first_api():
    return {"message": "Hello World"}

@app.get("/books")
async def read_all_books():
    return BOOKS