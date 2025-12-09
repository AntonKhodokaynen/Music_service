from sqlmodel import create_engine, Session

DATABASE_URL = "postgresql+psycopg2://postgres:mis2025@localhost:5432/music_service_db"
engine = create_engine(DATABASE_URL)

def get_session():
    with Session(engine) as session:
        yield session