from fastapi import APIRouter, FastAPI

app = FastAPI(
    title="Rolepilot JOB Automation",
    description="Autonomous job search and application SASS",
)


v1_router = APIRouter(prefix="/v1")


app.include_router(v1_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"message": "ok"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", reload=True, app_dir="src", port=9000)
