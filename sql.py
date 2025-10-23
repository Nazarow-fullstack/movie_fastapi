from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


DATABASE_URL = "postgresql+psycopg2://postgres:%40%2320090505%40%23@localhost:5432/movies_sqlalchemy"
engine = create_engine(DATABASE_URL)
Sessionlocal=sessionmaker(bind=engine,autoflush=False,autocommit=False)