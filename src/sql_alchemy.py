
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# 1. Database Connection String
# The 'sqlite:///sqlalchemy_tutorial.db' specifies a SQLite file 
# named 'sqlalchemy_tutorial.db' in the current directory.

 

DATABASE_URL = "sqlite:////User/myigz/sqlalchemy/sqlalchemy_tutorial.db"

print(os.getcwd())
print(os.path.dirname(os.path.abspath(__file__)))
directory_path="."
print(f"Listing contents of: {os.path.abspath(directory_path)}\n")

try:
    # This returns ALL files and subdirectories
    contents = os.listdir(directory_path)
    
    print(f"Total items found: {len(contents)}\n")
    for item in contents:
        print(item)

except FileNotFoundError:
    print(f"Error: The directory '{directory_path}' was not found.")
    
# Create the Engine (the entry point to the database)
# The 'echo=True' argument prints all generated SQL to the console for debugging.
engine = create_engine(DATABASE_URL, echo=False)

# Define the base class for declarative class definitions
Base = declarative_base()

# Configure the Session
Session = sessionmaker(bind=engine)
session = Session()

# 2. Define the Model
class Employee(Base):
    # This maps the class to the 'employees' table in the database
    __tablename__ = 'employees'

    # Define the columns, matching the Python data types to the SQL types
    id = Column(Integer, primary_key=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    monthly_salary = Column(Float)

    def __repr__(self):
        # A helpful method for printing the object
        return f"Employee(id={self.id}, name='{self.first_name} {self.last_name}')"

# 3. Create the Table in the Database
# Base.metadata contains the definition of all declared classes (tables).
# Calling create_all() issues CREATE TABLE statements to the database engine.
Base.metadata.create_all(engine)
print("Table 'employees' created successfully (or already exists).")

# 4. Create an Employee Object (the Record)
new_employee = Employee(
    first_name='Bob', 
    last_name='Johnson', 
    monthly_salary=6200.75
)

# 5. Add the Object to the Session
# The session is a staging area for objects. The insertion is not yet permanent.
session.add(new_employee)
print(f"Added new employee to session: {new_employee}")

# 6. Commit the Transaction
# This sends the INSERT SQL statement to the database and makes the record permanent.
session.commit()
print("Record successfully committed to the database.")

# --- Optional Verification ---
# Query the database to ensure the record was saved
retrieved_employee = session.query(Employee).filter_by(first_name='Bob').first()
print(f"\nVerification: Retrieved record from DB: {retrieved_employee}")

# 7. Close the Session
# Always close the session when done.
session.close()

