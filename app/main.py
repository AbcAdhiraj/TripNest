from fastapi import FastAPI

app = FastAPI(title="Tour and Travel Management API")

@app.get("/")
async def root():
    return {"message": "Welcome to the Tour and Travel Management API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
