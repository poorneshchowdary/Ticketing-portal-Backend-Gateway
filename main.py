from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from controllers.init import *

app = FastAPI()

# =========================================================
# ENABLE CORS
# =========================================================

origins = [
    "http://localhost:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# =========================================================
# REGISTER ROUTES
# =========================================================

app.include_router(AuthenticationRouter)

# =========================================================
# HOME
# =========================================================

@app.get("/")
def home():

    return {
        "message": "FastAPI Gateway Started..."
    }