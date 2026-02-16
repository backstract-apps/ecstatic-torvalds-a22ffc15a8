

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f9a89d73fb874ffbb1ea6ce25106632c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzEyMzA1NTAsInAiOnsicm9hIjp7Im5zIjpbIjU2NzIzYWZmLTEzZmQtNDVjMS05MjA0LTZmMzkzYmM5OGU3OCJdfSwicnciOnsibnMiOlsiNTY3MjNhZmYtMTNmZC00NWMxLTkyMDQtNmYzOTNiYzk4ZTc4Il19fSwicmlkIjoiYjIyOTMxNjAtYTgzZC00ZGJmLTg4Y2YtM2E5NmJiNjhmMGZlIn0.pLk8wcdsxOQvMsXSi0VE5uNwdFsjiimOwqa1u3rez0_Hm-NwRmplKWyrIWFnDTzHSH_Sk_v5uaNJAWOadA0WDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

