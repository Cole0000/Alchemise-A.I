from fastapi import FastAPI

app = FastAPI(
    title="AlcheMise AI API",
    description="Backend API for AlcheMise AI pantry inventory and culinary math.",
    version="0.1.0",
)


@app.get("/health")
def line_check():
    return {
        "status": "ok",
        "service": "alchemise-api",
        "station": "hot and ready",
    }