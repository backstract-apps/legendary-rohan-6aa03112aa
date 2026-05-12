

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-8057b27abfd147ad9f8057994607909e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzg1ODg3NTQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUxYzI2LTlhMDEtNzgyNS05ZjBmLTYwMDk3NmFmNjI1ZSJdfSwicnciOnsibnMiOlsiMDE5ZTFjMjYtOWEwMS03ODI1LTlmMGYtNjAwOTc2YWY2MjVlIl19fSwicmlkIjoiYjc1YzBlMDgtOTZjMi00ZjkzLTlmM2MtOTNhYzNmMmJiNDg4In0.iVhmZ4Uf3asufpRVU_Q-IPtIb5ENcB-8OoLyNYMDGQCcbg-hYghCjZjJTmhuQG9snmTbH5vKB4KFZ-vUsB9xAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

