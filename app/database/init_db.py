from app.database.postgres import PostgresDB
from app.database.base import Base


def create_tables():
    db=PostgresDB()
    try:
        Base.metadata.create_all(bind=db.engine)
        print("Database table create successfully")

    finally:
        db.disconnect()


if __name__ == "__main__":
    create_tables()