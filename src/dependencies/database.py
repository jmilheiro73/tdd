from src.database.connection import SessionLocal

def get_db():
    with SessionLocal() as db:
        yield db