from flask import Flask, g
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker, DeclarativeBase

'''
    SQLAlchemy management and per-request session lifecycle within Flask
'''

class Base(DeclarativeBase):
    pass

engine = None
SessionLocal: sessionmaker[Session] | None = None

def init_db(app: Flask) -> None:
    global engine, SessionLocal
    
    database_url = app.config["DATABASE_URL"]
    engine = create_engine(database_url, pool_pre_ping=True)
    SessionLocal = sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False,
    )
    
    app.teardown_appcontext(close_db_session)
    
def close_db_session(_exception: BaseException | None = None) -> None:
    session : Session | None = g.pop("db_session", None)
    if session is not None:
        session.close()
        
        
def get_db_session() -> Session:
    if SessionLocal is None:
        raise RuntimeError("Database is not initialized.")
    
    if "db_session" not in g:
        g.db_session = SessionLocal()
        
    return g.db_session