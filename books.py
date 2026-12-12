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


# @app.get("/books/{dynamic_param}")
# async def read_all_books(dynamic_param: str):
#     return {'dynamic_param': dynamic_param}


# # Even if we call the below fuction, the above  
# # Dynamic param would be called.
# # This is because FastAPI sees everything 
# # In a chronological order.

# @app.get("/books/mybook")
# async def read_all_books():
#     return {'book_title': 'My favorite book'}

@app.get("/books/{book_title}")
async def read_book(book_title:str):
    return {'book_title': book_title}