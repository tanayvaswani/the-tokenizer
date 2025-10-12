import uvicorn

from fastapi import FastAPI

from routes.engine import engine_router

app = FastAPI()


@app.get("/health")
async def health_check():
    return {"message": "ok"}

app.include_router(engine_router)


def run():
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )


if __name__ == "__main__":
    run()
