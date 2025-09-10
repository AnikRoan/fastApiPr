from fastapi import FastAPI, Response, HTTPException

from . import models, database, crud

from . routers import user, post, auth, vote

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
  "https://www.google.com"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

models.Base.metadata.create_all(bind=database.engine)

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

app.include_router(vote.router)

@app.get("/")
def hello():
    return "Hello world"
#  uvicorn main:app --reload
# pip install sqlalchemy psycopg2-binary
# создать файл с зависимостями
# pip freeze > requirements.txt
# загрузить все зависимости на другом компе
# pip install -r requirements.txt


# Если используешь Poetry (самый популярный инструмент для pyproject.toml)
# pip install poetry
# poetry --version
# создание нового проекта
# poetry new fastapi-app
# добавление зависимостей
# poetry add fastapi uvicorn sqlalchemy psycopg2-binary
# установка зависимостей из существующего файла
# poetry install
# запуск
# poetry run uvicorn app.main:app --reload

# если есть проект но нет поентри
# poetry init
# добавить зависимости
# poetry add fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv pyyaml
# зафиксировать зависимости
# poetry install
