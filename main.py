from fastapi import FastAPI
from routers.user_router import router as user_router
from routers.file_router import router as file_router

app = FastAPI(
    title="FastAPI Reference",
    swagger_ui_init_oauth={},
)

# Register Routers
app.include_router(user_router, prefix="/users", tags=["Users"])
app.include_router(file_router, prefix="/files", tags=["Files"])


@app.get("/")
def root():
    return {"message": "FastAPI Modular Project Ready ✅"}
