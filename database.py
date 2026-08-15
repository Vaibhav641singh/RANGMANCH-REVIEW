from sqlmodel import SQLModel,Session,create_engine,Field

DATABASE_URL="sqlite:///rangmanch.db"

engine=create_engine(DATABASE_URL,echo=True)


def create_tables():
    '''
    Create the database tables based on the SQL models.'''

    SQLModel.metadata.create_all(engine)

def get_session():
    """ dependencies for getting a database session. """
    with Session(engine) as session:
        yield session