from fastapi import FastAPI
import time, math

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/health")
def health(): return {"status": "ok"}

@app.get("/ready")
def ready(): return {"status": "ready"}

@app.get("/cpu")
def burn_cpu():
    end = time.time() + 0.1
    while time.time() < end:
        math.sqrt(9999999)
    return{"done": True}

