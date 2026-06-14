

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c02bf40f9b714e17bee2a3de7ef815d3-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODE0NDExNTIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWVjNjJhLWJkMDEtNzgzMC1hN2YwLWNkODU5YmE2NGI3MCJdfSwicnciOnsibnMiOlsiMDE5ZWM2MmEtYmQwMS03ODMwLWE3ZjAtY2Q4NTliYTY0YjcwIl19fSwicmlkIjoiZjhiMGYyNTAtODFjMS00YWJkLThkMzctYTRkZDQ4NmEwZTcwIn0.hUCgx7nhYvkbjwbpUxZH9lyrqG_EdF08b-6Zmgwf_kGNg0A_ff4EVZwLW6ZoKNnq2PzuCGKLT847F8LicnQkCw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

