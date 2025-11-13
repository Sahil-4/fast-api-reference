from fastapi import FastAPI
from routers import file_router, user_router, profile_router, order_router

app = FastAPI(
    title="FastAPI Reference",
    swagger_ui_init_oauth={},
)

# Register Routers
app.include_router(file_router.router)
app.include_router(user_router.router)
app.include_router(profile_router.router)
app.include_router(order_router.router)


@app.get("/")
def root():
    return {"message": "FastAPI Modular Project Ready ✅"}
