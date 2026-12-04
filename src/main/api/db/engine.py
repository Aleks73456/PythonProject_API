from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.main.api.confings.confing import Confing


engine = create_engine(Confing.fetch('dataBaseUrl'),echo = False)
SessionLocal = sessionmaker(bind=engine)