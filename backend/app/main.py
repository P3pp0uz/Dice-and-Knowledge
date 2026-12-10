from fastapi import FastAPI

app = FastAPI(title="Dice & Knowledge API")


@app.get("/health")
def health():
    return {"status": "ok"}