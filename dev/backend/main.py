from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.database import Base, engine
import app.models  # noqa: F401 - ORM 모델을 Base.metadata에 등록
from app.routers import account, memo

Base.metadata.create_all(bind=engine)

app = FastAPI(title='Mymo API')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:3000'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(account.router)
app.include_router(memo.router)


@app.get('/')
def root():
    return {'message': 'Mymo API is running'}
