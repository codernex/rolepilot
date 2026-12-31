from dotenv import load_dotenv
from fastapi import APIRouter, FastAPI
from modules.auth import auth_router
from modules.resume import resume_router

load_dotenv()

app = FastAPI(
    title="Rolepilot JOB Automation",
    description="Autonomous job search and application SASS",
)


v1_router = APIRouter(prefix="/v1")

v1_router.include_router(auth_router)
v1_router.include_router(resume_router)

app.include_router(v1_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"message": "ok"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", reload=True, app_dir="src", port=9000)
