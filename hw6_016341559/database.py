from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# base class for our models
Base = declarative_base()


# student model/table definition
class Student(Base):
    __tablename__ = 'students'

    # primary key, auto increments
    id = Column(Integer, primary_key=True, autoincrement=True)
    # student name, required
    name = Column(String, nullable=False)
    # major field, required
    major = Column(String, nullable=False)

    def __repr__(self):
        return f"<Student(id={self.id}, name='{self.name}', major='{self.major}')>"


# database setup - using sqlite
DATABASE_URL = "sqlite:///students.db"
engine = create_engine(DATABASE_URL, echo=False)

# create all tables if they don't exist
Base.metadata.create_all(engine)

# session factory for database operations
Session = sessionmaker(bind=engine)


# helper function to get a new session
def get_session():
    return Session()

