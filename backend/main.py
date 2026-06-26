from fastapi import FastAPI

from api.upload import router as upload_router
from api.chat import router as chat_router

app = FastAPI(
    title="AI Research Assistant API"
)


@app.get("/")
def home():
    return {
        "message": "AI Research Assistant API is running!"
    }


app.include_router(upload_router)
app.include_router(chat_router)