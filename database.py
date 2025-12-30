

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-12faf8b1490640f09e5056e1e0a7c2a2-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjcxMTAxNDAsInAiOnsicm9hIjp7Im5zIjpbIjE0MDQyNDEwLTA1NDMtNGJjYS1hNDRiLThkMTBiODU1NzYyNiJdfSwicnciOnsibnMiOlsiMTQwNDI0MTAtMDU0My00YmNhLWE0NGItOGQxMGI4NTU3NjI2Il19fSwicmlkIjoiM2VhZTQwMjMtZTc5Yi00OTBmLWFmMGQtOTZmMGYwZTY2NGQ2In0.Flt9WqaUy1xAGBdyEqPCGKlwXMW4Oe87vyKkN5O3hxG31q-Q_kkU1fvmX7TVY1eePPCrM4d3FHEWW57J_KjRBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

