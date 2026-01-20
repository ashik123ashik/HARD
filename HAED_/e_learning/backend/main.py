from fastapi import FastAPI
from routes.learningroutes import router as learning_router
from routes.quiz import router as quiz_router
from routes.practiceroutes import router as practice_router

app = FastAPI(title="E-Learning Platform")

app.include_router(learning_router)
app.include_router(quiz_router)
app.include_router(practice_router)



app.include_router(learning_router, prefix="/learning", tags=["Learning"])


app.include_router(learning_router, prefix="/learning", tags=["Learning"])
app.include_router(quiz_router, prefix="/quiz", tags=["Quiz"])

