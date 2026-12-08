from fastapi import FastAPI
app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "SAO NYKA"}

@app.post("/")
def create_root(name: str , age: int):
    return {"Hello": name, "You are": {age} }
