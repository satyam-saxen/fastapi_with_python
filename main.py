from fastapi import FastAPI
from typing import Optional
import uvicorn

app = FastAPI()

@app.get("/")
def index():
    return {"message": "Hello, World!"}

@app.get("/items/{item_id}/forms/{form_id}")
def read_item(item_id: int, form_id: int, q: str = None):
    return {"item_id": item_id, "form_id": form_id, "q": q}


# if __name__ == "__main__":
#     uvicorn.run(app, host="127.0.0.1", port=9000)

# To run the application, use the command:
# uvicorn main:app --reload
# python3 main.py
# To activate the virtual environment, use:
# source fastapi-env/bin/activate
# To install required packages, use:
# pip3 install fastapi uvicorn
# Command to check installed package location
# pip3 show fastapi
# pip3 show uvicorn