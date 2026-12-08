
@app.get("/api-endpoint")
async def first_api():
    return {"message": "Hello, World!"}


# Async is not need in FastAPI, it is not needed beacause if it is a
# ayncronous function, fast API will add the asyncronous functionality 
# behind the scenes. 