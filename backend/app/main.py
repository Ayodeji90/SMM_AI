from fastapi import FastAPI
from .database import engine, Base
from .routers import auth, social, content

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Social AI Agent")

app.include_router(auth.router)
app.include_router(social.router)
app.include_router(content.router)

@app.get("/")
def read_root():
    return {"message": "Social AI Agent Backend is running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
