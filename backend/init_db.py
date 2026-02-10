"""
Initialize the database and create all tables
"""
from database import create_db_and_tables


def main():
    print("Initializing database...")
    create_db_and_tables()
    print("Database initialized successfully!")
    print("Tables created: users, todos")


if __name__ == "__main__":
    main()